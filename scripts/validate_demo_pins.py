"""Read-only preflight for the byte-exact demo publishing contract."""
from pathlib import Path
import hashlib
import json
import re

ROOT = Path(__file__).resolve().parents[1]
DEMO = ROOT / "schema-peek-space"
WORKFLOW = ROOT / ".github/workflows/publish-schema-peek.yml"
EXPECTED = {"core.js", "validate.js", "vocabulary.js", "SCHEMA-ATTRIBUTION.txt"}


def main():
    workflow = WORKFLOW.read_text(encoding="utf-8")
    pins = re.findall(r'git hash-object extension/([\w.-]+)\)" = ([0-9a-f]{40})', workflow)
    if len(pins) != len(EXPECTED) or {name for name, _ in pins} != EXPECTED:
        raise ValueError("Exact engine hash contract missing, incomplete or duplicated")
    for name, expected in pins:
        data = (DEMO / "extension" / name).read_bytes()
        digest = hashlib.sha1(b"blob " + str(len(data)).encode() + b"\0" + data).hexdigest()
        if digest != expected:
            raise ValueError(f"Engine byte mismatch: {name}")
    version = json.loads((DEMO / "package.json").read_text(encoding="utf-8"))["version"]
    if version not in (DEMO / "README.md").read_text(encoding="utf-8"):
        raise ValueError("Demo README must identify its version")
    if version not in (DEMO / "index.html").read_text(encoding="utf-8"):
        raise ValueError("Demo UI must identify its version")
    print(f"Verified {len(pins)} engine blob hashes and demo version {version}")


if __name__ == "__main__":
    main()
