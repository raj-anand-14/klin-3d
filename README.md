# Kiln 3D

**Shape an idea, fire it into a 3D model, keep it on the shelf.**
Kiln 3D is a free browser studio for making 3D models. Describe something or drop in a picture, and an open-source AI builds a full 3D model for you. Then edit it, check it for 3D printing, and export it for games, printing or the web.

**▶ Live site:** https://raj-anand-14.github.io/klin-3d/

![Kiln 3D studio: tool rail, panel, 3D viewport with axis gizmo and view presets, and the transform panel](docs/images/studio.png)

No install, no sign-up, no build step and **no cost**. It's one HTML file that runs on [three.js](https://threejs.org/) in your browser.

---

## Contents

- [Free by design](#free-by-design)
- [Brainstorm: everything Kiln 3D does](#brainstorm-everything-kiln-3d-does)
- [How it works](#how-it-works)
- [Gallery](#gallery)
- [Making a model](#making-a-model)
- [The 3D viewport](#the-3d-viewport)
- [Unlimited free generation on your own GPU](#unlimited-free-generation-on-your-own-gpu)
- [Optional paid models (fal.ai)](#optional-paid-models-falai)
- [Keyboard shortcuts](#keyboard-shortcuts)
- [Run it yourself](#run-it-yourself)
- [Repository layout](#repository-layout)

---

## Free by design

| Feature | Where it runs | Cost | Limit |
|---|---|---|---|
| Background removal (RMBG-1.4) | **In your browser** (transformers.js) | Free | None. About 45 MB downloads once, then it's cached |
| Crop, rotate, flip, auto-fit | In your browser | Free | None |
| Image to 3D (Hunyuan3D 2.1) | Shared Hugging Face GPU | Free | About 2 GPU minutes a day without an account, 5 with a free [Hugging Face token](https://huggingface.co/settings/tokens) |
| Text to 3D (FLUX.1 schnell → Hunyuan3D 2.1) | Shared Hugging Face GPUs | Free | Same daily GPU time |
| Image or text to 3D with textures | **Your own free Colab or Kaggle GPU** | Free | No daily cap (Colab/Kaggle session limits only) |
| Relief, pixel extrude, shapes, samples | In your browser | Free | None |
| Tripo H3.5, Hunyuan 3.6, TRELLIS 2… | fal.ai | **Paid, optional** | Only if you add your own fal.ai key |

One image-to-3D run usually takes 30 to 60 seconds of GPU time, so a free Hugging Face token gives roughly 3 to 5 models a day. For more, use your own free GPU (below).

## Brainstorm: everything Kiln 3D does

```mermaid
mindmap
  root((Kiln 3D))
    Create
      From a picture
        Crop, rotate, flip
        Remove background in the browser
        AI recognises the object and builds all sides
        Relief and pixel extrude
      From words
        FLUX draws it
        Hunyuan3D builds it
      Shapes and samples
    Free AI
      Shared Hugging Face GPUs
      Your own Colab or Kaggle GPU
      Optional paid fal.ai
    View like a pro
      Clay, normals, wireframe, PBR
      Clay colours
      Iso, front, back, left, right, top
      Axis gizmo and grid
      Turntable and lighting
      Point cloud while generating
    Edit
      Move, rotate, scale gizmos
      Exact numbers for angle, size, position
      Mesh hierarchy
      Undo and redo
    3D print
      Size in millimetres
      Watertight check
      STL at the real size
    Keep
      Library in your browser
      Export GLB, OBJ, STL, PNG
      Import GLB, OBJ, STL
```

## How it works

```mermaid
flowchart LR
    A[Picture] --> B[Crop, rotate,<br/>flip]
    T[Words] --> F[FLUX.1 schnell<br/>draws a picture] --> B
    B --> C[Remove background<br/>in your browser]
    C --> D{Engine}
    D -->|Free, shared| H[Hunyuan3D 2.1<br/>on Hugging Face]
    D -->|Free, unlimited| O[Your Colab/Kaggle GPU<br/>Hunyuan3D 2 + textures]
    D -->|Optional, paid| P[fal.ai: Tripo H3.5,<br/>Hunyuan 3.6, TRELLIS 2]
    H --> M[GLB mesh]
    O --> M
    P --> M
    M --> K[Paint colours from<br/>the picture if untextured]
    K --> S[(Scene)]
    S --> V[View, edit,<br/>check for print]
    V --> X[Export GLB, OBJ, STL]
```

**Why the AI can build the back of an object it never saw:** image-to-3D models like Hunyuan3D are trained on huge collections of 3D objects. They recognise what's in the picture and fill in the hidden sides from what they learned. That's the same idea Tripo and Meshy use. Kiln 3D uses Tencent's open-source Hunyuan3D, which is free to run.

**What happens when you press Generate (free engine)**

```mermaid
sequenceDiagram
    actor You
    participant Page as Kiln 3D (your browser)
    participant HF as Hugging Face Space (free GPU)
    You->>Page: Picture
    Page->>Page: Crop + remove background (RMBG-1.4, local)
    Page->>HF: Clean cut-out (Gradio API)
    HF-->>Page: Queue position, then GLB mesh
    Page->>Page: Scale, paint colours from the picture
    Page-->>You: Model ready to view, edit and export
```

## Gallery

| Studio and samples | Wireframe view |
|---|---|
| ![Samples panel with a robot and house in the viewport](docs/images/studio.png) | ![Same scene in wireframe mode](docs/images/viewport-modes.png) |

| Picture prep and free background removal | 3D print check | AI keys (all optional) |
|---|---|---|
| ![Image panel with crop frame and clean cut-out](docs/images/picture-prep.png) | ![3D Print panel showing a watertight result](docs/images/print-check.png) | ![AI keys dialog with Hugging Face token and own GPU fields](docs/images/free-ai-keys.png) |

## Making a model

**From a picture (Image tab)**
1. Drop a picture. One clear object or character works best.
2. Press **Remove BG**. It runs in your browser, free and without limits. The first run downloads the model, which takes about 20 to 40 seconds.
3. Adjust if needed: **Auto-crop subject**, rotate ±90°, **Flip**, or the crop sliders.
4. Choose the method. **AI 3D model** gives a full 3D object. **Relief** (brightness becomes height) and **Pixel extrude** (voxel-style blocks) run instantly in the browser.
5. Choose an engine and press **Generate 3D model (Free)**. A point cloud shows while the GPU works.

**From words (Model tab)**: type an idea like *"a ceramic owl figurine"*. FLUX.1 schnell draws it, the background is removed, and Hunyuan3D builds it.

**Shapes and Samples**: build from boxes, spheres, cylinders and more, or start from a built-in sample.

## The 3D viewport

Inspired by how pro 3D AI tools present models:

- **Render modes**: Textured, Clay, Chrome, Normals, Wireframe and Point cloud.
- **Clay colours** to check form without textures.
- **View presets**: Iso, Front, Back, Left, Right, Top, with smooth camera moves.
- **Axis gizmo** in the corner shows the orientation at a glance.
- **Toolbar**: lighting presets, screenshot, grid, turntable, full frame, and Move / Rotate / Scale gizmos.
- **Property panel**: exact angle, size (with ratio lock) and position, plus the mesh hierarchy with triangle counts.
- **3D Print**: set the height in mm, check that the mesh is watertight, and export STL at that size.

## Unlimited free generation on your own GPU

Google Colab gives a free T4 GPU. The notebook [`notebooks/kiln3d_gpu_server.ipynb`](notebooks/kiln3d_gpu_server.ipynb) runs Tencent's open-source Hunyuan3D 2 mini turbo through a small server ([`kiln_server.py`](notebooks/kiln_server.py)) and opens a free public link.

1. Open the notebook in [Colab](https://colab.research.google.com/github/raj-anand-14/klin-3d/blob/main/notebooks/kiln3d_gpu_server.ipynb). It already asks for a **T4 GPU**.
2. **Runtime → Run all**, and choose **Run anyway** when Colab says the notebook isn't from Google.
3. The first run takes about 10 minutes (installs and model downloads). Later runs on the same session take about 2 minutes.
4. Copy the `https://…` link it prints into **AI Keys → Your own free GPU server**, then pick the engine **Your own free GPU (Colab/Kaggle)**.

Tested on a free Colab T4 in December 2026: the GPU builds the shape in about 7 seconds, and a whole run from the site takes about a minute, mostly uploading and downloading. The server removes the background itself.

- **Colours:** free Colab has 12 GB of RAM, which is too little for Hunyuan3D's texture model, so Colab returns shapes and Kiln paints the colours from your picture. Kaggle's free T4 has 30 GB of RAM; there you can try `TEXTURES = True` (untested).
- **Link:** the notebook tries a Cloudflare quick tunnel first and falls back to localhost.run. Both are free; Cloudflare sometimes refuses busy Colab machines for a while, and localhost.run's free tier is slower.
- **Sessions:** the link changes each time you start the notebook, and a free Colab session ends after a few hours or when idle. Just run it again.

## Optional paid models (fal.ai)

If you ever want the highest detail (Tripo H3.5 up to 5 million faces, 8K textures), the paid engines in the list work with your own [fal.ai](https://fal.ai/) key. They're never used unless you choose one and add a key.

**Your keys stay yours.** Hugging Face tokens, fal.ai keys and your GPU link are kept only in your browser (and only if you tick Remember). They are sent only to the service they belong to and are never stored in this repository.

## Keyboard shortcuts

| Key | Action |
|---|---|
| W / E / R | Move / Rotate / Scale |
| F | Frame the selection |
| Delete | Remove the selection |
| Ctrl/Cmd + Z | Undo |
| Ctrl/Cmd + Shift + Z | Redo |
| Mouse drag / right-drag / wheel | Orbit / pan / zoom |

## Run it yourself

```bash
git clone https://github.com/raj-anand-14/klin-3d.git
cd klin-3d
python3 -m http.server 8000   # or: npx serve .
# open http://localhost:8000
```

Use a local server rather than opening the file directly, because browsers block ES modules on `file://`. The workflow in `.github/workflows/pages.yml` deploys to GitHub Pages on every push to `main`.

## Repository layout

```
klin-3d/
├── index.html                       # the whole app
├── notebooks/kiln3d_gpu_server.ipynb# your own free GPU server (Colab/Kaggle)
├── docs/how-it-works.md             # deeper notes
├── docs/images/                     # screenshots
├── .github/                         # Pages workflow, issue and PR templates
├── CONTRIBUTING.md
└── LICENSE                          # GPL-3.0
```

## License

GPL-3.0. See [LICENSE](LICENSE). three.js is MIT-licensed. AI models keep their own licences: Hunyuan3D 2 and 2.1 use the Tencent Hunyuan Community License, FLUX.1 schnell is Apache-2.0, and RMBG-1.4 is for non-commercial use. Check them before selling what you make.
