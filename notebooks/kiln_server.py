"""Kiln 3D own-GPU server: a tiny FastAPI app around Tencent's open-source Hunyuan3D 2.

POST /generate (multipart: image, texture=0/1, octree=256..512, steps) -> model.glb
GET  /health -> {"ok": true, "texture": bool}
Run from a Colab/Kaggle notebook; it prints a public trycloudflare.com link.
"""
import io, os, re, sys, time, threading, subprocess, traceback
PORT = int(os.environ.get('KILN_PORT', '7861'))
WANT_TEX = os.environ.get('KILN_TEXTURES', '1') == '1'
sys.path.insert(0, '/content/Hunyuan3D-2')

import torch
from PIL import Image
from fastapi import FastAPI, UploadFile, File, Form, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from fastapi.responses import Response, JSONResponse
import uvicorn

import gc
from hy3dgen.shapegen import Hunyuan3DDiTFlowMatchingPipeline, FaceReducer, FloaterRemover, DegenerateFaceRemover
from hy3dgen.rembg import BackgroundRemover
paint = None
if WANT_TEX:
    # Load the texture model first: it needs the most CPU memory while loading (a free Colab has 12 GB).
    try:
        print('Loading Hunyuan3D 2 paint (textures)…', flush=True)
        from hy3dgen.texgen import Hunyuan3DPaintPipeline
        paint = Hunyuan3DPaintPipeline.from_pretrained('tencent/Hunyuan3D-2')
    except Exception:
        traceback.print_exc(); print('Textures unavailable, serving shapes only.', flush=True)
    gc.collect(); torch.cuda.empty_cache()
print('Loading Hunyuan3D 2 mini (shape)…', flush=True)
shape = Hunyuan3DDiTFlowMatchingPipeline.from_pretrained('tencent/Hunyuan3D-2mini', subfolder='hunyuan3d-dit-v2-mini-turbo', use_safetensors=True)
try:
    shape.enable_flashvdm()
except Exception as e:
    print('flashvdm off:', e)
rembg = BackgroundRemover()
gc.collect()
print('Models loaded. Opening the public link…', flush=True)
lock = threading.Lock()

app = FastAPI()
app.add_middleware(CORSMiddleware, allow_origins=['*'], allow_methods=['*'], allow_headers=['*'])

@app.get('/health')
def health():
    return {'ok': True, 'texture': paint is not None, 'gpu': torch.cuda.get_device_name(0) if torch.cuda.is_available() else None}

@app.post('/generate')
def generate(image: UploadFile = File(...), texture: int = Form(1), octree: int = Form(256), steps: int = Form(5), seed: int = Form(1234)):
    img = Image.open(io.BytesIO(image.file.read()))
    if img.mode != 'RGBA' or img.getextrema()[3][0] == 255:
        img = rembg(img.convert('RGB'))
    t0 = time.time()
    with lock:
        try:
            mesh = shape(image=img, num_inference_steps=max(1, min(steps, 50)), octree_resolution=max(128, min(octree, 512)),
                         num_chunks=20000, generator=torch.manual_seed(seed), output_type='trimesh')[0]
            mesh = FloaterRemover()(mesh); mesh = DegenerateFaceRemover()(mesh)
            textured = False
            if texture and paint is not None:
                mesh = FaceReducer()(mesh, max_facenum=40000)
                torch.cuda.empty_cache()
                mesh = paint(mesh, image=img); textured = True
            torch.cuda.empty_cache()
        except Exception as e:
            traceback.print_exc(); raise HTTPException(500, f'{type(e).__name__}: {e}')
    buf = io.BytesIO(); mesh.export(buf, file_type='glb')
    return Response(buf.getvalue(), media_type='model/gltf-binary',
                    headers={'X-Kiln-Textured': str(textured).lower(), 'X-Kiln-Faces': str(len(mesh.faces)), 'X-Kiln-Seconds': f'{time.time()-t0:.1f}',
                             'Access-Control-Expose-Headers': 'X-Kiln-Textured, X-Kiln-Faces, X-Kiln-Seconds'})

def tunnel():
    cf = '/content/cloudflared'
    if not os.path.exists(cf):
        subprocess.run(['wget', '-q', 'https://github.com/cloudflare/cloudflared/releases/latest/download/cloudflared-linux-amd64', '-O', cf], check=True)
        os.chmod(cf, 0o755)
    p = subprocess.Popen([cf, 'tunnel', '--no-autoupdate', '--url', f'http://127.0.0.1:{PORT}'], stdout=subprocess.PIPE, stderr=subprocess.STDOUT, text=True)
    for line in p.stdout:
        m = re.search(r'https://[a-z0-9-]+\.trycloudflare\.com', line)
        if m:
            print('\n' + '=' * 60 + f'\n✅ Paste this into Kiln 3D → AI Keys → Your own free GPU server:\n\n    {m.group(0)}\n\n' + '=' * 60, flush=True)
            break
    for _ in p.stdout: pass

if __name__ == '__main__':
    threading.Thread(target=tunnel, daemon=True).start()
    uvicorn.run(app, host='127.0.0.1', port=PORT, log_level='warning')
