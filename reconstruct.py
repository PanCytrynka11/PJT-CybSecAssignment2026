#!/usr/bin/env python3
import hashlib
from pathlib import Path

root = Path(__file__).resolve().parent
parts = sorted((root / "exchange_parts").glob("part-*"))
expected = [700000,700000,700000,700000,700000,700000,700000,700000,700000,3499995,3499995,3499995,3499995,3499995,3499995,3499995,3499995,3499995,11848]
if len(parts) != len(expected) or [p.stat().st_size for p in parts] != expected:
    raise SystemExit("Missing or incorrectly sized part")
target = root / "COMP4441_Partner_Exchange.zip"
temp = target.with_suffix(".zip.tmp")
digest = hashlib.sha256()
with temp.open("wb") as output:
    for p in parts:
        with p.open("rb") as stream:
            for chunk in iter(lambda: stream.read(1048576), b""):
                digest.update(chunk)
                output.write(chunk)
if digest.hexdigest() != "62a530eba3dc73367911c78e4d84751e5b886ee6a7c055aa34ae5d11be6bd1cd":
    temp.unlink()
    raise SystemExit("SHA-256 mismatch")
temp.replace(target)
print(f"Verified: {target.name} ({target.stat().st_size} bytes) SHA-256 {digest.hexdigest()}")
