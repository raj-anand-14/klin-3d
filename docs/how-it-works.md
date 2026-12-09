# How Kiln 3D works

## One scene, many sources
All models live in one `THREE.Group` called the scene root. Each generator returns a normal three.js object, which is added to the root and dropped onto the floor (y = 0). The editor, viewer, exporters and history only ever look at that root, so a model from any source can be edited and exported in the same way.

## Parts format (Describe)
Describe models are lists of parts:

```json
{
  "name": "Pine tree",
  "parts": [
    {"shape": "cylinder", "size": [0.25, 0.6, 0.25], "position": [0, 0.3, 0], "color": "#6b4a2b"},
    {"shape": "cone", "size": [1.4, 1.0, 1.4], "position": [0, 0.95, 0], "color": "#2f6b3a"}
  ]
}
```

- Every shape is built at unit size (it fits a 1×1×1 box) and scaled by `size`. `rotation` is in degrees.
- Shapes: box, sphere, cylinder, cone, torus, capsule, wedge, dome, plane, tetrahedron, octahedron, dodecahedron, icosahedron.
- The parts list is stored on the model (`userData.parts`), which is what lets Refine rewrite a model in words.

## Image to 3D
1. The picture is drawn to an offscreen canvas at the chosen resolution (longest side 32 to 200 px).
2. A mask keeps pixels that are not transparent and, when "Drop light background" is ticked, not near-white.
3. **Relief**: a `PlaneGeometry` with one vertex per pixel. Height = brightness × depth, colours copied into vertex colours (converted from sRGB). Triangles outside the mask are removed.
4. **Pixel extrude**: one box per masked pixel, depth tied to brightness, all merged into a single geometry with `mergeGeometries` so it stays fast.

## Cloud AI (fal.ai queue API)
1. `POST https://queue.fal.run/<model-id>` with header `Authorization: Key <your key>` and a JSON body (`prompt` or `image_url`; pictures are sent as data URIs).
2. Poll the returned `status_url` every 2.5 seconds until the status is `COMPLETED` (gives up after 10 minutes).
3. Fetch `response_url`, find the GLB (`model_glb`, `model_mesh` or `model_urls.glb`), download it and parse it with `GLTFLoader`.
4. Scale the model so its longest side is 2 units and add it to the scene.

## History and library
After each change, `root.toJSON()` is pushed onto a 30-step stack, and undo/redo rebuild the scene with `ObjectLoader`. The library stores the same JSON plus a 240×180 JPEG thumbnail in `localStorage` (up to 24 entries). Very large meshes may not fit, so export those instead.

## Exports
`GLTFExporter` (binary GLB), `OBJExporter` and `STLExporter` (binary) from three.js addons. Export uses the selected object, or the whole scene when nothing is selected.
