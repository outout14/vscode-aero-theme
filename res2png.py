#!/usr/bin/env python3
"""Extract icon groups from Win32 .res files to PNG (largest size per group).

usage: res2png.py OUT_DIR file.res [file.res ...]
"""
import io
import struct
import sys
from pathlib import Path

from PIL import Image

RT_ICON, RT_GROUP_ICON = 3, 14


def read_id(buf, off):
    if struct.unpack_from("<H", buf, off)[0] == 0xFFFF:
        return struct.unpack_from("<H", buf, off + 2)[0], off + 4
    end = off
    while struct.unpack_from("<H", buf, end)[0] != 0:
        end += 2
    return buf[off:end].decode("utf-16-le"), end + 2


def parse(buf):
    off = 0
    while off + 8 <= len(buf):
        data_size, header_size = struct.unpack_from("<II", buf, off)
        if header_size < 0x20:
            break
        typ, p = read_id(buf, off + 8)
        name, p = read_id(buf, p)
        data_off = off + header_size
        yield typ, name, buf[data_off:data_off + data_size]
        off = (data_off + data_size + 3) & ~3


def to_image(blob, w, h):
    if blob[:8] == b"\x89PNG\r\n\x1a\n":
        return Image.open(io.BytesIO(blob)).convert("RGBA")
    # Wrap a DIB in a 1-entry ICO so Pillow decodes masks/alpha
    hdr = struct.pack("<HHH", 0, 1, 1)
    ent = struct.pack("<BBBBHHII", w % 256, h % 256, 0, 0, 1, 32, len(blob), 22)
    im = Image.open(io.BytesIO(hdr + ent + blob))
    return im.convert("RGBA")


def main():
    out = Path(sys.argv[1])
    for path in map(Path, sys.argv[2:]):
        buf = path.read_bytes()
        icons, groups = {}, []
        for typ, name, data in parse(buf):
            if typ == RT_ICON:
                icons[name] = data
            elif typ == RT_GROUP_ICON:
                groups.append((name, data))
        dest = out / path.name.split(".")[0]
        dest.mkdir(parents=True, exist_ok=True)
        n = 0
        for name, data in groups:
            _, _, count = struct.unpack_from("<HHH", data, 0)
            cands = []
            for i in range(count):
                w, h, _, _, _, bpp, _, iid = struct.unpack_from("<BBBBHHIH", data, 6 + i * 14)
                w, h = w or 256, h or 256
                if iid in icons:
                    cands.append(((w, bpp), iid, w, h))
            im = None
            for _, iid, w, h in sorted(cands, reverse=True):
                try:
                    im = to_image(icons[iid], w, h)
                    break
                except Exception:  # noqa: BLE001
                    continue
            if im is None:
                print(f"skip {path.name}:{name}", file=sys.stderr)
                continue
            im.save(dest / f"{name}.png")
            # Native small variants (hand-tuned in Vista) for 16px rendering
            for want in (32, 16):
                for (w, bpp), iid, w2, h2 in sorted(cands, reverse=True):
                    if w == want:
                        try:
                            to_image(icons[iid], w2, h2).save(dest / f"{name}@{want}.png")
                            break
                        except Exception:  # noqa: BLE001
                            continue
            n += 1
        print(f"{path.name}: {n} icons")


if __name__ == "__main__":
    main()
