"""Swap the README's kaomoji of the day. Picks by date so every run on the same day agrees."""
import datetime
import pathlib
import re
import sys

KAOMOJI = [
    "(=^･ω･^=)",
    "( ˘ω˘ )zzZ",
    "(ง •̀_•́)ง",
    "ʕ•ᴥ•ʔ",
    "(っ˘ڡ˘ς)",
    "(⌐■_■)",
    "(￣ω￣;)",
    "ヾ(＾∇＾)",
    "(・_・ヾ",
    "(｡◕‿◕｡)",
    "(°ロ°) !",
    "(￣^￣)ゞ",
    "(*/ω＼*)",
    "┐(︶▽︶)┌",
    "(ﾉ◕ヮ◕)ﾉ*:･ﾟ✧",
    "( •_•)>⌐■-■",
    "(ᵔᴥᵔ)",
    "(╥﹏╥)",
    "(｀・ω・´)",
    "(o^▽^o)",
    "(；一_一)",
    "＼(º □ º l|l)/",
    "(◕‿◕✿)",
    "(￣～￣;)",
]

PATTERN = re.compile(r"(<!--KAOMOJI:START-->).*?(<!--KAOMOJI:END-->)", re.S)


def pick(day: datetime.date) -> str:
    return KAOMOJI[day.toordinal() % len(KAOMOJI)]


def main(readme: pathlib.Path, day: datetime.date) -> int:
    text = readme.read_text(encoding="utf-8")
    if not PATTERN.search(text):
        print("kaomoji markers not found in README", file=sys.stderr)
        return 1
    face = pick(day)
    # Function replacement so backslashes in a kaomoji are never read as regex escapes.
    readme.write_text(PATTERN.sub(lambda m: m.group(1) + face + m.group(2), text), encoding="utf-8")
    print(f"kaomoji of the day: {face}")
    return 0


# Kaomoji aren't in every console's code page (Windows cp1252), so always print UTF-8.
sys.stdout.reconfigure(encoding="utf-8")

if __name__ == "__main__":
    path = pathlib.Path(sys.argv[1] if len(sys.argv) > 1 else "README.md")
    sys.exit(main(path, datetime.datetime.now(datetime.timezone.utc).date()))
