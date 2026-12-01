---
name: sufficit-graphics
description: "Build 3D views in Blazor with the Sufficit.Graphics C# library: load glTF, build and edit scenes, animate, pick objects and light them with the WebGPU renderer. Use when asked for a product viewer, configurator, digital twin, 3D dashboard or game rendering in .NET, or to work on code that references Sufficit.Graphics."
metadata:
  author: "Sufficit"
  version: "1.4.0"
---

# Sufficit.Graphics

`Sufficit.Graphics` is a Blazor 3D visualisation component written in C#: the scene lives in .NET, and a WebGPU
renderer draws it with physically based rendering. Source, plan and live viewer:
<https://github.com/sufficit/sufficit-graphics>. Packages are on nuget.org as `1.0.<build>`; reference them with
`1.*`.

The API can still change between builds. Before writing code against it, read the public members in the installed
package or in the repository, and prefer them over this text when they differ.

## When to use it, and when not

Use it for product viewers, configurators, digital twins and 3D dashboards inside a Blazor application, and for
reading, writing or inspecting glTF in .NET without a GPU (servers, tests, tools).

It draws games too: the open-source game [Ultima](https://github.com/sufficit/sufficit-game-ultima) is moving its
scene to this renderer. The library is the renderer, not the whole engine: it has no editor, no physics world, no
scripting runtime and no asset pipeline, so the game layer (input, movement, camera, rules) comes from the game. For
a game, load `game-development` first. Rain, water, wind and volumetric fog exist but are frozen. There is one
renderer: a browser without WebGPU gets a message, not a fallback.

## Packages

| Package | Use |
|---|---|
| `Sufficit.Graphics` | Scene model: `Scene`, `Node`, `Mesh`, `Material`, lights, cameras, skins, animation, `MeshBuilder`, ray casting. No GPU. |
| `Sufficit.Graphics.Formats.Gltf` | `GltfReader` (glTF, GLB, meshopt) and `GltfWriter` (GLB). |
| `Sufficit.Graphics.Formats.Gltf.Draco` | `UseDraco()` for Draco-compressed glTF, in managed code (works in WebAssembly). |
| `Sufficit.Graphics.Formats.Blender` | `BlenderConverter`: FBX and USD to a scene through Blender 4.2+ on the machine (desktop and server only). |
| `Sufficit.Graphics.Formats.Obj` | `ObjReader` (OBJ, MTL). |
| `Sufficit.Graphics.WebGpu` | `<WebGpuView>` and `WebGpuRenderer` for Blazor. |
| `Sufficit.Graphics.WebGpu.Native` | `NativeRenderer`: the same renderer offscreen on desktop and server (Dawn), to PNG. For thumbnails, servers and tests. |
| `Sufficit.Graphics.Physics` | Character balance helpers. Game oriented; not needed for visualisation. |

Conventions: right-handed, +Y up, metres, `System.Numerics` types, glTF light units (lux for directional lights,
candela for point and spot lights).

## Show a model

```razor
@using Sufficit.Graphics
@using Sufficit.Graphics.Formats.Gltf
@using Sufficit.Graphics.WebGpu
@inject HttpClient Http

<div style="height:480px">
    <WebGpuView Scene="_scene" OnReady="r => _renderer = r" />
</div>

@code {
    private Scene? _scene;
    private WebGpuRenderer? _renderer;

    protected override async Task OnInitializedAsync() =>
        _scene = GltfReader.Read(await Http.GetByteArrayAsync("models/chair.glb"));
}
```

- The view fills its parent, so give the parent a height.
- The script and the shaders ship inside the package (`_content/Sufficit.Graphics.WebGpu`); add nothing to
  `index.html`.
- A `.gltf` with external files needs `GltfReadOptions.ResolveUri` to return the bytes of each URI. Prefer GLB.
- The page must be served over HTTPS or from localhost, or the browser hides WebGPU.

## Build or change a scene in code

```csharp
var paint = new Material { Name = "paint", BaseColorFactor = new(.8f, .1f, .1f, 1), MetallicFactor = 0, RoughnessFactor = .4f };
var scene = new Scene();
var box = scene.Add(new Node("box") { Translation = new(0, .5f, 0), Mesh = MeshBuilder.ToMesh("box", MeshBuilder.Box(new(1, 1, 1), paint)) });
var lamp = scene.Add(new Node("lamp") { Translation = new(2, 3, 2), Light = new Light { Kind = LightKind.Point, Intensity = 800 } });
```

The scene is live. After it is displayed, any of these is drawn on the next frame, and only new resources are
uploaded:

- Add or remove nodes (`scene.Add`, `scene.Nodes.Remove`, `node.AddChild`, `node.RemoveChild`), or set `node.Visible`.
- Move nodes: `Translation`, `Rotation`, `Scale`.
- Replace `node.Mesh`, or a primitive's `Material`.
- Edit a material in place: `paint.BaseColorFactor = new(0, .4f, 1, 1);`
- Add, remove or edit lights. Point and spot lights use clustered shading, so hundreds of them are fine (up to 4,096);
  directional lights are limited to 8.

Limits to respect:

- Changing the arrays of an existing `MeshPrimitive` is not detected. Assign a new primitive or mesh instead.
- Meshes, materials and textures that nothing references any more are released from the GPU on the next frame. To
  take something off screen for a while and bring it back, set `node.Visible = false` instead of removing it: hidden
  nodes keep their resources, removed ones are uploaded again when they return.
- Nodes that share the same mesh and material are drawn in one instanced call. Reuse the `Mesh` and `Material`
  objects for repeated parts instead of loading copies.

## Animate

```razor
<WebGpuView Scene="_scene" OnFrame="Frame" />

@code {
    private readonly AnimationPlayer _player = new();   // Sufficit.Graphics.Animation

    private void Start() => _player.Play(_scene!.FindAnimation("Open")!, fadeSeconds: .25f);

    private ValueTask Frame(double seconds)
    {
        _player.Update((float)seconds);
        return ValueTask.CompletedTask;
    }
}
```

Keep `OnFrame` synchronous: return `ValueTask.CompletedTask` and do not `await` in it. A frame whose callback
completes synchronously is built and drawn without an asynchronous round trip; one that awaits takes a slower path.
Do not call `StateHasChanged` every frame; update the page a few times per second at most.

## Pick objects

```razor
<WebGpuView Scene="_scene" OnPick="Picked" />

@code {
    private void Picked(PointerPick pick)
    {
        if (pick.Hit is not { } hit) return;                       // the click missed every mesh
        // hit.Node, hit.Primitive, hit.Triangle, hit.Point (world), hit.Normal (world), hit.Distance (metres)
        hit.Primitive.Material!.EmissiveFactor = new(1, .6f, .1f);
    }
}
```

A press released without dragging counts as a click. For hover or custom input, call
`renderer.Pick(x, y)` with the position as fractions of the canvas (0 to 1 from the top left), or
`scene.Raycast(ray)` with your own ray. Materials are shared between nodes that use the same asset: to highlight one
node, give it its own material first.

## Camera, lighting and look

`WebGpuRenderer` (from `OnReady`) exposes:

- `Camera`: an orbit camera (`Target`, `Radius`, `Alpha`, `Beta`, `FieldOfView`). `FrameScene()` fits the scene. Set
  `FrameCamera="false"` on the view to keep your own framing, and `Options` with `Interactive = false` to stop the
  user orbiting.
- `Lighting`: `Environment` (a neutral studio by default; `EnvironmentMap.FromRadianceHdr(bytes)` loads a `.hdr`),
  `EnvironmentIntensity`, `ShowEnvironment`, `Background`, `Exposure`, `ToneMapping`, `Shadows`, `Bloom`,
  `AmbientOcclusion`, and the default sun used when the scene has no lights (`SunDirection`, `SunIntensity`).
- `WebGpuViewOptions` (read once, on first render): `Ground` (a plane under the content), `SampleCount`,
  `ShadowMapSize`, `ClearColor`, `Interactive`.

For product shots keep the default neutral environment and tone mapping; they were calibrated against the Khronos
render fidelity scenes. Change one thing at a time and look at the result.

## When WebGPU is missing

The view shows a short message and a hint in place of the canvas. To show your own content:

```razor
<WebGpuView Scene="_scene">
    <Unavailable Context="gpu">
        <p>@gpu.Message @gpu.Hint</p>
    </Unavailable>
</WebGpuView>
```

`gpu.Reason` is `InsecureContext`, `NotSupported`, `NoAdapter` or `Failed`. `WebGpuRenderer.ProbeAsync(js)` gives the
same answer before the view exists, for example to offer a static image instead. Never promise the user a 3D view
without handling this case: Chrome on Linux has no WebGPU adapter by default.

## Prepare assets

- Ask for GLB with metallic-roughness materials. Specular-glossiness files are converted on load.
- FBX and USD: `BlenderConverter.Create().Load("model.fbx")` on a desktop or server with Blender 4.2 or later (found on
  `PATH` or through `SUFFICIT_BLENDER`). It cannot run in the browser: convert on the server and send GLB to the page.
- Compress geometry and animation with `gltfpack -cc`: `EXT_meshopt_compression` is decoded in C#.
- Compress textures to KTX2 (`gltfpack -tc`, native build): they are transcoded to the GPU's compressed format and
  use a quarter of the video memory. The transcoder is downloaded by the browser only when a KTX2 texture appears.
- Draco: add `Sufficit.Graphics.Formats.Gltf.Draco` and read with `new GltfReadOptions().UseDraco()`. Without it a
  Draco file fails with a message naming the package. Meshopt needs nothing extra.
- Inspect before shipping with the `sufficit-graphics` .NET tool (`Sufficit.Graphics.Cli`): `inspect` loads the asset
  and reports what it contains, `convert` turns OBJ, FBX or USD into GLB, `render` draws a PNG offscreen.

## Performance

- Publish with ahead-of-time compilation (`<RunAOTCompilation>true</RunAOTCompilation>`, `wasm-tools` workload) when
  a scene has thousands of nodes. 4,000 static parts cost about 8 ms of C# per frame interpreted (less with AOT), on
  any GPU: that work is per node, so a faster graphics card does not reduce it. Small scenes do not need AOT.
- Parts that do not move cost almost nothing per frame; moving nodes, skinned meshes and morph targets are what the
  frame pays for. Keep static scenery static instead of rewriting its transforms every frame.
- Measured on 2026-11-29 at 1280x720: every demo scene holds 60 fps on a discrete NVIDIA RTX 3050 and on an integrated
  AMD GPU. The exception on the integrated GPU is hundreds of moving lights (260 lights: 18 fps). Volumetric fog is the
  most expensive effect; shadows, bloom and MSAA cost little.
- KTX2 textures are transcoded in background workers, so large compressed textures do not freeze the page.
- `await renderer.StatsAsync()` returns the adapter, frames per second, draws, instances, the C# and JavaScript time per
  frame, and `Resident` and `Released` (GPU resources held, and freed since the load). Read it before optimising; a
  `Resident` count that keeps growing means the page is creating new materials or meshes instead of reusing them.

## Test without a browser

The scene model has no GPU dependency, so logic is unit tested directly:

```csharp
var scene = GltfReader.Load("chair.glb");
Assert.NotNull(scene.FindNode("Seat"));
var hit = scene.Raycast(new Ray(new(0, 5, 0), -Vector3.UnitY));   // Sufficit.Graphics.Geometry
Assert.Equal("Seat", hit?.Node.Name);
```

To check pixels without a browser, render offscreen with the same shaders (`Sufficit.Graphics.WebGpu.Native`; on Linux
it needs `libc++1` and `libunwind`):

```csharp
if (NativeRenderer.TryCreate(out var renderer, out var reason))
{
    using (renderer!)
    {
        renderer.Load(scene);
        renderer.Render(800, 600).SavePng("chair.png");
        Assert.Empty(renderer.Messages);                              // GPU validation messages
    }
}
```

`TryCreate` returns false with a reason on machines without a GPU adapter; skip the test there instead of failing.

The Blazor view itself needs a real browser. Check it with a browser automation tool: the canvas must draw, the console
must show no WGSL or validation errors, and the "WebGPU missing" case must show the message.

Headless Chrome traps:

- On NVIDIA, pass `--enable-unsafe-webgpu --enable-features=Vulkan --use-vulkan=native --disable-vulkan-surface
  --use-angle=vulkan`. Without `--use-vulkan=native` WebGPU silently gets the software adapter (SwiftShader) while the
  page still reports 60 fps. Always read the adapter in `StatsAsync()` before trusting a number.
- On servers without a display, a page screenshot of the WebGPU canvas can be black although the GPU drew correctly.
  Read the pixels on the GPU instead; the library repository has `tools/bench/gpu-capture.mjs` for this.
- Without a GPU, SwiftShader works for correctness checks but runs at a few frames per second: never judge performance
  on it.

## Before saying it works

1. The page was opened in a browser with WebGPU and the model is visible, lit and correctly scaled.
2. The browser console has no errors.
3. The page was also opened without WebGPU (or `ProbeAsync` was exercised) and shows the message.
4. Clicking and any scene change the feature needs were tried, not assumed.

If a needed capability is missing (cube or array KTX2 files, shadows from transparent objects), say so and point to the plan in the repository instead of working around it silently.
