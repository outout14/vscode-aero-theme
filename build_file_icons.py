#!/usr/bin/env python3
"""Generate the "Aero Vista" file icon theme.

Uses Vista's hand-drawn 32px icons from icons/vista/files/ (see extract_icons.py)
and makes labelled Vista documents for source files Vista never had icons for.
Requires Pillow. Run `python3 build_file_icons.py`.
"""
import json
import shutil
from pathlib import Path

from PIL import Image, ImageDraw, ImageFilter, ImageFont

ROOT = Path(__file__).parent
SRC = ROOT / "icons/vista/files"
OUT = ROOT / "fileicons"
SIZE = 64
FONT = str(ROOT / "fonts/SegoeUI-Bold.ttf")

# Vista icon -> file extensions
EXTS = {
    "text": ["txt", "text", "log", "out", "nfo"],
    "richtext": ["md", "markdown", "mdx", "rst", "rtf", "doc", "docx", "odt", "pages"],
    "html": ["html", "htm", "xhtml", "url", "webloc", "mht"],
    "image": ["png", "jpg", "jpeg", "gif", "bmp", "ico", "icns", "tif", "tiff", "webp", "avif", "psd", "raw", "heic"],
    "video": ["mp4", "m4v", "mov", "avi", "mpg", "mpeg", "wmv", "mkv", "webm", "flv"],
    "audio": ["mp3", "wav", "wma", "aif", "aiff", "m4a", "aac", "flac", "ogg", "mid", "midi"],
    "config": ["json", "jsonc", "json5", "yaml", "yml", "toml", "ini", "cfg", "conf", "env",
               "properties", "plist", "editorconfig", "prettierrc", "eslintrc", "reg", "inf"],
    "library": ["dll", "so", "dylib", "a", "lib", "o", "pyc", "beam", "class", "sys"],
    "app": ["exe", "app", "msi", "appimage", "com"],
    "zip": ["zip", "tar", "gz", "tgz", "bz2", "xz", "7z", "rar", "cab", "jar", "whl", "deb", "rpm", "pkg", "dmg"],
    "cmd": ["sh", "bash", "zsh", "fish", "ksh", "bat", "cmd", "command"],
    "powershell": ["ps1", "psm1", "psd1"],
    "lock": ["lock"],
    "key": ["pem", "key", "pub", "gpg", "asc", "p12", "pfx", "kdbx"],
    "certificate": ["crt", "cer", "der", "csr"],
    "font-tt": ["ttf", "ttc"],
    "font-o": ["otf"],
    "font": ["woff", "woff2", "fon", "eot"],
    "disc": ["iso", "img", "vhd", "vmdk"],
    "mail": ["eml", "msg", "mbox"],
    "calendar": ["ics", "vcs"],
}

