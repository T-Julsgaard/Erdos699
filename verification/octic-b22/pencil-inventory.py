"""B22: inventory of the 20 interpolation pencils used by the 67376 certificates (check-octic-67376.py), from the
column metadata of Chhoda's screen `w14/own/i8_screen_n67376all.json`, and whether each pencil's own basis file is in
the archive's w14 directory. Usage (repository root): python verification/octic-b22/pencil-inventory.py W14_OWN W14_FULL"""
import json, sys, os
COLS = [90406, 90476, 90592, 90597, 90726, 90748, 90775, 90785, 90835, 90841, 90854, 90859, 90867, 90880, 90907,
        90920, 90926, 90928, 90929, 90930]
scr = json.load(open(os.path.join(sys.argv[1], "i8_screen_n67376all.json")))
cols = scr.get("columns") or scr["results"][0]["columns"]
out = []
for i in COLS:
    src = cols[i]["pair_source"]; g = src["geometry"]
    kind = "point" if "point_requirements" in src else "row"
    present = os.path.exists(os.path.join(sys.argv[2], src["file"]))
    out.append({"column": i, "file": src["file"], "sha256": src["sha256"], "degree": src["degree"], "kind": kind,
                "height_bits": g.get("height_bits"), "resultant_height_bits": g.get("resultant_height_bits"),
                "nonzero_for_n_ge_2_power": g["nonzero_for_n_ge_2_power"], "basis_in_archive": present,
                "requirements": src.get("point_requirements") or src.get("mu")})
    print(f"{i} deg {src['degree']:3d} {kind:5s} height {g.get('height_bits')} bits, resultant {g.get('resultant_height_bits')} bits, "
          f"nonzero above 2^{g['nonzero_for_n_ge_2_power']}, basis in archive: {present}")
json.dump(out, open("verification/octic-b22/pencils.json", "w"), indent=0)
