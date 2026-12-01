#!/usr/bin/env python3
"""Generate the Aero color theme and aero-icons.css. Run `python3 build.py`."""
import base64
import json
from pathlib import Path

ROOT = Path(__file__).parent

# Windows Vista palette
HILITE = "#3399FF"        # system highlight
SEL_BORDER = "#7DA2CE"    # Explorer selection border
SEL_FILL = "#CCE4FC"      # Explorer selection fill (flattened)
HOVER_FILL = "#E5F3FB"
FOCUS = "#3D7BAD"         # textbox focus border
TEXT = "#000000"
DIM = "#6D6D6D"
FRAME = "#BAC9DB"         # light glass edge
BORDER = "#A0A0A0"


def colors():
    return {
        "foreground": TEXT,
        "descriptionForeground": DIM,
        "focusBorder": FOCUS + "99",
        "selection.background": "#B3D7FF",
        "widget.shadow": "#00000045",
        "icon.foreground": "#1E395B",
        "textLink.foreground": "#0066CC",
        "textLink.activeForeground": "#3399FF",

        # Glass frame
        "titleBar.activeBackground": "#5C8DBF",
        "titleBar.activeForeground": "#000000",
        "titleBar.inactiveBackground": "#A9C2DC",
        "titleBar.inactiveForeground": "#3A4A5C",
        "titleBar.border": "#2E4F73",
        "activityBar.background": "#4F7FB0",
        "activityBar.foreground": "#FFFFFF",
        "activityBar.inactiveForeground": "#DDE8F4",
        "activityBar.border": "#2E4F73",
        "activityBar.activeBorder": "#FFFFFF",
        "activityBarBadge.background": "#E81123",
        "activityBarBadge.foreground": "#FFFFFF",

        # Explorer navigation pane
        "sideBar.background": "#F1F5FB",
        "sideBar.foreground": TEXT,
        "sideBar.border": FRAME,
        "sideBarTitle.foreground": "#1E395B",
        "sideBarSectionHeader.background": "#E3ECF7",
        "sideBarSectionHeader.foreground": "#1E395B",
        "sideBarSectionHeader.border": "#C5D5E9",

        "list.activeSelectionBackground": SEL_FILL,
        "list.activeSelectionForeground": TEXT,
        "list.activeSelectionIconForeground": TEXT,
        "list.inactiveSelectionBackground": "#D9D9D9",
        "list.inactiveSelectionForeground": TEXT,
        "list.hoverBackground": HOVER_FILL,
        "list.hoverForeground": TEXT,
        "list.focusOutline": SEL_BORDER,
        "list.highlightForeground": "#0066CC",
        "list.focusHighlightForeground": "#0066CC",
        "tree.indentGuidesStroke": "#C5D5E9",

        # Editor tabs (IE7 style on glass)
        "editorGroupHeader.tabsBackground": "#C7D9EE",
        "editorGroupHeader.tabsBorder": "#8DA6C4",
        "editorGroup.border": "#8DA6C4",
        "tab.activeBackground": "#FFFFFF",
        "tab.activeForeground": TEXT,
        "tab.inactiveBackground": "#DCE7F4",
        "tab.inactiveForeground": "#333333",
        "tab.border": "#8DA6C4",
        "tab.hoverBackground": "#EAF2FB",
        "tab.activeBorderTop": "#00000000",
        "breadcrumb.background": "#FFFFFF",
        "breadcrumb.foreground": "#1E395B",
        "breadcrumb.focusForeground": TEXT,

        # Editor: Visual Studio 2008
        "editor.background": "#FFFFFF",
        "editor.foreground": "#000000",
        "editorLineNumber.foreground": "#2B91AF",
        "editorLineNumber.activeForeground": "#0000FF",
        "editorGutter.background": "#FFFFFF",
        "editorCursor.foreground": "#000000",
        "editor.lineHighlightBackground": "#F2F7FD",
        "editor.lineHighlightBorder": "#00000000",
        "editorStickyScroll.background": "#FFFFFF",
        "editorStickyScroll.shadow": "#7DA2CE40",
        "editorStickyScrollHover.background": "#E5F3FB",
        "scrollbar.shadow": "#7DA2CE30",
        "editor.selectionBackground": "#ADD6FF",
        "editor.inactiveSelectionBackground": "#E5EBF1",
        "editor.selectionHighlightBackground": "#ADD6FF80",
        "editor.wordHighlightBackground": "#DBE6F380",
        "editor.findMatchBackground": "#F6B94D",
        "editor.findMatchHighlightBackground": "#FFE7A3",
        "editorBracketMatch.background": "#DBE0E4",
        "editorBracketMatch.border": "#B9B9B9",
        "editorIndentGuide.background1": "#E8E8E8",
        "editorIndentGuide.activeBackground1": "#C0C0C0",
        "editorWhitespace.foreground": "#2B91AF66",
        "editorWidget.background": "#F0F0F0",
        "editorWidget.border": "#767676",
        "editorSuggestWidget.background": "#FFFFFF",
        "editorSuggestWidget.border": "#767676",
        "editorSuggestWidget.selectedBackground": SEL_FILL,
        "editorSuggestWidget.selectedForeground": TEXT,
        "editorSuggestWidget.highlightForeground": "#0066CC",
        "editorHoverWidget.background": "#F5F6FA",   # Vista tooltip
        "editorHoverWidget.border": "#767676",
        "editorError.foreground": "#FF0000",
        "editorWarning.foreground": "#E0A100",
        "editorInfo.foreground": HILITE,
        "minimap.background": "#FFFFFF",
        "minimapSlider.background": "#3399FF18",
        "minimapSlider.hoverBackground": "#3399FF28",
        "minimapSlider.activeBackground": "#3399FF38",
        "scrollbarSlider.background": "#9AB3CF99",
        "scrollbarSlider.hoverBackground": "#7DA2CEBB",
        "scrollbarSlider.activeBackground": "#5F8BC0DD",
        "sash.hoverBorder": "#7DA2CE",

        # Panel = Explorer command bar; terminal = console window
        "panel.background": "#FFFFFF",
        "panel.border": "#8DA6C4",
        "panelTitle.activeForeground": "#FFFFFF",
        "panelTitle.activeBorder": "#00000000",
        "panelTitle.inactiveForeground": "#D8E6F3",
        "terminal.background": "#000000",
        "terminal.foreground": "#C0C0C0",
        "terminalCursor.foreground": "#C0C0C0",
        "terminal.selectionBackground": "#FFFFFF55",
        "terminal.ansiBlack": "#000000",
        "terminal.ansiRed": "#800000",
        "terminal.ansiGreen": "#008000",
        "terminal.ansiYellow": "#808000",
        "terminal.ansiBlue": "#000080",
        "terminal.ansiMagenta": "#800080",
        "terminal.ansiCyan": "#008080",
        "terminal.ansiWhite": "#C0C0C0",
        "terminal.ansiBrightBlack": "#808080",
        "terminal.ansiBrightRed": "#FF0000",
        "terminal.ansiBrightGreen": "#00FF00",
        "terminal.ansiBrightYellow": "#FFFF00",
        "terminal.ansiBrightBlue": "#5C5CFF",
        "terminal.ansiBrightMagenta": "#FF00FF",
        "terminal.ansiBrightCyan": "#00FFFF",
        "terminal.ansiBrightWhite": "#FFFFFF",

        # Status bar = black glass taskbar
        "statusBar.background": "#1B1B1B",
        "statusBar.foreground": "#FFFFFF",
        "statusBar.border": "#000000",
        "statusBar.noFolderBackground": "#1B1B1B",
        "statusBar.debuggingBackground": "#C75B00",
        "statusBar.debuggingForeground": "#FFFFFF",
        "statusBarItem.hoverBackground": "#FFFFFF22",
        "statusBarItem.remoteBackground": "#2D7A1F",
        "statusBarItem.warningBackground": "#D9822B",   # Vista taskbar flash
        "statusBarItem.warningForeground": "#FFFFFF",
        "statusBarItem.errorBackground": "#C42B1C",
        "statusBarItem.errorForeground": "#FFFFFF",
        "statusBarItem.prominentBackground": "#FFFFFF26",
        "statusBarItem.remoteForeground": "#FFFFFF",

        # Controls
        "button.background": "#E9E9E9",
        "button.foreground": "#000000",
        "button.hoverBackground": "#D5EDF9",
        "button.border": "#707070",
        "button.secondaryBackground": "#E9E9E9",
        "button.secondaryForeground": "#000000",
        "button.secondaryHoverBackground": "#D5EDF9",
        "input.background": "#FFFFFF",
        "input.border": "#ABADB3",
        "input.foreground": TEXT,
        "input.placeholderForeground": "#6D6D6D",
        "inputOption.activeBorder": SEL_BORDER,
        "inputOption.activeBackground": SEL_FILL,
        "dropdown.background": "#FFFFFF",
        "dropdown.border": "#707070",
        "checkbox.background": "#FFFFFF",
        "checkbox.border": "#8E8F8F",
        "badge.background": "#3399FF",
        "badge.foreground": "#FFFFFF",
        "progressBar.background": "#06B025",   # Vista green progress

        "quickInput.background": "#FFFFFF",
        "quickInputList.focusBackground": SEL_FILL,
        "quickInputList.focusForeground": TEXT,
        "menu.background": "#F0F0F0",
        "menu.foreground": TEXT,
        "menu.selectionBackground": "#D5E6F8",
        "menu.selectionForeground": TEXT,
        "menu.selectionBorder": "#A8D8EB",
        "menu.separatorBackground": "#D7D7D7",
        "menu.border": "#979797",
        "notifications.background": "#FFFFFF",
        "notifications.border": "#767676",
        "peekView.border": HILITE,
        "peekViewTitle.background": "#E3ECF7",
        "peekViewEditor.background": "#FFFFFF",
        "peekViewResult.background": "#F1F5FB",

        # VS Code "modern UI" overrides
        "modernTab.activeForeground": "#FFFFFF",
        "modernTab.activeBackground": "#FFFFFF33",
        "modernTab.hoverForeground": "#FFFFFF",
        "modernTab.hoverBackground": "#FFFFFF22",
        "modernEditorTab.activeForeground": "#000000",
        "modernEditorTab.activeBackground": "#FFFFFF",
        "modernEditorTab.hoverForeground": "#000000",
        "modernEditorTab.hoverBackground": "#EAF2FB",
        "modernEditorTab.inactiveBackground": "#00000000",
        "agentStatusIndicator.background": "#FFFFFF",
        "commandCenter.background": "#FFFFFF",
        "commandCenter.border": "#3C5A7A",
        "commandCenter.foreground": "#1E395B",
        "commandCenter.activeBackground": "#FFFFFF",
        "commandCenter.inactiveBorder": "#7F98B3",

        "gitDecoration.modifiedResourceForeground": "#0050A0",
        "gitDecoration.untrackedResourceForeground": "#2D7A1F",
        "gitDecoration.deletedResourceForeground": "#C00000",
        "gitDecoration.ignoredResourceForeground": "#8C8C8C",
        "gitDecoration.conflictingResourceForeground": "#A0007A",
        "editorGutter.modifiedBackground": "#3399FF",
        "editorGutter.addedBackground": "#06B025",
        "editorGutter.deletedBackground": "#E81123",
        "diffEditor.insertedTextBackground": "#C7F0C780",
        "diffEditor.removedTextBackground": "#FFCCCC80",
    }


