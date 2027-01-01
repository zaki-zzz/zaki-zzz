"""Build the offline kit from this checkout and the three original demo pages."""
from hashlib import sha256
import json
from pathlib import Path
import sys
from zipfile import ZipFile, ZipInfo, ZIP_DEFLATED

ROOT = Path(__file__).resolve().parent
if __name__ == "__main__":
    sys.path.insert(0, str(ROOT))

import review


def build(root):
    if not (root / "demo").is_dir():
        raise FileNotFoundError("See REPLAY.md for the three required demo pages.")
    review.inputs(root)
    sources = json.loads((root / "sources.json").read_bytes())
    members = ["__main__.py", "review.py", "payload.py", "test_review.py",
               "test_spacing.py", "sources.json", "REPLAY.md", "NOTICE.md"]
    for name in sources:
        members.append(("demo/" if name.endswith(".html") else "data/") + name)
    out = root / "Three.zip"
    with ZipFile(out, "x") as archive:
        for name in sorted(members):
            info = ZipInfo(name, (2027, 1, 1, 0, 0, 0))
            info.create_system = 3
            info.external_attr = 0o100644 << 16
            archive.writestr(info, (root / name).read_bytes(), ZIP_DEFLATED, compresslevel=9)
    with ZipFile(out) as archive:
        review.replay(archive)
    return out


if __name__ == "__main__":
    path = build(ROOT)
    print(sha256(path.read_bytes()).hexdigest(), path.name)
