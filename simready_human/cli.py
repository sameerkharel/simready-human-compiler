"""CLI for Parametric SimReady 3D Human Compiler.
Examples:
  simready-human compile --spec examples/worker_014.json --out dist/
  simready-human compile --spec examples/worker_014.json --out dist/ --demo-anim
  simready-human batch --spec-dir examples/ --out dist/
  simready-human validate --usdz dist/worker_014.usdz
"""
import argparse, glob, json, os, sys
from pxr import Usd, UsdGeom, UsdSkel, UsdPhysics
from .compiler import SimReadyHumanCompiler

def validate_usdz(usdz_path: str) -> dict:
    stage = Usd.Stage.Open(usdz_path)
    if stage is None:
        raise RuntimeError(f"Could not open USDZ stage: {usdz_path}")
    mpu = UsdGeom.GetStageMetersPerUnit(stage)
    up  = UsdGeom.GetStageUpAxis(stage)
    n_skel = n_meshes = n_colliders = n_joints = 0
    total_mass = 0.0
    for prim in stage.Traverse():
        if prim.IsA(UsdSkel.Skeleton): n_skel += 1
        if prim.IsA(UsdGeom.Mesh):     n_meshes += 1
        if prim.HasAPI(UsdPhysics.CollisionAPI): n_colliders += 1
        if prim.HasAPI(UsdPhysics.MassAPI):
            m = UsdPhysics.MassAPI(prim).GetMassAttr().Get()
            if m: total_mass += float(m)
        if prim.IsA(UsdPhysics.Joint): n_joints += 1
    report = {
        "file": os.path.basename(usdz_path),
        "metersPerUnit": mpu,
        "upAxis": str(up),
        "skeletons": n_skel,
        "skinned_meshes": n_meshes,
        "physics_colliders": n_colliders,
        "physics_joints": n_joints,
        "total_mass_kg": round(total_mass, 3),
        "simready_valid": (abs(mpu - 1.0) < 1e-6 and up == UsdGeom.Tokens.z and n_skel >= 1 and n_colliders >= 10 and total_mass > 5.0),
    }
    return report

def main():
    ap = argparse.ArgumentParser(prog="simready-human", description="Compile parametric JSON specs into SimReady OpenUSD (.usdz) humans.")
    sub = ap.add_subparsers(dest="cmd", required=True)

    p_c = sub.add_parser("compile", help="Compile a single character_spec.json into a validated .usdz package")
    p_c.add_argument("--spec", required=True, help="Path to JSON spec file")
    p_c.add_argument("--out", default="dist", help="Output directory")
    p_c.add_argument("--demo-anim", action="store_true", help="Include 30-frame UsdSkelAnimation deformation test")

    p_b = sub.add_parser("batch", help="Batch-compile a folder of character specs")
    p_b.add_argument("--spec-dir", required=True, help="Directory of *.json specs")
    p_b.add_argument("--out", default="dist", help="Output directory")

    p_v = sub.add_parser("validate", help="Run SimReady OpenUSD structural & UsdPhysics validation on a .usdz")
    p_v.add_argument("--usdz", required=True, help="Path to .usdz archive")

    args = ap.parse_args()
    if args.cmd == "validate":
        rep = validate_usdz(args.usdz)
        print(json.dumps(rep, indent=2))
        sys.exit(0 if rep["simready_valid"] else 1)

    comp = SimReadyHumanCompiler()
    if args.cmd == "compile":
        spec = json.load(open(args.spec))
        _, man = comp.compile_to_usdz(spec, args.out, add_demo_anim=args.demo_anim)
        print(json.dumps(man, indent=2))
    elif args.cmd == "batch":
        for sp_path in sorted(glob.glob(os.path.join(args.spec_dir, "*.json"))):
            spec = json.load(open(sp_path))
            comp.compile_to_usdz(spec, args.out, add_demo_anim=False)

if __name__ == "__main__":
    main()
