"""FastMCP server exposing Parametric SimReady OpenUSD Human compilation to AI agents."""
import contextlib, json, os, sys
from mcp.server.fastmcp import FastMCP
from .compiler import SimReadyHumanCompiler, OUTFIT_CATALOG, SKIN_TONES
from .cli import validate_usdz

mcp = FastMCP("simready-human-compiler")
_COMPILER = None

def _get_compiler():
    global _COMPILER
    if _COMPILER is None:
        with contextlib.redirect_stdout(sys.stderr):
            _COMPILER = SimReadyHumanCompiler()
    return _COMPILER

@mcp.tool()
def compile_simready_human(
    actor_id: str,
    height_m: float = 1.80,
    weight_kg: float = 80.0,
    age_years: float = 32.0,
    gender: float = 0.5,
    muscle: float = 0.55,
    skin_tone: str = "medium_warm",
    outfit: str = "warehouse_worker_hi_vis",
    out_dir: str = "./simready_out",
    add_demo_anim: bool = False,
) -> str:
    """Compile a parametric human spec into a physics-valid, SOMA-rigged SimReady OpenUSD (.usdz) package in ~1.2s on CPU.
    outfits: warehouse_worker_hi_vis | lab_researcher | heavy_technician
    skin_tones: light_warm | medium_warm | medium_olive | deep_brown
    Returns the JSON validation manifest including SHA-256 checksum, anthropometric mass/inertia summary, and .usdz path.
    """
    spec = {
        "actor_id": actor_id, "height_m": height_m, "weight_kg": weight_kg,
        "age_years": age_years, "gender": gender, "muscle": muscle,
        "skin_tone": skin_tone, "outfit": outfit, "target_simulator": "isaac_sim",
    }
    with contextlib.redirect_stdout(sys.stderr):
        usdz_path, manifest = _get_compiler().compile_to_usdz(spec, out_dir, add_demo_anim=add_demo_anim)
    manifest["usdz_abs_path"] = os.path.abspath(usdz_path)
    return json.dumps(manifest, indent=2)

@mcp.tool()
def validate_simready_usdz(usdz_path: str) -> str:
    """Independently inspect and validate an OpenUSD (.usdz) human archive for SimReady metersPerUnit, Z-up, UsdSkel, UsdPhysics colliders & mass."""
    return json.dumps(validate_usdz(usdz_path), indent=2)

if __name__ == "__main__":
    mcp.run()
