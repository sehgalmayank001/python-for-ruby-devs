"""Convert Logseq pages (outline markdown) into plain markdown for a docs site."""
import re, sys, pathlib

SRC = pathlib.Path(sys.argv[1])
OUT = pathlib.Path(sys.argv[2])
OUT.mkdir(parents=True, exist_ok=True)

PAGES = {  # Logseq file name -> (slug, title)
    "🐍 Python Installation Guide for macOS.md": ("installation", "Python Installation Guide for macOS"),
    "Package Management.md": ("package-management", "Package Management"),
    "Basic Python Console.md": ("python-console", "Basic Python Console"),
    "PEP 8 Style Guide.md": ("pep8", "PEP 8 Style Guide"),
    "Bytes vs Str.md": ("bytes-vs-str", "Bytes vs Str"),
    "String Formatting.md": ("string-formatting", "String Formatting"),
    "Iteration and Control Flow.md": ("iteration", "Iteration and Control Flow"),
    "Data Types.md": ("data-types", "Data Types"),
    "Type Conversion.md": ("type-conversion", "Type Conversion"),
    "String Mutability.md": ("string-mutability", "String Mutability"),
    "Named Arguments.md": ("named-arguments", "Named Arguments"),
    "Procs, Lambdas and Blocks.md": ("procs-lambdas-blocks", "Procs, Lambdas and Blocks"),
    "Stabby Lambda.md": ("stabby-lambda", "Stabby Lambda"),
    "Multiline Blocks.md": ("multiline-blocks", "Multiline Blocks"),
    "OOP.md": ("oop", "OOP"),
    "Meta-Programming.md": ("meta-programming", "Meta-Programming"),
    "Imports in Domain-Driven Systems.md": ("imports-ddd", "Imports in Domain-Driven Systems"),
    "Jinja.md": ("jinja", "Jinja"),
    "Sidekiq to Celery Migration Guide.md": ("sidekiq-to-celery", "Sidekiq to Celery Migration Guide"),
}
TITLE_TO_SLUG = {t.lower(): s for s, t in PAGES.values()}
TITLE_TO_SLUG["🐍 python installation guide for macos"] = "installation"

PROP = re.compile(r"^[A-Za-z_-]+:: ")  # Logseq property "key:: value" (Ruby Foo::Bar has no space)
ITALIC_IN_CODE = [
    re.compile(r"\*([├└│─]+)\*"),                                  # *├──* in folder trees
    re.compile(r"(?<![\w*])\*([\w.\-]+/)\*"),                      # *my_project/* in folder trees
    re.compile(r"\*(#.*)\*(?=\s*$)"),                                 # *# comment* (to end of line)
    re.compile(r"(?<![\w*])\*([@$:]?[A-Za-z_][\w.]*[!?=]?)\*(?![\w*])"),  # *keyword*, *upcase!*, *@name*
    re.compile(r"(?<=def )\*([^*\s]+)\*"),                          # def (runs last, after *def* is unwrapped) *<=>*(other)
]

COLLAPSED_CHILD = re.compile(r"^(\t*)- (.+)\n\1  collapsed:: true\n((?:\1\t.*\n?)+)", re.M)

def collapsed_children_to_details(text: str) -> str:
    """A Logseq child block marked collapsed:: true becomes a collapsible '??? note' box on the site."""
    def repl(m):
        depth, title, body = len(m.group(1)), m.group(2).strip(), m.group(3)
        inner = []
        for line in body.rstrip("\n").split("\n"):
            rest = line[depth + 1:]                        # drop the child's tab level
            rest = re.sub(r"^\t*- ", "", rest) if re.match(r"^\t*- ", rest) else re.sub(r"^\t*  ", "", rest)
            inner.append(rest)
        cont = "\t" * max(depth - 1, 0) + "  "             # continuation of the parent block
        lines = [f'{cont}??? note "{title}"', cont] + [cont + "    " + l if l else cont for l in inner]
        return "\n".join(lines) + "\n"
    return COLLAPSED_CHILD.sub(repl, text)


