"""Rebuild the embedded HarmonyOS Sans SC faces (only needed for regeneration).

Usage:
    1. Download the variable HarmonyOS Sans SC from Huawei's design site
       (https://developer.huawei.com/consumer/cn/doc/design-guides/font-0000001828772001)
       and save it next to this script as ``HarmonyOS_Sans_SC.ttf``.
    2. python3 generate_harmonyos_sans_sc.py

The script instances the ``wght`` axis at 400/700, subsets the character set to
GB2312 + Latin/punctuation (Slint falls back to the system family for anything
outside it) and rewrites the C headers consumed by ``app_fonts.h``.
"""

from pathlib import Path

from fontTools import subset
from fontTools.ttLib import TTFont
from fontTools.varLib.instancer import instantiateVariableFont

HERE = Path(__file__).resolve().parent
SOURCE = HERE / "HarmonyOS_Sans_SC.ttf"
WEIGHTS = {400: ("regular", "Regular"), 700: ("bold", "Bold")}
FAMILY = "HarmonyOS Sans SC"


def charset() -> str:
    chars = set()
    for high in range(0xA1, 0xF8):
        for low in range(0xA1, 0xFF):
            try:
                chars.add(bytes([high, low]).decode("gb2312"))
            except UnicodeDecodeError:
                pass
    chars.update(chr(code) for code in range(0x20, 0x7F))
    chars.update(chr(code) for code in range(0xA0, 0x100))
    chars.update(chr(code) for code in range(0x2000, 0x2070))
    chars.update(chr(code) for code in range(0x3000, 0x3040))
    chars.update(chr(code) for code in range(0xFF00, 0xFF66))
    chars.update("←→↑↓•·…‰€£¥©®™✓✕⌘⌥⇧⏎")
    return "".join(sorted(chars))


def rename(font: TTFont, subfamily: str) -> None:
    name_table = font["name"]
    for name_id, value in {
        1: FAMILY,
        2: subfamily,
        4: f"{FAMILY} {subfamily}",
        6: f"HarmonyOSSansSC-{subfamily}",
        16: FAMILY,
        17: subfamily,
    }.items():
        for record in list(name_table.names):
            if record.nameID == name_id:
                name_table.names.remove(record)
        name_table.setName(value, name_id, 3, 1, 0x409)
        name_table.setName(value, name_id, 1, 0, 0)


def write_header(path: Path, data: bytes, stem: str) -> None:
    guard = f"_{stem.upper()}_H_"
    body = []
    for offset in range(0, len(data), 18):
        chunk = data[offset : offset + 18]
        body.append("    " + ", ".join(f"0x{byte:02x}" for byte in chunk) + ",")
    text = "\n".join(
        [
            f"#ifndef {guard}",
            f"#define {guard}",
            "",
            f"unsigned char {stem}_ttf[] = {{",
            *body,
            "};",
            "",
            f"unsigned int {stem}_ttf_len = {len(data)}u;",
            "",
            "#endif",
            "",
        ]
    )
    path.write_text(text, encoding="utf-8")


def main() -> None:
    text = charset()
    for weight, (suffix, subfamily) in WEIGHTS.items():
        font = instantiateVariableFont(
            TTFont(SOURCE), {"wght": weight}, inplace=True, updateFontNames=False
        )
        rename(font, subfamily)
        font["OS/2"].usWeightClass = weight
        if weight >= 600:
            font["head"].macStyle |= 1
        instance = HERE / f"instance-{suffix}.ttf"
        font.save(instance)

        options = subset.Options()
        options.hinting = False
        options.layout_features = ["kern", "liga", "ccmp", "locl"]
        subsetter = subset.Subsetter(options=options)
        subsetter.populate(text=text)
        subsetter.subset(font)
        out = HERE / f"harmonyos_sans_sc_{suffix}.ttf"
        font.save(out)
        write_header(
            HERE / f"harmonyos_sans_sc_{suffix}.h",
            out.read_bytes(),
            f"harmonyos_sans_sc_{suffix}",
        )
        instance.unlink()
        print(f"{out.name}: {out.stat().st_size // 1024} KB")


if __name__ == "__main__":
    main()
