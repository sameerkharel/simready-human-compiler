# SimReady Human Compiler (`simready-human-compiler`)

[![License: Apache 2.0](assets/badges/license.svg)](LICENSE)
[![OpenUSD: 26.11 USDZ](assets/badges/openusd.svg)](https://huggingface.co/datasets/sameerkharel/SimReady-Humans-OpenUSD)
[![Skeleton: NVIDIA SOMA 78-Bone](assets/badges/soma.svg)](https://github.com/NVlabs/SOMA-X)
[![CPU Compile: 1.2s per Human](assets/badges/cpu.svg)](#measured-cpu-benchmarks)
[![MCP: Agent Ready](assets/badges/mcp.svg)](#mcp-server-integration-gpt--claude--cursor--isaac-sim)

**One Universal Apache-2.0 Human Frame. Infinite Physics-Valid, SimReady OpenUSD (`.usdz`) Humans in ~1.2 Seconds on CPU.**

`simready-human-compiler` is a headless, commercially safe, open-source Python compiler that converts compact anthropometric JSON specs (`height_m`, `weight_kg`, `age_years`, `gender`, `muscle`, `outfit`) into drop-in, validated **SimReady OpenUSD (`.usdz`)** human actors for **NVIDIA Isaac Sim, Isaac Lab, MuJoCo, PhysX, Newton, and Blender 5.2 LTS**—with **zero SMPL-X licensing restrictions** and **zero GPU required**.

![Parametric SimReady OpenUSD Human Compiler — 4-Panel Native Blender 5.2 Proof](assets/simready_v11_proof.jpg)
*Native Blender 5.2 LTS `.usdz` imports of three extreme body types compiled from one canonical Apache-2.0 ANNY frame (`52 kg / 1.58 m`, `86 kg / 1.82 m`, `115 kg / 1.93 m`): dressed lineup, close-up portrait with eye sockets & reflective safety vest, 15 collision-safe `UsdPhysics` capsules (X-Ray), and live deforming 78-bone NVIDIA `SOMA` `UsdSkelAnimation`.*

* **Download Pre-Compiled `.usdz` Sample Cast (`2.8 MB` each):** [`huggingface.co/datasets/sameerkharel/SimReady-Humans-OpenUSD`](https://huggingface.co/datasets/sameerkharel/SimReady-Humans-OpenUSD)
* **Part of the Unified Open-Source Physical AI & 3D Stack:** [Hugging Face Profile (`sameerkharel`)](https://huggingface.co/sameerkharel)

---

## Why `simready-human-compiler`?

Simulation asset catalogs (such as NVIDIA `simready-assets`) work cleanly for static props and industrial equipment—but **3D humans break one-off authoring pipelines**. Manually rigging, refitting clothing, culling interior skin, and tuning collision-safe physics across diverse body shapes (`52 kg` to `115+ kg`) is slow, fragile, and often blocked by non-commercial `SMPL-X` licensing.

**`simready-human-compiler` flips the workflow into a deterministic compiler:**

```text
character_spec.json (~35 tokens: height_m, weight_kg, age_years, outfit)
        │
        ▼  [1. Differentiable Metric Fitting — PyTorch + Apache-2.0 naver/anny]
Canonical 18,056-vert Human Mesh + 78-Bone NVIDIA SOMA Skeleton (Z-up, 1.0m units)
        │
        ├──▶ [2. Wardrobe & PPE Refitter]
        │      Inflated garments + retro-reflective hi-vis stripes + socketed
        │      eyes & brimmed hardhat + 1-ring eroded hidden-skin culling
        │
        ├──▶ [3. Clinical Anthropometric UsdPhysics Solver]
        │      Winter's 15-segment mass ratios (100% mass conservation), solid-capsule
        │      inertia tensors, non-adjacent self-collision radius clamping (>=8mm gap),
        │      mass-scaled joint torque/damping, and UsdPhysics.FilteredPairsAPI
        │
        ▼  [4. OpenUSD Packaging & 8-Point SimReady Audit (pxr.UsdUtils)]
worker_014.usdz  +  worker_014_manifest.json (SHA-256 checksummed, ready for Isaac Sim & Blender 5.2!)
```

---

## Feature Comparison

| Capability | Standard 3D Rig | Bare Body Model (`SMPL-X` / `ANNY`) | **`simready-human-compiler` (Ours)** |
| :--- | :---: | :---: | :---: |
| **Commercial-Safe Open License** | Varies | Mixed *(SMPL-X restricted)* | **Yes (100% Apache-2.0 / CC0)** |
| **Metric Height & Weight Differentiable Fit** | No | Manual / Partial | **Yes (`±2 mm` height, exact `kg` mass)** |
| **Canonical NVIDIA `SOMA` 78-Bone `UsdSkel`** | Manual | Partial | **Yes (78 bones incl. 50 finger joints + eyes)** |
| **Auto-Refitted Wardrobe + Hidden-Skin Culling** | Manual | No | **Yes (1-ring overlap culling, zero poke-through)** |
| **Anthropometric `UsdPhysics` Mass & Inertia** | No | No | **Yes (Winter's 15-segment clinical ratios)** |
| **Self-Collision Clamped Capsules + `FilteredPairs`** | No | No | **Yes (guaranteed `≥8mm` non-adjacent air gap)** |
| **SimReady OpenUSD (`.usdz`) + `Semantics` + SHA-256** | No | No | **Yes (drop-in for Isaac Sim / Blender / MuJoCo)** |

---

## Measured CPU Benchmarks

All benchmarks measured on standard **x86_64 CPU (no GPU)** with `anny 0.6.2`, `usd-core 26.11`, and native `bpy.ops.wm.usd_import` in **Blender 5.2.6 LTS**:

| Compiled OpenUSD Asset (`.usdz`) | Target Anthropometry | Compiled Fit | Compile Time (CPU) | Archive Size | Blender 5.2 Import | SimReady Validation |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: |
| **`researcher_001.usdz`** *(Lab Researcher)* | `1.58 m` / `52.0 kg` | `1.5800 m` / `52.00 kg` | 4.08 s *(cold)* | 2.92 MB | 220 ms | **PASS (8/8)** |
| **`worker_014.usdz`** *(Warehouse Hi-Vis)* | `1.82 m` / `86.0 kg` | `1.8200 m` / `86.00 kg` | **1.19 s** | 2.85 MB | **111 ms** | **PASS (8/8)** |
| **`technician_099.usdz`** *(Heavy Tech)* | `1.93 m` / `115.0 kg` | `1.9300 m` / `115.00 kg` | **1.46 s** | 2.92 MB | **105 ms** | **PASS (8/8)** |
| **`worker_014_animated.usdz`** *(Live `UsdSkel`)* | `1.82 m` / `86.0 kg` | `1.8200 m` / `86.00 kg` | **1.18 s** | 2.89 MB | **112 ms** | **PASS (8/8)** |

### Anthropometric `UsdPhysics` Mass, Radius & Joint Torque Scaling

| Segment (`UsdPhysics` Capsule) | `researcher_001` (`52 kg`) | `worker_014` (`86 kg`) | `technician_099` (`115 kg`) |
| :--- | :---: | :---: | :---: |
| **Torso** (`35.5%` body mass) | `18.46 kg` • `r=0.127m` • `97 Nm` | `30.53 kg` • `r=0.147m` • `161 Nm` | `40.83 kg` • `r=0.161m` • `215 Nm` |
| **Head** (`8.1%` body mass) | `4.21 kg` • `r=0.119m` • `24 Nm` | `6.97 kg` • `r=0.132m` • `40 Nm` | `9.32 kg` • `r=0.137m` • `54 Nm` |
| **Left / Right Thigh** (`10.0%` each) | `5.20 kg` • `r=0.081m` • `111 Nm` | `8.60 kg` • `r=0.086m` • `183 Nm` | `11.50 kg` • `r=0.100m` • `245 Nm` |
| **Left / Right Upper Arm** (`2.8%` each) | `1.46 kg` • `r=0.047m` • `45 Nm` | `2.41 kg` • `r=0.060m` • `75 Nm` | `3.22 kg` • `r=0.070m` • `100 Nm` |

---

## 60-Second Quick Start

### 1. Install
```bash
git clone https://github.com/sameerkharel/simready-human-compiler.git
cd simready-human-compiler
pip install -e ".[mcp]"
```

### 2. Compile a SimReady Human (`.usdz`) from JSON
```bash
# Single SimReady OpenUSD human (~1.2s on CPU!)
simready-human compile --spec examples/worker_014.json --out dist/

# Include a 30-frame UsdSkelAnimation deformation test:
simready-human compile --spec examples/worker_014.json --out dist/ --demo-anim

# Batch-compile an entire crowd of diverse anthropometric humans:
simready-human batch --spec-dir examples/ --out dist/

# Independently validate any .usdz archive:
simready-human validate --usdz dist/worker_014.usdz
```

### 3. Python API
```python
from simready_human import SimReadyHumanCompiler

compiler = SimReadyHumanCompiler()
usdz_path, manifest = compiler.compile_to_usdz({
    "actor_id": "worker_014",
    "height_m": 1.82,
    "weight_kg": 86.0,
    "age_years": 34,
    "gender": 0.12,
    "muscle": 0.65,
    "skin_tone": "medium_warm",
    "outfit": "warehouse_worker_hi_vis",
    "target_simulator": "isaac_sim",
}, out_dir="./dist")
print(usdz_path, manifest["simready_pass"], manifest["sha256"][:16])
```

---

## MCP Server Integration (GPT / Claude / Cursor / Isaac Sim)

Give any LLM coding or simulation agent 1-call SimReady human generation (~35 tokens instead of thousands of lines of fragile rigging code):

```json
{
  "mcpServers": {
    "simready-human-compiler": {
      "command": "python",
      "args": ["-m", "simready_human.mcp_server"]
    }
  }
}
```

Exposed MCP tools:
* `compile_simready_human(actor_id, height_m, weight_kg, age_years, gender, muscle, skin_tone, outfit, out_dir, add_demo_anim)` -> returns full SHA-256 SimReady validation manifest + `.usdz` path.
* `validate_simready_usdz(usdz_path)` -> verifies `metersPerUnit`, `upAxis`, `UsdSkel`, `UsdPhysics` colliders & exact total mass.

---

## Unified Zero-Loop Physical AI & Agentic 3D Stack

| Layer | Open-Source Project | Role in the Zero-Loop 3D & Physical AI Stack |
| :--- | :--- | :--- |
| **Unified MCP Orchestrator** | [**`zeroloop-3d-mcp` (`v1.0`)**](https://github.com/sameerkharel/zeroloop-3d-mcp) | 4-tool FastMCP server (`-92.4%` Frontier BPE tokens, `12/12` live Blender 5.2 pass, 522+ CC0 Poly Haven assets, `0 VRAM` local AI) |
| **Layer 1 (Actor Compiler)** | [**`simready-human-compiler`**](https://github.com/sameerkharel/simready-human-compiler) ([`.usdz` Cast](https://huggingface.co/datasets/sameerkharel/SimReady-Humans-OpenUSD)) | Compiles `{height, weight, age, outfit}` → **SimReady OpenUSD (`.usdz`)** human (`SOMA-78`) in `1.2s` on CPU |
| **Layer 2 (Director & Ripple)** | [**`WorldDirector-3B-v2-GSPO-GGUF`**](https://huggingface.co/sameerkharel/WorldDirector-3B-v2-GSPO-GGUF) *(upgrades `WorldProxy-3B` + `CharCore-2B`)* | Support-Graph DAG, collision-free `Root2D` Kimodo corridors & coupled ripple edits (`100%` CPU ripple pass, `0 VRAM`) |
| **Layer 3 (Visual & Motion QA)** | [**`3D-RepairCritic-3B-v4.0-OmniMotion-GGUF`**](https://huggingface.co/sameerkharel/3D-RepairCritic-3B-v4.0-OmniMotion-GGUF) + [`0.8B / 2B / 4B`](https://github.com/sameerkharel/3d-repair-critic) | Pure-CPU Vision-RLVR verifier (**`98.0%` CPU Macro-F1, `0.0%` FP, `100%` rigged character bugs**) |

---

## Honest Engineering Limitations & Roadmap (`v1.2`)
* **Procedural Garment Silhouettes:** `v1.1` generates auto-refitted, smoothed surface-offset garments (`hi_vis_vest`, `lab_coat`, `hi_vis_jacket`, `pants`, `boots`) directly from the deformed body mesh rather than loose cloth-draped garment patterns; tailored CC0 MakeHuman/MPFB2 garment meshes and baked UV texture atlases are planned for `v1.2`.
* **Facial Actions (`ARKit` 52):** The `SOMA` rig includes `Jaw`, `LeftEye`, and `RightEye` bones; optional `UsdSkel` blendshape export for ANNY's 52 facial action units is planned for `v1.2` (disabled by default in `v1.1` to keep CPU memory under `500 MB`).
* **Shader Export:** Uses portable `UsdPreviewSurface` PBR materials compatible with both Blender 5.2 and Omniverse/Isaac Sim; native NVIDIA MDL OmniPBR material bindings are on the `v1.2` roadmap.

---

## License & Attributions
* **Compiler Code & Scripts:** Apache-2.0 ([LICENSE](LICENSE)).
* **Parametric Human Body Model:** Built on [**ANNY (`naver/anny`)**](https://github.com/naver/anny) (Apache-2.0, grounded in MakeHuman CC0 phenotype blendshapes).
* **Skeleton Standard:** Aligned to the **78-bone NVIDIA `SOMA`** humanoid skeleton naming & hierarchy conventions.
* **OpenUSD Packaging:** Powered by **Pixar OpenUSD (`usd-core`)**.
* **Anthropometric Mass Ratios:** Based on David A. Winter, *Biomechanics and Motor Control of Human Movement* (4th ed.).

## Citation
```bibtex
@software{kharel2026simreadyhuman,
  title        = {SimReady Human Compiler: Parametric Apache-2.0 ANNY to OpenUSD (UsdSkel + UsdPhysics + UsdSemantics) 3D Human Compiler},
  author       = {Kharel, Sameer},
  year         = {2026},
  month        = {December},
  version      = {1.1.0},
  publisher    = {GitHub & Hugging Face},
  url          = {https://github.com/sameerkharel/simready-human-compiler}
}
```