def outline_to_markdown(text: str) -> str:
    src = text.split("\n")
    out = []
    in_code = False
    for i, line in enumerate(src):
        stripped = line.lstrip("\t")
        depth = len(line) - len(stripped)
        if stripped.lstrip("- ").strip().startswith("```"):
            in_code = not in_code
        elif not in_code and PROP.match(stripped.lstrip("- ").strip()):
            continue
        if stripped.startswith("- "):
            content = stripped[2:]
            nxt = src[i + 1] if i + 1 < len(src) else ""
            continues = nxt.startswith("  ") and not nxt.lstrip("\t").startswith("- ")
            is_item = not continues and not content.startswith(("#", "```", "|", "---")) and content.strip()
            line = ("    " * depth + "- " + content) if is_item else content
        elif stripped == "-":
            line = ""
        elif line.startswith("  "):
            line = line[2:]
        out.append(line)
    return "\n".join(out)


# --- Restore blank lines the Logseq paste lost (every real blank line became a line break) ---

PY_DEF = re.compile(r"^(class |def |async def |@)")

def restore_python_blanks(lines: list[str]) -> list[str]:
    """PEP 8 spacing: 2 blank lines around top-level defs/classes, 1 between methods."""
    if any(l.lstrip().startswith(">>>") for l in lines):
        return lines                                    # REPL transcript, leave as typed
    out: list[str] = []
    top_block = False                                   # inside a top-level def/class body
    in_string = False                                   # inside a triple-quoted string: leave untouched
    depth = 0
    decorator_indent = None
    for line in lines:
        stripped, indent = line.strip(), len(line) - len(line.lstrip())
        quotes = line.count('"""') + line.count("'''")
        if in_string or not stripped:
            out.append(line)
            in_string ^= quotes % 2 == 1
            continue
        in_string ^= quotes % 2 == 1
        depth_before = depth                            # inside ( [ { of a multi-line call/def: no blanks
        code_part = line.split("#", 1)[0]
        depth = max(0, depth + sum(code_part.count(c) for c in "([{") - sum(code_part.count(c) for c in ")]}"))
        if depth_before > 0:
            out.append(line)
            continue
        want = 0
        prev = next((l for l in reversed(out) if l.strip()), None)
        prev_indent = len(prev) - len(prev.lstrip()) if prev else 0
        if PY_DEF.match(stripped) and prev is not None:
            if decorator_indent == indent:
                want = 0                                # decorator (possibly multi-line) directly above                                # decorator directly above
            elif prev.rstrip().endswith(":") and prev_indent < indent:
                want = 0                                # first member right after the header
            else:
                want = 2 if indent == 0 else 1
        elif indent == 0 and top_block and prev_indent > 0:
            want = 2                                    # code after a top-level def/class
        if stripped.startswith("@"):
            decorator_indent = indent if decorator_indent != indent else decorator_indent
        elif decorator_indent is not None and indent <= decorator_indent:
            decorator_indent = None
        if indent == 0:
            top_block = bool(PY_DEF.match(stripped)) or (top_block and stripped.startswith("@"))
        if want:
            # keep comments that sit right above a def attached to it
            k = len(out)
            while k > 0 and out[k - 1].strip().startswith("#") and \
                    len(out[k - 1]) - len(out[k - 1].lstrip()) == indent:
                k -= 1
            have = 0
            while k - have > 0 and not out[k - have - 1].strip():
                have += 1
            if k > 0:
                out[k:k] = [""] * max(0, want - have)
        out.append(line)
    return out

RUBY_SNIPPETS: dict[str, str] = {}

def queue_ruby(body: list[str]) -> list[str]:
    """Ruby lost its indentation too; rubocop fixes it in one batch after conversion."""
    key = f"@@RUBY{len(RUBY_SNIPPETS):04d}@@"
    RUBY_SNIPPETS[key] = "\n".join(body)
    return [key]

