"""把每个插件目录打成 zip; plugin.py 必须在 zip 根目录或唯一的顶层文件夹内."""

from __future__ import annotations

import zipfile
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
PLUGINS = ROOT / "plugins"
DIST = ROOT / "dist"
SKIP = {"__pycache__", ".git"}


def main() -> None:
    DIST.mkdir(exist_ok=True)
    for plugin in sorted(p for p in PLUGINS.iterdir() if p.is_dir()):
        target = DIST / f"{plugin.name}.zip"
        with zipfile.ZipFile(target, "w", zipfile.ZIP_DEFLATED) as archive:
            for path in plugin.rglob("*"):
                if not path.is_file():
                    continue
                if any(part in SKIP for part in path.parts) or path.suffix == ".pyc":
                    continue
                archive.write(path, Path(plugin.name) / path.relative_to(plugin))
        print(f"{target.name}: {target.stat().st_size} 字节")


if __name__ == "__main__":
    main()
