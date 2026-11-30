"""Package public Arduino builds for the browser installer."""
import argparse
import hashlib
import json
from pathlib import Path


def package(build_root, output):
    output.mkdir(parents=True, exist_ok=True)
    manifest = {}
    for mode, sketch in (("matter", "CeilingSense"), ("bluetooth", "Beacon")):
        base = build_root / ("ceilingsense-build-" + sketch)
        image = bytearray((base / (sketch + ".ino.merged.bin")).read_bytes())
        if len(image) != 0x400000 or image[0x3ff000:] != b"\xff" * 4096:
            raise ValueError("Unexpected factory image layout")
        if mode == "matter":
            recovery = (build_root / "ceilingsense-build-Recovery/Recovery.ino.bin").read_bytes()
            app = (base / "CeilingSense.ino.bin").read_bytes()
            if not 0 < len(recovery) <= 0x120000 or not 0 < len(app) <= 0x2c0000:
                raise ValueError("Application exceeds partition")
            if image[0x2d0000:0x3f0000] != b"\xff" * 0x120000 or image[0x10000:0x10000 + len(app)] != app:
                raise ValueError("Application layout mismatch")
            image[0x2d0000:0x2d0000 + len(recovery)] = recovery
            (output / "ceilingsense-thread-update.bin").write_bytes(app)
        name = f"ceilingsense-{mode}.bin"
        (output / name).write_bytes(image)
        manifest[mode] = {"path": name, "sha256": hashlib.sha256(image).hexdigest()}
    (output / "firmware.json").write_text(json.dumps(manifest, indent=2) + "\n")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("build_root", type=Path)
    parser.add_argument("output", type=Path)
    args = parser.parse_args()
    package(args.build_root, args.output)