def format_ruby_batch() -> dict[str, str]:
    import subprocess, tempfile, os
    tmp = pathlib.Path(tempfile.mkdtemp())
    for key, code in RUBY_SNIPPETS.items():
        (tmp / f"{key.strip('@')}.rb").write_text(code + "\n")
    cops = ",".join([
        "Layout/IndentationWidth", "Layout/IndentationConsistency", "Layout/EndAlignment",
        "Layout/DefEndAlignment", "Layout/ElseAlignment", "Layout/EmptyLineBetweenDefs",
        "Layout/BlockAlignment", "Layout/CaseIndentation", "Layout/RescueEnsureAlignment",
        "Layout/AccessModifierIndentation", "Layout/EmptyLinesAroundAccessModifier", "Layout/EmptyLines", "Layout/CommentIndentation",
    ])
    env = dict(os.environ, ASDF_RUBY_VERSION="4.0.10")
    subprocess.run(["rubocop", "--autocorrect", "--only", cops,
                    "--format", "quiet", str(tmp)], env=env, capture_output=True, cwd=tmp)
    return {k: (tmp / f"{k.strip('@')}.rb").read_text().rstrip("\n") for k in RUBY_SNIPPETS}

def clean_code_block(lines: list[str]) -> list[str]:
    body = lines[1:-1]
    cleaned = []
    for l in body:
        for rx in ITALIC_IN_CODE:
            l = rx.sub(r"\1", l)
        cleaned.append(l)
    code_lines = [i for i, l in enumerate(cleaned) if l.strip()]
    followed = sum(1 for i in code_lines if i + 1 < len(cleaned) and not cleaned[i + 1].strip())
    blank_ratio = (len(cleaned) - len(code_lines)) / len(cleaned) if cleaned else 0
    was_paste = bool(code_lines and (followed >= 0.8 * (len(code_lines) - 1) or blank_ratio > 0.45))
    if was_paste:  # paste artifact: blank line after every line
        cleaned = [l for i, l in enumerate(cleaned)
                   if l.strip() or (0 < i < len(cleaned) - 1 and not cleaned[i - 1].strip())]
        cleaned = [l if l.strip() else "" for l in cleaned]
        cleaned = [l for i, l in enumerate(cleaned) if l or (i and cleaned[i - 1])]
        while cleaned and not cleaned[0].strip():
            cleaned.pop(0)
        while cleaned and not cleaned[-1].strip():
            cleaned.pop()
    lang = lines[0].strip("`").split()[0] if lines[0].strip("`") else ""
    if lang == "python" and was_paste:
        cleaned = restore_python_blanks(cleaned)
    elif lang == "ruby":
        cleaned = queue_ruby(cleaned)
    return [lines[0]] + cleaned + [lines[-1]]

def fix_prose(line: str) -> str:
    line = re.sub(r"\*{4}(.+?)\*{4}", r"**\1**", line)
    if re.match(r"#{1,6} ", line):  # headings are already bold; ** inside them makes the sidebar uneven
        line = re.sub(r"^(#{1,6} )\*\*(?!`)", r"\1", line)
        line = re.sub(r"(\\\*\\\*|\*{2,})\s*$", "", line)
        line = re.sub(r"\*\*`\*\*(.+?)\*\*`\*\*", r"`\1`", line)
        line = re.sub(r"\*{4,}(\w+)\*{4,}", r"`__\1__`", line)   # ****init**** was __init__
        line = re.sub(r"(?<!\\)\*\*(?=kwargs)", r"\\*\\*", line)        # keep **kwargs literal
        if line.count("**") % 2:                                   # unbalanced opener left over
            line = line.replace("**", "", 1)
    def link(m):
        name = m.group(1)
        slug = TITLE_TO_SLUG.get(name.lower())
        return f"[{name}]({slug}.md)" if slug else name
    line = re.sub(r"\{\{embed (\[\[[^\]]+\]\])\s*\}\}", r"See also: \1", line)  # Logseq page embed
    line = re.sub(r"\[\[([^\]]+)\]\]", link, line)
    return line