# Visual Studio 2008 default colors
TOKENS = [
    ("comment", "#008000", None),
    ("string, string.quoted, string.template", "#A31515", None),
    ("constant.character.escape, string.regexp", "#A31515", "bold"),
    ("constant.numeric", "#000000", None),
    ("constant.language, constant.language.boolean", "#0000FF", None),
    ("keyword, storage, storage.type, storage.modifier, keyword.control", "#0000FF", None),
    ("keyword.operator", "#000000", None),
    ("entity.name.type, entity.name.class, support.type, support.class, entity.other.inherited-class", "#2B91AF", None),
    ("entity.name.function, support.function", "#000000", None),
    ("variable.language", "#0000FF", None),
    ("meta.preprocessor, keyword.control.directive, entity.name.function.preprocessor", "#808080", None),
    ("entity.name.tag", "#A31515", None),
    ("entity.other.attribute-name", "#FF0000", None),
    ("punctuation.definition.tag", "#0000FF", None),
    ("markup.heading", "#0000FF", "bold"),
    ("markup.bold", None, "bold"),
    ("markup.italic", None, "italic"),
    ("markup.inline.raw", "#A31515", None),
    ("markup.underline.link", "#0000FF", "underline"),
    ("comment.block.documentation, comment.line.documentation", "#808080", None),
    ("invalid", "#FF0000", "underline"),
]


