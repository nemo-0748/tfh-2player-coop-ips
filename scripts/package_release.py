"""Build and verify the Luma3DS release zip and CHECKSUMS.sha256.

  python scripts/package_release.py VERSION      e.g. v1.2.0

Run from the repository root. Exits with an error if any check fails.
"""
import hashlib, re, sys, zipfile

TITLE_ID = "0004000000176F00"
PATCH = "patches/update_stage17_placement.ips"
ENTRY = f"luma/titles/{TITLE_ID}/code.ips"
CHEATS = f"luma/titles/{TITLE_ID}/cheats.txt"

name = f"tfh-2player-coop-{sys.argv[1]}-luma.zip"
path = "dist/" + name
data = open(PATCH, "rb").read()
cheats = open("cheats.txt", "rb").read().replace(b"\r\n", b"\n")

with zipfile.ZipFile(path, "w") as z:
    for entry, body in ((ENTRY, data), (CHEATS, cheats)):
        info = zipfile.ZipInfo(entry, (2026, 1, 1, 0, 0, 0))   # fixed time: same input, same zip
        info.compress_type = zipfile.ZIP_DEFLATED
        info.external_attr = 0o644 << 16
        z.writestr(info, body)


def check(ok, what):
    print(("PASS " if ok else "FAIL ") + what)
    if not ok:
        sys.exit("release is NOT ready")


with zipfile.ZipFile(path) as z:
    names = z.namelist()
    print("contents:", names)
    check(z.testzip() is None, "archive is not corrupt")
    check(any(re.fullmatch(r"luma/titles/[0-9A-F]{16}/code\.ips", n) for n in names), "patch is at the Luma3DS path")
    check(all(n.startswith("luma/") and "\\" not in n for n in names), "only luma/ at the top, forward slashes")
    check(not any("__MACOSX" in n or n.rsplit("/", 1)[-1].startswith(("._", ".DS_Store")) for n in names), "no macOS metadata")
    ips = z.read(ENTRY)
    check(len(ips) > 0 and ips[:5] == b"PATCH" and ips[-3:] == b"EOF", "IPS is non-empty with PATCH/EOF")
    check(ips == data, "IPS equals " + PATCH)
    check(z.read(CHEATS) == cheats and len(cheats) > 0, "cheats.txt is at the Luma3DS path and equals the source")
    codes = [l for l in cheats.decode("ascii").split("\n") if l and not l.startswith(("[", "#"))]
    check(all(re.fullmatch(r"[0-9A-F]{8} [0-9A-F]{8}", l) for l in codes), "every code line is 8 hex, space, 8 hex")

sha = lambda f: hashlib.sha256(open(f, "rb").read()).hexdigest()
with open("CHECKSUMS.sha256", "w", newline="\n") as f:
    for file, label in (("cheats.txt", "cheats.txt"), (PATCH, PATCH), (path, name)):
        f.write(f"{sha(file)}  {label}\n")
print("ready:", path)