def convert(text: str, title: str) -> str:
    lines = outline_to_markdown(collapsed_children_to_details(text)).split("\n")
    out, code, in_code = [], [], False
    for l in lines:
        if l.strip().startswith("```"):
            if not in_code:
                in_code, code = True, [l.strip()]
                fence_indent = l[:len(l) - len(l.lstrip())]   # fences inside a ??? note box are indented
            else:
                code.append("```")
                if out and out[-1].strip():
                    out.append("")
                body = [c[len(fence_indent):] if c.startswith(fence_indent) else c for c in code[1:-1]]
                out.extend(fence_indent + c if c else "" for c in clean_code_block([code[0]] + body + [code[-1]]))
                out.append("")
                in_code = False
            continue
        if in_code:
            code.append(l)
        else:
            if l.lstrip().startswith("- ") and out and out[-1].strip() and not out[-1].lstrip().startswith("- "):
                out.append("")
            if re.match(r"#{1,6} ", l) and out and out[-1].strip():
                out.append("")
            out.append(fix_prose(l))
    md = "\n".join(out)
    md = re.sub(r"(\|[^\n]*\|)\n\s*\n(?=\|)", r"\1\n", md)          # tables: drop blank lines between rows
    md = re.sub(r"(\|[^\n]*\|)\n\s*\n(?=\|)", r"\1\n", md)
    parts = re.split(r"(^```.*?^```$)", md, flags=re.M | re.S)   # collapse blank runs outside code only
    md = "".join(p if p.startswith("```") else re.sub(r"\n{3,}", "\n\n", p) for p in parts).strip()
    if not md.startswith("# "):
        md = f"# {title}\n\n" + md
    return format_code(strip_page_toc(md)) + "\n"


# --- Publish-time formatting: make the explanations in code comments stand out ---

HEADER = re.compile(r"^#\s*((?:❌|✅).*|Usage(?: examples?)?:?)\s*$")
OUTPUT_START = re.compile(r"^#\s*Output:?\s*$")
FENCE = re.compile(r"^```(\w*)[^\n]*\n(.*?)\n```$", re.S | re.M)

def fence(lang, body, title=None):
    t = f' title="{title}"' if title else ""
    return f"```{lang}{t}\n{body}\n```"

def split_block(lang: str, body: str) -> list[str]:
    """Split one code block into titled segments and output blocks."""
    lines = body.split("\n")
    segments, cur, title = [], [], None

    # A short unindented comment on the first line is the block's label.
    if (len(lines) > 1 and lines[0].startswith("#") and len(lines[0]) <= 60
            and not lines[1].startswith("#") and not HEADER.match(lines[0])
            and not OUTPUT_START.match(lines[0])):
        title, lines = lines[0].lstrip("#").strip(), lines[1:]

    def flush():
        nonlocal cur, title
        while cur and not cur[-1].strip():
            cur.pop()
        while cur and not cur[0].strip():
            cur.pop(0)
        if cur:
            segments.append(fence(lang, "\n".join(cur), title))
        cur, title = [], None

    i = 0
    while i < len(lines):
        line = lines[i]
        if HEADER.match(line):                      # ❌ / ✅ / Usage start a new titled segment
            flush()
            title = HEADER.match(line).group(1).strip()
        elif OUTPUT_START.match(line):              # # Output: + following comment lines
            out = []
            j = i + 1
            while j < len(lines) and lines[j].startswith("#"):
                out.append(re.sub(r"^#\s?", "", lines[j]))
                j += 1
            if out:
                flush()
                segments.append(fence("text", "\n".join(out), "Output"))
                i = j
                continue
            cur.append(line)
        else:
            cur.append(line)
        i += 1
    flush()
    return segments or [fence(lang, body)]

def format_code(md: str) -> str:
    md = FENCE.sub(lambda m: "\n\n".join(split_block(m.group(1), m.group(2))), md)
    return tabs_for_pairs(md)

