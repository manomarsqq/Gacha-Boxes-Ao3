"""Check each Work Skin against AO3's own CSS rules, then copy it into its builder page.

    py build.py          check and copy (and write fiction-live.css, if the page has a Fiction.live switch)
    py build.py --check  only check

Run it in this folder after changing the *-work-skin.css file. AO3 refuses a skin if even one line breaks
its rules, so the check is a line-by-line port of AO3's filter (lib/css_cleaner.rb and
config/config.yml in github.com/otwcode/otwarchive, read 2026-12-17).
"""
import pathlib
import re
import sys

ROOT = pathlib.Path(__file__).parent

SHORTHAND = ("background border column cue flex font layer-background layout-grid list-style margin marker "
             "outline overflow padding page-break pause scrollbar text transform transition").split()
# the plain properties these skins could reasonably use, from SUPPORTED_CSS_PROPERTIES
PROPS = set(("accent-color align-content align-items align-self appearance aspect-ratio bottom box-shadow box-sizing "
             "caption-side clear clip color content cursor direction display empty-cells filter float height hyphens "
             "justify-content left letter-spacing line-break line-height max-height max-width min-height min-width "
             "opacity order orphans position quotes right size table-layout top unicode-bidi user-select vertical-align "
             "visibility white-space widows width word-break word-spacing word-wrap writing-mode z-index").split())

ALPHA = r"[a-z\-]+"
NUM = r"-?\.?\d{1,3}\.?\d{0,3}"
NUM_UNIT = NUM + r"\s*(?:deg|cm|em|ex|in|mm|pc|pt|px|s|%)?\s*,?\s*"
PAREN_NUM = r"\(\s*(?:" + NUM_UNIT + r")+\s*\)"
COLOR = r"#[0-9a-f]{3,6}|" + ALPHA + r"|rgba?" + PAREN_NUM + r"|hsla?" + PAREN_NUM
FUNC = r"(?:scalex?y?|translatex?y?|skewx?y?|rotatex?y?|matrix)" + PAREN_NUM
FILT = r"(?:blur|brightness|contrast|grayscale|hue-rotate|invert|opacity|saturate|sepia)" + PAREN_NUM
VALUE = re.compile(r"(?:(?:" + "|".join([FUNC, COLOR, NUM_UNIT, ALPHA, FILT]) + r"),?\s*)+", re.I)


def ok_value(v):
    return bool(VALUE.fullmatch(v.lower().replace("!important", "").strip()))


def split_tokens(v):
    """Split on spaces and commas that aren't inside brackets, as AO3's tokenizer does."""
    out, depth, cur = [], 0, ""
    for ch in v:
        if ch in " ,\n" and depth == 0:
            if cur:
                out.append(cur)
            cur = ""
            continue
        depth += (ch == "(") - (ch == ")")
        cur += ch
    return out + ([cur] if cur else []) if depth == 0 else [None]


def ok_tokens(v):
    for t in split_tokens(v):
        if t is None:
            return False
        if "gradient" in t:
            m = re.match(r"^[a-z\-]+\((.*)\)$", t, re.S)
            if not m or not ok_tokens(m.group(1)):
                return False
        elif not ok_value(t):
            return False
    return True


def check(css):
    errs = []
    css = re.sub(r"/\*.*?\*/", "", css, flags=re.S)
    if "@" in css:
        errs.append("@ rules (@media, @font-face, @keyframes) don't survive on AO3")
    for sel, body in re.findall(r"([^{}]+)\{([^{}]*)\}", css):
        sel = " ".join(sel.split())
        for d in filter(None, (x.strip() for x in body.split(";"))):
            prop, _, val = (x.strip() for x in d.partition(":"))
            short = any(s in prop for s in SHORTHAND)
            if prop not in PROPS and not short:
                errs.append(f"{sel}: property '{prop}' isn't on AO3's list")
            elif prop == "position" and val == "fixed":
                errs.append(f"{sel}: position: fixed")
            elif prop == "font-family":
                if not all(re.fullmatch(r"'?[a-z0-9\- ]+'?|\"?[a-z0-9\- ]+\"?", f.strip().lower()) for f in val.split(",")):
                    errs.append(f"{sel}: font-family {val}")
            elif prop == "content":
                if not re.fullmatch(r"'[^']*'|\"[^\"]*\"|none", val):
                    errs.append(f"{sel}: content {val}")
            elif prop == "aspect-ratio":
                if not re.fullmatch(ALPHA + "|" + NUM + r"(\s*/\s*" + NUM + ")?", val):
                    errs.append(f"{sel}: aspect-ratio {val}")
            elif not (ok_tokens(val) if short else ok_value(val)):
                errs.append(f"{sel}: value not allowed: {prop}: {val}")
    return errs


