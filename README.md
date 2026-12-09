# Kiln 3D

**Shape an idea, fire it into a 3D model, keep it on the shelf.**
Kiln 3D is a browser studio for making 3D models. You can describe something, drop in a picture, or build it from shapes, then edit it and export it for games, 3D printing or the web.

**▶ Live site:** https://raj-anand-14.github.io/klin-3d/

![Kiln 3D studio with a cabin and pine tree on the grid](docs/images/hero.png)

No install, no sign-up, no build step. It's one HTML file that runs on [three.js](https://threejs.org/) in your browser.

---

## Contents

- [Brainstorm: everything Kiln 3D does](#brainstorm-everything-kiln-3d-does)
- [How it works](#how-it-works)
- [Gallery](#gallery)
- [The four ways to make a model](#the-four-ways-to-make-a-model)
- [Editing, viewing and exporting](#editing-viewing-and-exporting)
- [Cloud AI and your fal.ai key](#cloud-ai-and-your-falai-key)
- [Keyboard shortcuts](#keyboard-shortcuts)
- [Run it yourself](#run-it-yourself)
- [Repository layout](#repository-layout)
- [Roadmap ideas](#roadmap-ideas)

---

## Brainstorm: everything Kiln 3D does

```mermaid
mindmap
  root((Kiln 3D))
    Create
      Describe in words
        Built-in shape library
        Style and detail level
        Refine in words
      From a picture
        Crop and auto-fit
        Remove background with AI
        AI 3D model that recognises the object
        Relief
        Pixel extrude
      Shapes
        Box, sphere, cylinder
        Cone, torus, capsule
        Wedge, dome, gem, slab
      Cloud AI
        Tripo H3.5 up to 5M faces
        Hunyuan 3D 3.6
        TRELLIS 2
        Tripo 2.5
        Hunyuan3D 3
        Rodin 2.5 Fast
    Edit
      Move, rotate, scale gizmos
      Colour, metalness, roughness
      Duplicate and delete
      Drop to floor and centre
      Undo and redo
    View
      Orbit, pan, zoom
      Turntable spin
      Studio, golden hour, night, bright
      Grid and wireframe
      Triangle count
    Keep
      Library in your browser
      Export GLB, OBJ, STL
      Import GLB, OBJ, STL
      PNG snapshots
```

## How it works

Every model, however you make it, ends up as an ordinary three.js object in one scene. That's why the editor, the viewer and the exporters work the same way for all of them.

```mermaid
flowchart LR
    A[Your idea] --> B{How do you<br/>want to start?}
    B -->|Words| C[Describe]
    B -->|Picture| P[Prepare picture:<br/>crop, auto-fit,<br/>remove background]
    B -->|By hand| E[Shapes]
    B -->|Words, best quality| F[Cloud AI]
    C --> C1[Match words to the<br/>shape library]
    P --> D{Method}
    D -->|AI 3D model| F
    D -->|Free| D1[Brightness becomes height<br/>or outline becomes blocks]
    F --> F1[AI recognises the object<br/>and builds a textured<br/>GLB mesh, all sides]
    C1 --> S[(Scene)]
    D1 --> S
    E --> S
    F1 --> S
    S --> G[Edit: gizmos,<br/>colour, materials]
    G --> S
    S --> H[View: lighting,<br/>turntable, wireframe]
    S --> I[Export GLB, OBJ, STL<br/>or save to library]
```

**Under the hood**

| Step | What happens |
|---|---|
| Describe | Your words are matched to parts in the built-in library (house, tree, robot, car, chair, snowman, rocket, mushroom, table, mug and synonyms such as *cabin*, *pine* or *truck*). Each part is a simple solid with a size, position, rotation and colour, so models stay light and easy to edit. |
| Picture prep | **Crop** by dragging a box. **Auto-fit** trims empty space around the object. **Remove background** uses the BiRefNet AI model on fal.ai when you've added a key, which costs almost nothing. Without a key it uses a quick local fill that clears plain backgrounds connected to the edges. **Reset** returns to the original. |
| AI 3D model | Your prepared picture goes to an image-to-3D model such as Tripo H3.5. These models are trained on millions of 3D objects, so they recognise what the object is and build the sides the photo doesn't show, with full textures. This is how Tripo and Meshy work too. |
| Image to 3D (free) | The picture is drawn onto a hidden canvas at the chosen resolution. **Relief** turns each pixel's brightness into height on a grid mesh and keeps the picture's colours. **Pixel extrude** turns each solid pixel into a coloured block, which makes a voxel-style figure. Light backgrounds can be dropped automatically. |
| Shapes | Every shape starts at 1×1×1, and the Scale gizmo sets its size. |
| Cloud AI | The page sends your prompt or picture to fal.ai's queue, polls until the job finishes, downloads the GLB, scales it to about two units and drops it on the floor. |
| History | After every change the whole scene is saved as three.js JSON. That gives up to 30 undo steps and powers the library. |

### What happens when you press Generate in Cloud AI

```mermaid
sequenceDiagram
    actor You
    participant Page as Kiln 3D (your browser)
    participant Fal as fal.ai queue
    You->>Page: Prompt or picture + your key
    Page->>Fal: POST queue.fal.run/model
    Fal-->>Page: request id + status URL
    loop every 2.5 s
        Page->>Fal: status?
        Fal-->>Page: IN_QUEUE / IN_PROGRESS
    end
    Fal-->>Page: COMPLETED
    Page->>Fal: fetch result
    Fal-->>Page: GLB file URL
    Page->>Page: load mesh, scale, add to scene
    Page-->>You: Model ready to edit and export
```

## Gallery

| Describe: "a friendly robot next to a red car" | Editing with the rotate gizmo |
|---|---|
| ![Robot and car built from the shape library](docs/images/text-to-3d.png) | ![Robot selected with rotate gizmo and inspector](docs/images/editor.png) |

| Example input picture | Background removed, auto-fit, cropping | Image to 3D: Relief | Image to 3D: Pixel extrude |
|---|---|---|---|
| ![Flower on a grey background used as input](docs/images/example-input.png) | ![Picture prep with crop box](docs/images/picture-prep.png) | ![Flower turned into a coloured relief](docs/images/image-relief.png) | ![Flower turned into voxel blocks](docs/images/image-extrude.png) |

| Cloud AI models and prices | Night lighting in dark mode | On a phone |
|---|---|---|
| ![Cloud AI panel listing four models](docs/images/cloud-ai.png) | ![Snowman, rocket and mushroom at night](docs/images/dark-night.png) | ![Mobile layout](docs/images/mobile.png) |

## The four ways to make a model

### 1. Describe
Type what you want, such as *"a cosy cabin with a pine tree"*, pick a style and detail level, then press **Generate**. Try the idea chips under the button for a quick start. On the public site this uses the built-in shape library, so it works offline and is free. When the page runs inside Claude, Describe can build almost anything from solids, and **Refine selected** lets you change a model in words ("make the roof blue, add a porch").

### 2. Image to 3D
Drop a picture onto the Image tab, then prepare it:
1. **Crop**: drag a box around the object and press Apply.
2. **Remove background**: AI cut-out (BiRefNet) with your fal.ai key, or a quick local cut-out without one.
3. **Auto-fit**: trims the empty space so the object fills the frame.

Then choose a method:
- **AI 3D model** (recommended): sends the picture to the model chosen in the Cloud AI tab (Tripo H3.5 by default). The AI recognises the object and builds a complete, textured 3D model, up to 5 million faces.
- **Relief**: brightness becomes height. Good for logos, coins, maps and lithophanes.
- **Pixel extrude**: the picture's outline becomes coloured blocks. Good for pixel art, icons and stickers.
- **Depth**, **Resolution**, **Invert** and **Drop light background** let you fine-tune the result.

Clean pictures on a white or transparent background give the best results.

### 3. Shapes
Add boxes, spheres, cylinders, cones, tori, capsules, wedges, domes, gems and slabs, then arrange them with the gizmos. Saved scenes appear in the **Library** on the same tab.

### 4. Cloud AI
Realistic, textured meshes from current 3D AI models. See below.

## Editing, viewing and exporting

- **Select** by clicking a model or its name in the Scene list.
- **Move / Rotate / Scale** with the gizmo, or press W, E or R.
- **Inspector**: rename, recolour, and set metalness and roughness. Duplicate, Delete, Drop to floor, Centre.
- **View**: lighting presets, Grid, Wireframe, Turntable and Frame.
- **Export** the selected model, or the whole scene if nothing is selected, as **GLB** (games, web, AR), **OBJ** (most 3D apps) or **STL** (3D printing). **Snapshot PNG** saves the current view.
- **Import** GLB, glTF, OBJ or STL files to edit them alongside your own models.

## Cloud AI and your fal.ai key

Cloud models are billed per generation by [fal.ai](https://fal.ai/) to **your own account**:

| Model | Input | Price per model* | Max detail | Good for |
|---|---|---|---|---|
| **Tripo H3.5** | Picture or text | $0.30–$0.75 | **5 million faces**, 8K PBR textures | The most detailed results |
| Hunyuan 3D 3.6 | Picture | $1.40 textured, $0.60 shape only | 2 million faces, 4K/8K textures | Clean topology, strong textures |
| TRELLIS 2 | Picture | $0.30 | — | Fast, faithful mesh from a photo |
| Tripo 2.5 | Picture | $0.30 | — | Game-ready meshes |
| Hunyuan3D 3 | Text | $0.375 | — | Detailed textured meshes |
| Rodin 2.5 Fast | Text | $0.10 | — | Quick drafts |
| BiRefNet (background removal) | Picture | ≈ $0 | — | Cut-outs before 3D |

**Tripo H3.5 settings and price:** texture None $0.30, Standard $0.40, Detailed $0.50, Extreme 8K $0.60. **Detailed geometry** adds $0.15 and raises the face limit from 2M to 5M. The Detail slider sets the face count from 10k to 5M. Defaults: Detailed geometry, Detailed texture, 1M faces = **$0.65**.

> Meshes with millions of faces can be 100 MB+ to download and heavy to orbit in the browser. Start around 500k–1M faces and go higher only when you need it, for example for 3D printing.

*Prices from fal.ai's model pages in December 2026. Check the model page before heavy use.

**Your key stays yours**
- You paste the key into the Cloud AI tab. It's sent only to fal.ai, in the request header.
- It's **never** stored in this repository or sent anywhere else.
- It's saved in your browser's localStorage only if you tick **Remember key**. Untick it to forget the key.
- Every visitor to the public site uses their own key, so nobody spends your credit.

Get a key at **fal.ai → Dashboard → Keys**.

> Running a public service for other people? Put the key on a small server (for example a Cloudflare Worker that forwards to `queue.fal.run`) instead of asking visitors for theirs.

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

Use a local server rather than opening the file directly, because browsers block ES modules on `file://`.

**Publishing:** the included workflow (`.github/workflows/pages.yml`) deploys the site to GitHub Pages on every push to `main`. Set **Settings → Pages → Source** to **GitHub Actions** once.

## Repository layout

```
klin-3d/
├── index.html                 # the whole app: UI, three.js scene, generators, exporters
├── .nojekyll                  # serve files as-is on GitHub Pages
├── docs/
│   ├── how-it-works.md        # deeper notes on each generator and the data model
│   └── images/                # screenshots used in this README
├── .github/
│   ├── workflows/pages.yml    # deploy to GitHub Pages
│   ├── ISSUE_TEMPLATE/        # bug report and feature request forms
│   └── pull_request_template.md
├── CONTRIBUTING.md
└── LICENSE                    # GPL-3.0
```

## Roadmap ideas

- More shapes in the offline library (animals, furniture, vehicles)
- Lathe tool: draw a profile and spin it into a vase or bottle
- Texture painting and image decals
- Shareable links for scenes
- Server-side key proxy for a hosted, pay-as-you-go version

## License

GPL-3.0. See [LICENSE](LICENSE). Three.js is MIT-licensed. Models you make with Cloud AI are subject to fal.ai's and each model provider's terms.
