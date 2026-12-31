"""Download one reviewed gallery URL per line, preserving order and file bytes."""
import argparse
import hashlib
import re
import shutil
import subprocess
import tempfile
from pathlib import Path
from urllib.parse import urlsplit


def inspect(path):
    if shutil.which("sips"):
        output = subprocess.check_output(
            ["sips", "-g", "format", "-g", "pixelWidth", "-g", "pixelHeight", path], text=True)
        fields = dict(re.findall(r"(format|pixelWidth|pixelHeight): (\w+)", output))
        return fields["format"], int(fields["pixelWidth"]), int(fields["pixelHeight"])
    from PIL import Image
    with Image.open(path) as image:
        image.load()
        return image.format.lower(), image.width, image.height


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("urls", type=Path)
    parser.add_argument("folder", type=Path)
    parser.add_argument("name")
    args = parser.parse_args()
    if not args.name.strip() or "/" in args.name or "\\" in args.name:
        parser.error("Use a plain file prefix")
    urls = [line.strip() for line in args.urls.read_text().splitlines() if line.strip()]
    if not urls or any(urlsplit(u).scheme not in ("http", "https") for u in urls):
        parser.error("Expected one HTTP(S) image URL per line")
    args.folder.mkdir(parents=True, exist_ok=True)
    seen = {}
    failed = []
    with tempfile.TemporaryDirectory(dir=args.folder) as temp:
        for i, url in enumerate(urls, 1):
            path = Path(temp) / str(i)
            try:
                subprocess.run(["curl", "-q", "-fsSL", "--globoff", "--proto", "=https,http",
                                "--max-time", "45", "--retry", "1", "-o", path, url], check=True)
                fmt, width, height = inspect(path)
                if fmt not in ("jpeg", "png", "webp", "avif", "heic", "gif") or min(width, height) < 1:
                    raise ValueError("Invalid image")
                digest = hashlib.sha256(path.read_bytes()).digest()
                if digest in seen:
                    print(i, "duplicate of", seen[digest])
                    continue
                ext = "jpg" if fmt == "jpeg" else fmt
                target = args.folder / f"{args.name} - {i:02}.{ext}"
                if target.is_file() and target.read_bytes() == path.read_bytes():
                    status = "verified"
                else:
                    target.hardlink_to(path)
                    status = "saved"
                seen[digest] = i
                print(i, status, f"{width}x{height}", target.name, flush=True)
            except (OSError, KeyError, ValueError, subprocess.CalledProcessError) as error:
                print(i, "failed", type(error).__name__)
                failed.append(i)
    print(len(seen), "unique images.", "Failed positions", failed)
    return bool(failed)


if __name__ == "__main__":
    raise SystemExit(main())
