"""Rebuild an .ips from a clean code.bin and a JSON patch spec.

  python build_ips.py CODE_BIN SPEC.json OUT.ips [--compare EXISTING.ips]

The spec holds only the bytes the patch changes. Unchanged bytes that fall
inside a record are read from your own code.bin.
"""
import argparse, json, sys
import ipslib

ap = argparse.ArgumentParser()
ap.add_argument("code_bin"); ap.add_argument("spec"); ap.add_argument("out")
ap.add_argument("--compare")
a = ap.parse_args()

spec = json.load(open(a.spec, encoding="utf-8"))
original = open(a.code_bin, "rb").read()
if ipslib.sha256(original) != spec["code_bin_sha256"]:
    sys.exit("wrong code.bin: SHA-256 does not match the spec")

patched = bytearray(original)
for e in spec["edits"]:
    off, new = int(e["va"], 16) - ipslib.BASE_VA, bytes.fromhex(e["hex"])
    patched[off:off + len(new)] = new
assert len(patched) == len(original)

ranges = [(int(va, 16) - ipslib.BASE_VA, n) for va, n in spec.get("records", [])]
ips = ipslib.make(original, bytes(patched), ranges or None)
open(a.out, "wb").write(ips)
digest = ipslib.sha256(ips)
ok = digest == spec["ips_sha256"]
print(f"wrote {a.out}: {len(ips)} bytes, SHA-256 {digest}")
print("matches the spec's expected hash" if ok else "DOES NOT match the spec's expected hash")
if a.compare:
    same = open(a.compare, "rb").read() == ips
    ok = ok and same
    print(f"byte-for-byte equal to {a.compare}: {same}")
sys.exit(0 if ok else 1)