def token_colors():
    out = []
    for scope, fg, style in TOKENS:
        s = {}
        if fg:
            s["foreground"] = fg
        if style:
            s["fontStyle"] = style
        out.append({"scope": [x.strip() for x in scope.split(",")], "settings": s})
    return out


def _cod(*ids):
    return [f".codicon-{i}" for i in ids]


def _ext(*ids):
    return [f'[class*="activity-workbench-view-extension-{i}-"]' for i in ids]


# icons/vista/bar/<name>.png -> selectors it replaces
ICONS = {
    "explorer": _cod("explorer-view-icon"),
    "search": _cod("search-view-icon"),
    "scm": _cod("source-control-view-icon"),
    "run": _cod("run-view-icon"),
    "extensions": _cod("extensions-view-icon"),
    "test": _cod("test-view-icon"),
    "remote": _cod("remote-explorer-view-icon"),
    "accounts": _cod("accounts-view-bar-icon"),
    "settings": _cod("settings-view-bar-icon"),
    "claude": _ext("claude-sidebar", "claude-sessions-sidebar"),
    "containers": _ext("containersView"),
    "databases": _ext("github-cweijan-mysql"),
    "sqlhistory": _ext("github-dbclient-history"),
    "redis": _ext("github-cweijan-nosql"),
    "postgres": _ext("postgres-explorer"),
    "python": _ext("python", "package-explorer"),
    "terraform": [s + ':not([class*="terraform-cloud"])' for s in _ext("terraform")],
    "hcp": _ext("terraform-cloud"),
    "gitlens": _cod("gitlens-gitlens"),
    "gitlens-inspect": _cod("gitlens-gitlens-inspect"),
    "gitlens-patch": _cod("gitlens-cloud-patch"),
}