def main():
    bad = False
    for skin in sorted(ROOT.glob("*-work-skin.css")):
        name = skin.name
        css = skin.read_text(encoding="utf-8")
        errs = check(css)
        print(f"{name}: {len(css):,} characters, " + ("passes AO3's rules" if not errs else f"{len(errs)} problem(s)"))
        for e in errs:
            print("   ", e)
        bad = bad or bool(errs)
        page = ROOT / "index.html"
        if errs or "--check" in sys.argv or not page.exists():
            continue
        html = page.read_text(encoding="utf-8")
        new = re.sub(r'(<script type="text/plain" id="skin-css">).*?(</script>)',
                     lambda m: m.group(1) + "\n" + css.strip() + "\n" + m.group(2), html, count=1, flags=re.S)
        if new != html:
            page.write_text(new, encoding="utf-8", newline="\n")
            print("    copied into index.html")
        # a page with a Fiction.live switch also gets its story CSS: the skin plus the page's fl-css block
        fl = re.search(r'<script type="text/plain" id="fl-css">(.*?)</script>', new, flags=re.S)
        if fl:
            body = re.sub(r"^\s*/\*.*?\*/\s*", "", css, count=1, flags=re.S).strip()
            out = strong_fl(fl.group(1).strip().replace("@@SKIN@@", body)) + "\n"
            dest = ROOT / "fiction-live.css"
            if not dest.exists() or dest.read_text(encoding="utf-8") != out:
                dest.write_text(out, encoding="utf-8", newline="\n")
                print("    wrote fiction-live.css")
    sys.exit(bad)


FL_BOOST = ":not(#gx)"


def split_top(sel):
    """Split a selector list on the commas that aren't inside brackets."""
    parts, depth, last = [], 0, 0
    for i, c in enumerate(sel):
        if c == "(":
            depth += 1
        elif c == ")":
            depth -= 1
        elif c == "," and not depth:
            parts.append(sel[last:i])
            last = i + 1
    parts.append(sel[last:])
    return parts


def strong_fl(css):
    """Fiction.live's styles for chapter text outrank a plain class, so the first part of
    every rule outside an @-block gets :not(#gx), which counts as an id. It must not name
    anything outside the box: alpha.fiction.live puts its own ".fl-own" in front of every
    rule, so "body .gx-box" would never match there. Same as strongFL in the page."""
    out, i, n = [], 0, len(css)
    while i < n:
        c, b = css.find("/*", i), css.find("{", i)
        if b < 0:
            out.append(css[i:])
            break
        if 0 <= c < b:
            e = css.find("*/", c) + 2
            out.append(css[i:e])
            i = e
            continue
        sel, depth, j = css[i:b], 1, b + 1
        while j < n and depth:
            depth += {"{": 1, "}": -1}.get(css[j], 0)
            j += 1
        if re.match(r"\s*@", sel):
            out.append(sel)
        else:
            out.append(",".join(re.sub(r"^\s*\.?[\w-]+", lambda m: m.group(0) + FL_BOOST, p, count=1)
                                for p in split_top(sel)))
        out.append(css[b:j])
        i = j
    return "".join(out)


if __name__ == "__main__":
    sys.stdout.reconfigure(encoding="utf-8")
    main()
