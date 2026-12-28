"""Shared IPS helpers. Contains no game data."""
import hashlib, struct

BASE_VA = 0x100000                      # file offset = virtual address - 0x100000
CAVE = (0x6A904C, 0x6AA000)             # zero padding at the end of .text in v2.1.0
MERGE_GAP = 3                           # changed bytes <= 3 apart share one record


def sha256(data):
    return hashlib.sha256(data).hexdigest()


def parse(ips):
    assert ips[:5] == b"PATCH", "not an IPS file"
    i, records = 5, []
    while ips[i:i + 3] != b"EOF":
        offset = int.from_bytes(ips[i:i + 3], "big")
        length = int.from_bytes(ips[i + 3:i + 5], "big")
        assert length, "RLE records are not used by this project"
        records.append((offset, ips[i + 5:i + 5 + length]))
        i += 5 + length
    assert i + 3 == len(ips), "data after EOF"
    return records


def make(original, patched, ranges=None):
    """IPS bytes for the difference between two equal-sized images."""
    assert len(original) == len(patched)
    changed = [i for i in range(len(original)) if original[i] != patched[i]]
    out, i = bytearray(b"PATCH"), 0
    if ranges:                          # explicit (offset, length) records
        for off, n in ranges:
            out += off.to_bytes(3, "big") + n.to_bytes(2, "big") + patched[off:off + n]
        covered = {k for off, n in ranges for k in range(off, off + n)}
        assert set(changed) <= covered, "a changed byte is outside every record"
        return bytes(out + b"EOF")
    while i < len(changed):
        j = i
        while j + 1 < len(changed) and changed[j + 1] - changed[j] <= MERGE_GAP:
            j += 1
        start, end = changed[i], changed[j] + 1
        assert start != 0x454F46 and end - start < 0x10000
        out += start.to_bytes(3, "big") + (end - start).to_bytes(2, "big") + patched[start:end]
        i = j + 1
    return bytes(out + b"EOF")
