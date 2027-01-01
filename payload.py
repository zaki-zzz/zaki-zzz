"""Replay the LanMend Beta 8 archive-prefix receipts. Counts exclude protocol traffic."""
import hashlib
import json
from collections import Counter
from itertools import combinations

PAGE, SIZE = 4096, 4 * 1024**2
# Original Actions receipts, SHA-256 of LF bytes, release-pages/provenance.json.
PINS = {
    "linux.json": "b1727b77dc424db3b2a54ba39b9736891a9ffc6f84d8284465d83a0792181203",
    "macos.json": "11aa5e337e8d4345c74ff14e2866916e3191f30ae2c0cf5934cfa429d56f2988",
    "windows.json": "8e3c1bf7955387dcd30b1b167b52124dd0763e65dcb8442872e8e2063e9378a3",
}
MASKS = tuple(map("".join, combinations("01234567", 4)))


def _ranges(mask, block):
    """Subtract intact adjacent pairs in either donor from the damaged region."""
    end = 8 * PAGE // block
    missing = set(range(end))
    for donor_a in (True, False):
        bad = {(i * PAGE + 17) // block for i in range(8) if (str(i) in mask) == donor_a}
        for i in range(end):  # Both copies have an intact block beyond the region.
            if i not in bad and i + 1 not in bad:
                missing.difference_update((i, i + 1))
    ranges = []
    for i in sorted(missing):
        if ranges and ranges[-1][1] == i * block:
            ranges[-1][1] += block
        else:
            ranges.append([i * block, (i + 1) * block])
    return ranges


def _case(row, mask, order, target, donors):
    if row["donors"] != (donors if order == "ab" else donors[::-1]):
        raise ValueError("donor order")
    remote, first, second, page_map, gaps, digest = row["cli"]
    # B can supply overlapping clean content when scanned first.
    from_b = second if order == "ab" else first
    if (not len(mask) * PAGE <= from_b <= 1024**2 or remote != 0 or page_map <= 0
            or first + second + remote != SIZE or gaps is not None or digest != target):
        raise ValueError("LanMend output or byte accounting")
    totals = Counter(cases=1, full_bytes=SIZE, lanmend_bytes=remote,
                     lanmend_cases=int(remote > 0), lanmend_map_bytes=page_map)
    for block in (1024, 4096):
        observed = row[str(block)]
        expected = _ranges(mask, block)
        size = sum(end - start for start, end in expected)
        if (observed["output_sha256"] != target or observed["block"] != block
                or observed["hash_lengths"] != "2,2,4" or observed["ranges"] != expected
                or observed["payload"] != size or observed["requests"] != int(size > 0)
                or observed["control"] <= 0):
            raise ValueError(f"zsync {block} mismatch")
        prefix = f"zsync_{block // 1024}k_"
        totals[prefix + "bytes"] = observed["payload"]
        totals[prefix + "cases"] = int(size > 0)
        totals[prefix + "requests"] = observed["requests"]
        totals[prefix + "ranges"] = len(expected)
        totals[prefix + "control_bytes"] = observed["control"]
    return totals


def replay(files: dict[str, bytes]) -> dict[str, int]:
    """Verify recorded outcomes, with full_bytes as a hypothetical full copy per case."""
    if files.keys() != PINS.keys():
        raise ValueError("expected three archive receipts")
    totals, targets = Counter(), set()
    grid = {f"{mask}-{order}" for mask in MASKS for order in ("ab", "ba")}
    for name, pin in PINS.items():
        raw = files[name]
        if hashlib.sha256(raw).hexdigest() != pin:
            raise ValueError(f"{name} receipt digest mismatch")
        data = json.loads(raw)
        rows, target = data["cases"], data["source"]
        if (data["schema"] != 1 or data["platform"] + ".json" != name
                or target in targets or rows.keys() != grid
                or len({d for r in rows.values() for d in r["donors"]}) != len(grid)):
            raise ValueError(f"{name} identity or grid mismatch")
        targets.add(target)
        for mask in MASKS:
            donors = rows[mask + "-ab"]["donors"]
            for order in ("ab", "ba"):
                totals.update(_case(rows[f"{mask}-{order}"], mask, order, target, donors))
    # These ranges were checked against every target and both orders above.
    for mask in ("0123", "0246"):
        totals[f"zsync_4k_{mask}_bytes"] = sum(b - a for a, b in _ranges(mask, PAGE))
    return dict(totals, targets=len(targets), masks=len(MASKS))