# Labelled Vista documents: extension -> (label, colour)
LABELS = {
    "py": ("PY", "#2F6DB5"), "pyi": ("PYI", "#2F6DB5"), "ipynb": ("IPYNB", "#E46E15"),
    "js": ("JS", "#B39B00"), "mjs": ("MJS", "#B39B00"), "cjs": ("CJS", "#B39B00"),
    "jsx": ("JSX", "#1E9BC4"), "ts": ("TS", "#2F6DC6"), "tsx": ("TSX", "#1E9BC4"),
    "mts": ("MTS", "#2F6DC6"), "cts": ("CTS", "#2F6DC6"),
    "go": ("GO", "#0094BC"), "mod": ("MOD", "#0094BC"), "sum": ("SUM", "#0094BC"),
    "rs": ("RUST", "#B7410E"), "java": ("JAVA", "#B07219"), "kt": ("KT", "#8B5CF6"),
    "c": ("C", "#555555"), "h": ("H", "#777777"), "cpp": ("C++", "#D6336C"),
    "cc": ("C++", "#D6336C"), "hpp": ("HPP", "#D6336C"), "cs": ("C#", "#178600"),
    "vb": ("VB", "#945DB7"), "fs": ("F#", "#378BBA"), "sln": ("SLN", "#68217A"),
    "csproj": ("PROJ", "#68217A"),
    "m": ("OBJC", "#3A6EA5"), "swift": ("SWIFT", "#F05138"), "rb": ("RUBY", "#CC342D"),
    "php": ("PHP", "#4F5D95"), "lua": ("LUA", "#000080"), "r": ("R", "#198CE7"),
    "dart": ("DART", "#00A4E4"), "scala": ("SCALA", "#C22D40"),
    "ex": ("EX", "#6E4A7E"), "exs": ("EXS", "#6E4A7E"), "heex": ("HEEX", "#6E4A7E"),
    "erl": ("ERL", "#A90533"), "hs": ("HS", "#5E5086"), "pl": ("PERL", "#39457E"),
    "groovy": ("GRVY", "#4298B8"), "gradle": ("GRDL", "#02303A"), "zig": ("ZIG", "#EC915C"),
    "css": ("CSS", "#563D7C"), "scss": ("SCSS", "#C6538C"), "sass": ("SASS", "#C6538C"),
    "less": ("LESS", "#1D365D"), "vue": ("VUE", "#3FA877"), "svelte": ("SVLT", "#FF3E00"),
    "astro": ("ASTRO", "#FF5A03"),
    "sql": ("SQL", "#D17A00"), "db": ("DB", "#D17A00"), "sqlite": ("SQLT", "#D17A00"),
    "sqlite3": ("SQLT", "#D17A00"), "prisma": ("PRSM", "#2D3748"),
    "graphql": ("GQL", "#E10098"), "gql": ("GQL", "#E10098"), "proto": ("PROTO", "#4A8F3C"),
    "xml": ("XML", "#E37933"), "xsd": ("XSD", "#E37933"), "xaml": ("XAML", "#0C54C2"),
    "svg": ("SVG", "#E6A100"),
    "pdf": ("PDF", "#C00000"),
    "csv": ("CSV", "#1D7044"), "tsv": ("TSV", "#1D7044"), "xls": ("XLS", "#1D7044"),
    "xlsx": ("XLSX", "#1D7044"), "ppt": ("PPT", "#C43E1C"), "pptx": ("PPTX", "#C43E1C"),
    "tf": ("TF", "#7B42BC"), "tfvars": ("TFVAR", "#7B42BC"), "hcl": ("HCL", "#7B42BC"),
    "tfstate": ("STATE", "#7B42BC"),
    "diff": ("DIFF", "#2E8B57"), "patch": ("PATCH", "#2E8B57"),
    "tex": ("TEX", "#3D6117"), "wasm": ("WASM", "#654FF0"),
}
EXTRA_LABELS = {"git": ("GIT", "#F05033")}

FILENAMES = {
    "Dockerfile": "toolbox", "dockerfile": "toolbox", ".dockerignore": "toolbox",
    "docker-compose.yml": "toolbox", "docker-compose.yaml": "toolbox",
    "compose.yml": "toolbox", "compose.yaml": "toolbox",
    "Makefile": "gears", "makefile": "gears", "Justfile": "gears", "Rakefile": "gears",
    "LICENSE": "certificate", "LICENSE.md": "certificate", "LICENSE.txt": "certificate",
    "COPYING": "certificate",
    ".gitignore": "lbl_git", ".gitattributes": "lbl_git", ".gitmodules": "lbl_git",
    ".tool-versions": "config", ".env": "config", ".DS_Store": "config",
}

# Vista special folders -> folder names
FOLDERS = {
    "folder-pages": ["src", "source", "sources", "code", "cmd", "internal", "pkg"],
    "folder-list": ["scripts", "tools", "bin", "tasks"],
    "folder-stack": ["lib", "libs", "library", "vendor", "deps", "packages", "node_modules",
                     ".venv", "venv", "site-packages"],
    "folder-docs": ["docs", "doc", "documents", "documentation", "notes", "wiki"],
    "folder-pictures": ["assets", "images", "img", "pictures", "icons", "dessins", "screenshots", "media"],
    "folder-music": ["audio", "music", "sounds", "sfx"],
    "folder-videos": ["video", "videos", "movies"],
    "folder-downloads": ["downloads", "uploads", "upload", "incoming", "inbox", "import"],
    "folder-desktop": ["desktop", "ui", "frontend", "components", "views", "pages"],
    "folder-up": ["build", "_build", "dist", "out", "output", "target", "release", "artifacts",
                  "__pycache__", ".next", ".cache", "public_html"],
    "folder-history": [".git", ".github", ".gitlab", "migrations", "history", "backups"],
    "folder-check": ["test", "tests", "__tests__", "spec", "specs", "e2e", "fixtures"],
    "folder-control": ["config", "configs", ".config", "settings", "conf", "etc", ".vscode",
                       ".idea", ".devcontainer", ".elixir_ls", "infra", "deploy", "terraform", ".terraform"],
    "folder-user": ["users", "user", "accounts", "auth", "home", "private", "secrets", ".ssh"],
    "folder-network": ["api", "server", "network", "net", "remote", "services", "backend"],
    "folder-fonts": ["fonts", "font", "typography"],
    "folder-public": ["public", "shared", "common", "www", "static"],
    "folder-star": ["favorites", "featured", "examples", "samples", "templates"],
    "folder-zip": ["archive", "archives", "compressed"],
}