HEADING = re.compile(r"^(#{2,6}) (.+)$")

def heading_label(text: str) -> str:
    return re.sub(r"\*+", "", text).strip().rstrip(":").strip()


def chunks(section: list[str]) -> list[list[str]]:
    """Split a section into code-block and paragraph chunks, so rows can line up."""
    out, cur, in_code = [], [], False
    def push():
        nonlocal cur
        while cur and not cur[-1].strip():
            cur.pop()
        if any(l.strip() for l in cur):
            out.append(cur)
        cur = []
    for l in section:
        if l.startswith("```"):
            if not in_code:
                push()
                in_code = True
                cur.append(l)
            else:
                cur.append(l)
                in_code = False
                push()
            continue
        if in_code:
            cur.append(l)
        elif not l.strip():
            if cur and not cur[0].startswith("- "):
                push()
        else:
            cur.append(l)
    push()
    return out

def strip_page_toc(md: str) -> str:
    """Drop the in-page 'Table of Contents' list; the site shows 'On this page' on the right."""
    return re.sub(r"^#{1,3} \**Table of Contents\**\s*\n.*?(?=^#{1,6} )", "", md, count=1, flags=re.M | re.S)

def tabs_for_pairs(md: str) -> str:
    """Put sibling '### Ruby …' / '### Python …' sections side by side in a grid."""
    lines = md.split("\n")
    heads, in_code = [], False          # (line index, level, text)
    for i, l in enumerate(lines):
        if l.startswith("```"):
            in_code = not in_code
        elif not in_code and (m := HEADING.match(l)):
            heads.append((i, len(m.group(1)), m.group(2)))
    lang = lambda t: ("ruby" if "ruby" in t.lower() and "python" not in t.lower()
                      else "python" if "python" in t.lower() and "ruby" not in t.lower() else None)
    replace = {}                         # start index -> (end index, new lines)
    k = 0
    while k + 1 < len(heads):
        (i1, lv1, t1), (i2, lv2, t2) = heads[k], heads[k + 1]
        nxt = heads[k + 2][0] if k + 2 < len(heads) else len(lines)
        if lv1 == lv2 and {lang(t1), lang(t2)} == {"ruby", "python"}:
            # second section ends at the next heading of the same or higher level
            end = next((h[0] for h in heads[k + 2:] if h[1] <= lv1), len(lines))
            if nxt == end:               # no sub-headings inside the pair
                left, right = chunks(lines[i1 + 1:i2]), chunks(lines[i2 + 1:end])
                left.insert(0, [f"**{heading_label(t1)}**"])
                right.insert(0, [f"**{heading_label(t2)}**"])
                n = max(len(left), len(right))
                left += [[]] * (n - len(left))
                right += [[]] * (n - len(right))
                out = ['<div class="grid side-by-side" markdown>', ""]
                for l_chunk, r_chunk in zip(left, right):
                    for c in (l_chunk, r_chunk):
                        out += ["<div markdown>", ""] + c + ["", "</div>", ""]
                out += ["</div>", ""]
                replace[i1] = (end, out)
                k += 2
                continue
        k += 1
    if not replace:
        return md
    result, i = [], 0
    while i < len(lines):
        if i in replace:
            end, block = replace[i]
            result += block
            i = end
        else:
            result.append(lines[i])
            i += 1
    return "\n".join(result)

pages_md = {}
for fname, (slug, title) in PAGES.items():
    pages_md[slug] = convert((SRC / fname).read_text(), title)
formatted = format_ruby_batch()
for slug, md in pages_md.items():
    for key, code in formatted.items():
        if key in md:
            # keep the indentation the snippet sits at (inside grids it has none, inside lists it may)
            md = re.sub(r"^([ \t]*)" + re.escape(key) + r"$",
                        lambda m: "\n".join(m.group(1) + l if l else "" for l in code.split("\n")), md, flags=re.M)
    (OUT / f"{slug}.md").write_text(md)
    print("ok", slug)