# Top ribbon (aero-ribbon.js): label, icon class (matches ICONS selectors), command.
# Each button fires ctrl+shift+alt+cmd+<letter>, bound to its command in keybindings.json.
RIBBON = [  # (tooltip, tab text, command)
    ("Explorer", "Explorer", "workbench.view.explorer"),
    ("Search", "Search", "workbench.view.search"),
    ("Source Control", "Git", "workbench.view.scm"),
    ("Run and Debug", "Debug", "workbench.view.debug"),
    ("Extensions", "Extensions", "workbench.view.extensions"),
    ("Remote Explorer", "Remote", "workbench.view.remote"),
    ("Claude Code", "Claude", "workbench.view.extension.claude-sidebar"),
    ("Containers", "Containers", "workbench.view.extension.containersView"),
    ("Database", "Database", "workbench.view.extension.github-cweijan-mysql"),
    ("PostgreSQL", "Postgres", "workbench.view.extension.postgres-explorer"),
    ("Python", "Python", "workbench.view.extension.python"),
    ("Terraform", "Terraform", "workbench.view.extension.terraform"),
    ("HCP Terraform", "HCP", "workbench.view.extension.terraform-cloud"),
]
RIBBON_TAIL = [  # right end of the tab row
]
ORB = ("Command Palette", "workbench.action.showCommands")  # Office orb
TOGGLE_SIDEBAR = "workbench.action.toggleSidebarVisibility"


def ribbon_chords():
    # Function keys: their code is the same on every keyboard layout (letters
    # are not — on AZERTY "KeyA" is the key labelled Q, so letter chords miss).
    for mods in (("ctrl", "shift", "alt", "cmd"), ("ctrl", "alt", "cmd")):
        for n in range(1, 20):
            yield {
                "binding": "+".join(mods) + f"+f{n}",
                "code": f"F{n}",
                "keyCode": 111 + n,
                "mods": list(mods),
            }


