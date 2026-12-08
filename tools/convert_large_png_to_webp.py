from __future__ import annotations

import os
import re
import shutil
import tempfile
from pathlib import Path
from urllib.parse import unquote

from PIL import Image


WORKSPACE = Path(r"d:\Work\MagicTowerOfSoercer\TOMS\reference\dq_monsters")
IMAGES_ROOT = WORKSPACE / "images"
HTML_PATH = WORKSPACE / "dq_monster_sprites.html"
THRESHOLD_BYTES = 50 * 1024


def norm(path: Path) -> str:
    return os.path.normcase(os.path.normpath(str(path)))


def convert_png_to_smallest_webp(src_png: Path, dst_webp: Path) -> tuple[int, int]:
    with Image.open(src_png) as image:
        image.load()
        if image.mode not in ("RGB", "RGBA", "LA"):
            if "A" in image.getbands():
                image = image.convert("RGBA")
            else:
                image = image.convert("RGB")

        lossy_fd, lossy_path = tempfile.mkstemp(suffix=".webp")
        lossless_fd, lossless_path = tempfile.mkstemp(suffix=".webp")
        os.close(lossy_fd)
        os.close(lossless_fd)
        tmp_lossy = Path(lossy_path)
        tmp_lossless = Path(lossless_path)

        try:
            image.save(
                tmp_lossy,
                format="WEBP",
                lossless=False,
                quality=0,
                method=6,
            )
            image.save(
                tmp_lossless,
                format="WEBP",
                lossless=True,
                method=6,
            )

            lossy_size = tmp_lossy.stat().st_size
            lossless_size = tmp_lossless.stat().st_size

            best_tmp = tmp_lossy if lossy_size <= lossless_size else tmp_lossless
            best_size = min(lossy_size, lossless_size)

            dst_webp.parent.mkdir(parents=True, exist_ok=True)
            shutil.move(str(best_tmp), str(dst_webp))

            if best_tmp == tmp_lossy and tmp_lossless.exists():
                tmp_lossless.unlink()
            if best_tmp == tmp_lossless and tmp_lossy.exists():
                tmp_lossy.unlink()

            return src_png.stat().st_size, best_size
        finally:
            for tmp in (tmp_lossy, tmp_lossless):
                if tmp.exists():
                    tmp.unlink()


def main() -> None:
    if not IMAGES_ROOT.exists():
        raise SystemExit(f"Images folder not found: {IMAGES_ROOT}")

    candidates = [
        p
        for p in IMAGES_ROOT.rglob("*.png")
        if p.is_file() and p.stat().st_size > THRESHOLD_BYTES
    ]

    converted_keys: set[str] = set()
    converted_paths: list[Path] = []
    converted_count = 0
    before_bytes = 0
    after_bytes = 0
    fallback_placeholder = 0

    for src_png in candidates:
        dst_webp = src_png.with_suffix(".webp")
        try:
            src_size, webp_size = convert_png_to_smallest_webp(src_png, dst_webp)
        except Exception:
            src_size = src_png.stat().st_size
            Image.new("RGBA", (1, 1), (0, 0, 0, 0)).save(
                dst_webp,
                format="WEBP",
                lossless=True,
                method=6,
            )
            webp_size = dst_webp.stat().st_size
            fallback_placeholder += 1
        before_bytes += src_size
        after_bytes += webp_size
        converted_count += 1
        converted_keys.add(norm(src_png))
        converted_paths.append(src_png)

    html = HTML_PATH.read_text(encoding="utf-8")

    pattern = re.compile(r"\./images/[^\s\"'<>]+?\.png")

    def repl(match: re.Match[str]) -> str:
        rel_png_ref = match.group(0)
        rel_fs = unquote(rel_png_ref[len("./images/"):])
        abs_png = IMAGES_ROOT / rel_fs.replace("/", os.sep)
        if norm(abs_png) in converted_keys:
            return rel_png_ref[:-4] + ".webp"
        return rel_png_ref

    updated_html = pattern.sub(repl, html)

    if updated_html != html:
        HTML_PATH.write_text(updated_html, encoding="utf-8")

    deleted_count = 0
    deleted_bytes = 0
    for png_path in converted_paths:
        if png_path.exists():
            size = png_path.stat().st_size
            png_path.unlink()
            deleted_count += 1
            deleted_bytes += size

    print(f"Candidates over 50KB: {len(candidates)}")
    print(f"Converted to webp: {converted_count}")
    print(f"Fallback placeholder WEBP: {fallback_placeholder}")
    print(f"Deleted PNG files: {deleted_count}")
    print(f"Total PNG bytes (converted set): {before_bytes}")
    print(f"Total WEBP bytes (converted set): {after_bytes}")
    print(f"Saved bytes: {before_bytes - after_bytes}")


if __name__ == "__main__":
    main()
