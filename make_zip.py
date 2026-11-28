"""Zip the BananaBoiz folder into BananaBoiz.zip for download.

Entries always use "/" and are marked as Unix files with normal permissions,
so the zip unpacks correctly on Linux and macOS as well as Windows. (Zips made
by some Windows tools store "\\" in paths, which Linux treats as part of the
file name: you get a file called "BananaBoiz\\theme.ini" instead of a folder.)
"""

import zipfile
from pathlib import Path

HERE = Path(__file__).resolve().parent
SRC = HERE / "BananaBoiz"
OUT = HERE / "BananaBoiz.zip"
# Fixed timestamp so rebuilding unchanged files gives an identical zip.
STAMP = (2024, 1, 1, 0, 0, 0)


def entry(name: str, mode: int) -> zipfile.ZipInfo:
    info = zipfile.ZipInfo(name, date_time=STAMP)
    info.create_system = 3  # Unix
    info.external_attr = mode << 16
    info.compress_type = zipfile.ZIP_DEFLATED
    return info


def main() -> None:
    files = sorted(p for p in SRC.iterdir() if p.is_file())
    with zipfile.ZipFile(OUT, "w") as z:
        z.writestr(entry("BananaBoiz/", 0o40755), b"")
        for path in files:
            z.writestr(entry(f"BananaBoiz/{path.name}", 0o100644), path.read_bytes())
    print(f"Wrote {OUT.name} ({len(files)} files)")


if __name__ == "__main__":
    main()