def build_ribbon():
    chords = ribbon_chords()
    items, keybindings = [], []

    def bind(command):
        chord = next(chords)
        keybindings.append({"key": chord.pop("binding"), "command": command})
        return chord

    for tail, entries in ((False, RIBBON), (True, RIBBON_TAIL)):
        for label, text, command in entries:
            view = command if command.startswith("workbench.view.") else None
            items.append({"label": label, "text": text, "key": bind(command), "view": view, "tail": tail})
    orb = {"label": ORB[0], "key": bind(ORB[1])}
    toggle = bind(TOGGLE_SIDEBAR)
    js = (ROOT / "aero-ribbon.template.js").read_text()
    js = (js.replace("/*ITEMS*/[]", json.dumps(items))
            .replace("/*ORB*/null", json.dumps(orb))
            .replace("/*TOGGLE*/''", json.dumps(toggle)))
    (ROOT / "aero-ribbon.js").write_text(js)
    (ROOT / "keybindings.aero.json").write_text(json.dumps(keybindings, indent=2) + "\n")


def build_theme():
    theme = {
        "$schema": "vscode://schemas/color-theme",
        "name": "Aero",
        "type": "light",
        "colors": colors(),
        "tokenColors": token_colors(),
        "semanticHighlighting": True,
    }
    (ROOT / "themes").mkdir(exist_ok=True)
    (ROOT / "themes/aero-color-theme.json").write_text(json.dumps(theme, indent=2) + "\n")


# fonts/<file>.woff2 -> (weight, style) for the embedded Segoe UI
FONTS = {
    "SegoeUI-Light": (300, "normal"),
    "SegoeUI": (400, "normal"),
    "SegoeUI-Italic": (400, "italic"),
    "SegoeUI-SemiBold": (600, "normal"),
    "SegoeUI-Bold": (700, "normal"),
    "SegoeUI-BoldItalic": (700, "italic"),
}


def font_faces():
    # Inlined: the CSS loader copies this file into VS Code, so relative URLs won't resolve
    out = []
    for name, (weight, style) in FONTS.items():
        path = ROOT / "fonts" / f"{name}.woff2"
        if not path.exists():
            continue
        b64 = base64.b64encode(path.read_bytes()).decode()
        out.append(
            "@font-face {\n"
            '  font-family: "Aero Segoe UI";\n'
            f'  src: url("data:font/woff2;base64,{b64}") format("woff2");\n'
            f"  font-weight: {weight};\n"
            f"  font-style: {style};\n"
            "}"
        )
    return out


def build_icons_css():
    rules = ["/* Generated by build.py — embedded Segoe UI + Windows Vista activity bar icons. */"]
    rules += font_faces()
    every = []
    for name, sels in ICONS.items():
        png = ROOT / "icons/vista/bar" / f"{name}.png"
        uri = "data:image/png;base64," + base64.b64encode(png.read_bytes()).decode()
        full = [f".monaco-workbench .action-label{s}" for s in sels]
        every += full
        rules.append(
            ",\n".join(full) + " {\n"
            f"  background: url(\"{uri}\") center / contain no-repeat !important;\n"
            "  mask: none !important;\n"
            "  -webkit-mask: none !important;\n"
            "}"
        )
    before = ",\n".join(f"{s}::before" for s in every)
    inbar = ",\n".join(s.replace(".monaco-workbench ", ".monaco-workbench .activitybar ") for s in every)
    # Must outrank VS Code's 9-class ".modern-ui .activitybar>.content … .action-label.uri-icon"
    chain = ".modern-ui .activitybar>.content :not(.monaco-menu)>.monaco-action-bar .action-item.action-item .action-label.action-label"
    modern = ",\n".join(chain + sel for sels in ICONS.values() for sel in sels)
    rules.append(f"""
{before} {{
  content: "" !important;
}}
/* modern UI paints a solid colour behind active extension icons; keep the artwork */
{modern} {{
  background-color: transparent !important;
}}
{inbar} {{
  background-size: 30px 30px !important;
  filter: drop-shadow(0 1px 2px rgba(0,0,0,.35));
}}
""")
    logo = base64.b64encode((ROOT / "icons/vscode.png").read_bytes()).decode()
    rules.append(
        "#aero-ribbon .aero-ribbon-orb::after {\n"
        f'  background: url("data:image/png;base64,{logo}") center / 20px 20px no-repeat;\n'
        "}"
    )
    (ROOT / "aero-icons.css").write_text("\n".join(rules) + "\n")


if __name__ == "__main__":
    build_theme()
    build_icons_css()
    build_ribbon()
    print("built themes/aero-color-theme.json, aero-icons.css, aero-ribbon.js, keybindings.aero.json")
