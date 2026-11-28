"""Build BananaBoiz/BananaBoiz.qss from the Sass-style sources.

Mumble's base theme only uses plain $variables (no mixins, nesting or
functions) plus simple arithmetic on $base-padding, such as
"$base-padding * 2". This does those two things the way Sass would, so no
Sass install is needed. Run from anywhere:

    python build.py
"""
import re
from pathlib import Path

HERE = Path(__file__).resolve().parent
DEFS = HERE / "source" / "Imports" / "Banana Definitions.scss"
BASE = HERE / "source" / "Imports" / "Base Theme.scss"
HEADER = HERE / "source" / "BananaBoiz.scss"
OUT = HERE / "BananaBoiz" / "BananaBoiz.qss"

VAR_RE = re.compile(r"\$([A-Za-z_][\w-]*)")


def strip_line_comments(text: str) -> str:
    # Remove // comments, but not the // inside url(...) or "https://".
    return re.sub(r"(?m)(^|\s)//(?!/).*$", r"\1", text)


def load_vars(path: Path) -> dict:
    values = {}
    for line in strip_line_comments(path.read_text(encoding="utf-8")).splitlines():
        m = re.match(r"\s*\$([\w-]+)\s*:\s*(.+?);\s*$", line)
        if m:
            name, value = m.groups()
            # Resolve references to variables defined earlier.
            value = VAR_RE.sub(lambda r: values[r.group(1)], value)
            values[name] = value
    return values


NUM_RE = re.compile(r"\d+(?:\.\d+)?(?:px)?|[-+*/]")


def eval_length_math(value: str) -> str:
    """Evaluate Sass-style length math, e.g. '4px - 1 4px*4+4' -> '3px 20px'.

    Space-separated terms stay separate, as in Sass; an operator joins the
    numbers on either side of it into one term.
    """
    tokens = NUM_RE.findall(value)
    if "".join(tokens).replace(" ", "") != re.sub(r"\s+", "", value):
        raise SystemExit(f"Can't evaluate length expression: {value!r}")
    terms, current, after_op = [], [], False
    for tok in tokens:
        if tok in "+-*/":
            current.append(tok)
            after_op = True
        else:
            if current and not after_op:
                terms.append(current)
                current = []
            current.append(tok.removesuffix("px"))
            after_op = False
    terms.append(current)
    out = []
    for term in terms:
        result = eval("".join(term), {"__builtins__": {}})  # digits and + - * / only
        result = int(result) if float(result).is_integer() else round(result, 2)
        out.append(f"{result}px")
    return " ".join(out)


def fill_declaration(line: str, values: dict) -> str:
    m = re.match(r"(\s*[\w-]+\s*:\s*)(.*?)(;\s*)$", line)
    if m and "$" in m.group(2):
        prop, value, end = m.groups()
        filled = VAR_RE.sub(lambda r: values[r.group(1)], value)
        # Only lengths do math; colors, urls and fonts never contain + * / or " - ".
        if re.search(r"\d(?:px)?\s*[-+*/]\s*\d", filled) and not re.search(r"[#(\"']", filled):
            filled = eval_length_math(filled)
        return prop + filled + end
    return VAR_RE.sub(lambda r: values[r.group(1)], line)


def build_body(values: dict) -> str:
    base = strip_line_comments(BASE.read_text(encoding="utf-8"))
    missing = sorted(set(VAR_RE.findall(base)) - values.keys())
    if missing:
        raise SystemExit(f"Undefined variables in base theme: {', '.join(missing)}")
    body = "\n".join(fill_declaration(line, values) for line in base.split("\n"))
    # Base Theme.scss has "QTabBar::tab:selected,\n{". Sass drops the dangling
    # comma, but Qt rejects it, so drop it here too.
    body = re.sub(r",\s*\{", "\n{", body)
    leftover = re.findall(r"\$[\w-]+|\d\s+[-+*/]\s+\d", body)
    if leftover:
        raise SystemExit(f"Unprocessed Sass left in output: {leftover[:5]}")
    return body


def main() -> None:
    values = load_vars(DEFS)
    body = build_body(values)
    header = HEADER.read_text(encoding="utf-8").split("*/")[0] + "*/\n\n"
    OUT.write_text(header + body, encoding="utf-8", newline="\n")
    print(f"Wrote {OUT} ({len(body.splitlines())} lines, {len(values)} colors/settings)")


if __name__ == "__main__":
    main()