def labelled(label, color):
    """Vista document with an Aero glass pill label."""
    im = Image.open(ROOT / "icons/vista/doc-256.png").convert("RGBA").resize((128, 128), Image.LANCZOS)
    d = ImageDraw.Draw(im)
    size = 40 if len(label) <= 2 else 33 if len(label) <= 3 else 26 if len(label) <= 4 else 21
    font = ImageFont.truetype(FONT, size)
    w = d.textlength(label, font=font)
    x, y = (128 - w) / 2, 82 - size / 2
    box = (min(x - 6, 16), y - 3, max(x + w + 6, 112), y + size + 8)
    # soft shadow
    sh = Image.new("RGBA", im.size, (0, 0, 0, 0))
    ImageDraw.Draw(sh).rounded_rectangle((box[0] + 1, box[1] + 3, box[2] + 1, box[3] + 3), radius=7, fill=(0, 0, 0, 90))
    im.alpha_composite(sh.filter(ImageFilter.GaussianBlur(2)))
    d.rounded_rectangle(box, radius=7, fill=color, outline=(0, 0, 0, 110), width=2)
    # Aero gloss: bright upper half
    gl = Image.new("RGBA", im.size, (0, 0, 0, 0))
    mid = (box[1] + box[3]) / 2
    ImageDraw.Draw(gl).rounded_rectangle((box[0] + 2, box[1] + 2, box[2] - 2, mid), radius=6, fill=(255, 255, 255, 95))
    im.alpha_composite(gl)
    d.text((x, y + 1), label, font=font, fill=(0, 0, 0, 90))
    d.text((x, y), label, font=font, fill="white")
    return im.resize((SIZE, SIZE), Image.LANCZOS)


def main():
    if OUT.exists():
        shutil.rmtree(OUT)
    OUT.mkdir()
    defs, ext_map, folder_names = {}, {}, {}

    def vista(name):
        if name not in defs:
            shutil.copy(SRC / f"{name}.png", OUT / f"{name}.png")
            defs[name] = {"iconPath": f"./{name}.png"}
        return name

    for icon, exts in EXTS.items():
        vista(icon)
        for e in exts:
            ext_map[e] = icon
    for e, (label, color) in {**LABELS, **EXTRA_LABELS}.items():
        name = f"lbl_{e}"
        labelled(label, color).save(OUT / f"{name}.png", optimize=True)
        defs[name] = {"iconPath": f"./{name}.png"}
        if e in LABELS:
            ext_map[e] = name
    for target in FILENAMES.values():
        if not target.startswith("lbl_"):
            vista(target)
    for icon, names in FOLDERS.items():
        vista(icon)
        for n in names:
            folder_names[n] = icon
    for n in ("doc", "folder", "folder-open"):
        vista(n)

    theme = {
        "iconDefinitions": defs,
        "file": "doc",
        "folder": "folder",
        "folderExpanded": "folder-open",
        "rootFolder": "folder",
        "rootFolderExpanded": "folder-open",
        "folderNames": folder_names,
        "folderNamesExpanded": folder_names,
        "fileExtensions": ext_map,
        "fileNames": FILENAMES,
        "languageIds": {
            "dockerfile": "toolbox",
            "makefile": "gears",
            "shellscript": "cmd",
            "powershell": "powershell",
            "bat": "cmd",
            "ignore": "lbl_git",
            "python": "lbl_py",
            "go": "lbl_go",
        },
        "hidesExplorerArrows": False,
    }
    (OUT / "aero-vista-icon-theme.json").write_text(json.dumps(theme, indent=2) + "\n")
    print(f"built fileicons/: {len(defs)} icons, {len(ext_map)} extensions, {len(folder_names)} folder names")


if __name__ == "__main__":
    main()
