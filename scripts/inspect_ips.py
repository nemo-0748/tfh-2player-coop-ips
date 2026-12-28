"""Decode every record of an .ips. Optional: label them from a spec.

  python inspect_ips.py FILE.ips [--spec SPEC.json]
"""
import argparse, json
import ipslib

ap = argparse.ArgumentParser()
ap.add_argument("ips"); ap.add_argument("--spec")
a = ap.parse_args()
data = open(a.ips, "rb").read()
edits = json.load(open(a.spec, encoding="utf-8"))["edits"] if a.spec else []

records = ipslib.parse(data)
print(f"{a.ips}: {len(data)} bytes, {len(records)} records, SHA-256 {ipslib.sha256(data)}")
for n, (off, body) in enumerate(records, 1):
    va = off + ipslib.BASE_VA
    print(f"\n#{n:<3} offset 0x{off:06X}  VA 0x{va:06X}  length {len(body)}")
    labels = []
    for e in edits:
        start = int(e["va"], 16)
        if start < va + len(body) and start + len(e["hex"]) // 2 > va and e["what"] not in labels:
            labels.append(e["what"])
    for text in labels:
        print(f"     {text}")
    for i in range(0, len(body), 16):
        print(f"     {va + i:06X}: {body[i:i + 16].hex(' ')}")
