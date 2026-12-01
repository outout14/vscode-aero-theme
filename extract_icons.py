#!/usr/bin/env python3
"""Pull the Vista icons this theme uses out of a 7tsp Vista pack (.res files).

usage: python3 extract_icons.py ~/Downloads/7tsp_VistaIcons_1903+_Ver5/Resources

Writes icons/vista/bar/<name>.png   (64px, from the 256px artwork) for the activity bar
       icons/vista/files/<name>.png (Vista's hand-drawn 32px variant) for the file tree
"""
import sys
from pathlib import Path

from PIL import Image

from res2png import RT_GROUP_ICON, RT_ICON, parse, to_image
import struct

ROOT = Path(__file__).parent

# Activity bar / view container icons: name -> (res file, icon group)
BAR = {
    "explorer": ("imageres", 3),
    "search": ("imageres", 8),
    "scm": ("SyncCenter", 1000),
    "run": ("shell32", 246),
    "extensions": ("appwiz", 1500),
    "test": ("imageres", 106),
    "remote": ("imageres", 25),
    "accounts": ("imageres", 1029),
    "settings": ("imageres", 27),
    "claude": ("shell32", 1001),
    "containers": ("devmgr", 201),
    "databases": ("networkexplorer", 102),
    "sqlhistory": ("FileHistory", 102),
    "redis": ("dmdskres", 420),
    "postgres": ("DDORes", 2076),
    "python": ("imageres", 5372),
    "terraform": ("imageres", 114),
    "hcp": ("imageres", 1043),
    "gitlens": ("imageres", 5353),
    "gitlens-inspect": ("shell32", 23),
    "gitlens-patch": ("imageres", 5307),
}

# File tree icons: name -> (res file, icon group)
FILES = {
    "doc": ("imageres", 2),
    "text": ("imageres", 19),
    "richtext": ("imageres", 90),
    "image": ("imageres", 132),
    "video": ("imageres", 133),
    "audio": ("imageres", 131),
    "config": ("imageres", 69),
    "library": ("imageres", 67),
    "app": ("imageres", 15),
    "zip": ("imageres", 174),
    "cmd": ("imageres", 5323),
    "powershell": ("imageres", 5372),
    "lock": ("imageres", 59),
    "key": ("imageres", 82),
    "font-tt": ("imageres", 125),
    "font-o": ("imageres", 160),
    "font": ("imageres", 124),
    "disc": ("imageres", 56),
    "mail": ("imageres", 20),
    "calendar": ("imageres", 5333),
    "html": ("shell32", 512),
    "certificate": ("devmgr", 40),
    "toolbox": ("devmgr", 201),
    "gears": ("imageres", 114),
    # folders
    "folder": ("imageres", 3),
    "folder-open": ("imageres", 4),
    "folder-docs": ("imageres", 112),
    "folder-pictures": ("imageres", 113),
    "folder-music": ("imageres", 108),
    "folder-videos": ("imageres", 189),
    "folder-downloads": ("imageres", 184),
    "folder-desktop": ("imageres", 183),
    "folder-stack": ("imageres", 162),
    "folder-history": ("imageres", 5353),
    "folder-check": ("imageres", 5355),
    "folder-list": ("imageres", 166),
    "folder-user": ("imageres", 1023),
    "folder-network": ("imageres", 73),
    "folder-fonts": ("imageres", 77),
    "folder-up": ("imageres", 5339),
    "folder-pages": ("imageres", 5304),
    "folder-public": ("imageres", 178),
    "folder-star": ("imageres", 115),
    "folder-control": ("shell32", 37),
    "folder-zip": ("imageres", 174),
}


def load(res_dir, cache={}):
    def get(stem):
        if stem not in cache:
            # e.g. shell32.dll.mun.res + shell32.dll.mui.res: keep the one with icons
            best = ({}, {})
            for path in res_dir.glob(f"{stem}.*res"):
                icons, groups = {}, {}
                for typ, name, data in parse(path.read_bytes()):
                    if typ == RT_ICON:
                        icons[name] = data
                    elif typ == RT_GROUP_ICON:
                        groups[name] = data
                if len(groups) > len(best[1]):
                    best = (icons, groups)
            cache[stem] = best
        return cache[stem]
    return get


def variants(icons, group):
    _, _, count = struct.unpack_from("<HHH", group, 0)
    out = []
    for i in range(count):
        w, h, _, _, _, bpp, _, iid = struct.unpack_from("<BBBBHHIH", group, 6 + i * 14)
        if iid in icons:
            out.append(((w or 256), bpp, iid, (h or 256)))
    return sorted(out, reverse=True)


def pick(icons, group, want=None):
    for w, bpp, iid, h in variants(icons, group):
        if want and w != want:
            continue
        try:
            return to_image(icons[iid], w, h)
        except Exception:  # noqa: BLE001
            continue
    return None


def main():
    get = load(Path(sys.argv[1]).expanduser())
    bar, files = ROOT / "icons/vista/bar", ROOT / "icons/vista/files"
    bar.mkdir(parents=True, exist_ok=True)
    files.mkdir(parents=True, exist_ok=True)
    for name, (stem, gid) in BAR.items():
        icons, groups = get(stem)
        pick(icons, groups[gid]).resize((64, 64), Image.LANCZOS).save(bar / f"{name}.png")
    for name, (stem, gid) in FILES.items():
        icons, groups = get(stem)
        im = pick(icons, groups[gid], 32) or pick(icons, groups[gid]).resize((32, 32), Image.LANCZOS)
        im.save(files / f"{name}.png")
    # Big blank page: base for generated labelled source-file icons
    icons, groups = get("imageres")
    pick(icons, groups[2]).save(ROOT / "icons/vista/doc-256.png")
    print(f"extracted {len(BAR)} bar icons, {len(FILES)} file icons")


if __name__ == "__main__":
    main()
