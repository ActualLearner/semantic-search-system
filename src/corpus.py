"""Build data/articles.jsonl: split each directive into short numbered sections (run once).

    python -m src.corpus            (reads data/text/<directive>.md)

Source text: the text extracted from each NBE directive PDF, one markdown file per
directive in data/text/, page by page (PDF links in data/sources.csv).

ONE DOCUMENT = ONE NUMBERED SECTION. A directive is made of articles ("**22.** **CASH
LIMITS**"), and articles are made of numbered sections ("22.6 Birr holding limit for
persons entering or departing Ethiopia"). Each section becomes one document, so the
documents are short and nothing is thrown away: every line of the source ends up in
exactly one document's text, except headings (kept in the `heading` / `annex` fields)
and the few things listed under "Removed" below.

Ids are "<directive>:<where>", and <where> is the number printed in the directive:

    FXD/01/2024:22.6           section 22.6
    FIS/03/2020:8              article 8, which has no numbered sections
    FXD/01/2024:2.6-2.13       definitions 2.6 to 2.13, grouped (see Definitions)
    FXD/01/2024:12.3.4-12.3.6  part of a long section, split at its next level
    FXD/01/2024:A1:1.6#2       part 2 of a long section cut at its list items
    FXD/01/2024:A2:1.6         section 1.6 of Annex Two
    FXD/01/2024:A3:0           text in Annex Three before its article 1
    SBB/90/2024:F2:p1          page 1 of Form BSD2 (a blank report form)
    FXD/01/2024:preamble:p3    page 3 of the text before Article 1
    FXD/01/2024:part5          the introduction under "PART FIVE", before Article 13

Each record: id, directive, directive_title, article, section, heading (the article's
heading, e.g. "CASH LIMITS"), annex (the annex title, or null), boilerplate (see
below), and text. `text` is the section's own words as extracted, minus markup. No
directive title or article heading is added to it: adding headers is an improvement
to measure later, so it must not be baked in here.

How each case is handled:

- Sections. A section starts on a line beginning with "<article>.<n>" ("22.6", "**4.1**",
  "2.2Concession"). FIS/03/2020 numbers its sub-articles "1)", "2)": those count too,
  and are written "4.2" (the directive itself cites them as "4(2)"). Section numbers
  must go up inside an article. A line such as "7.2 below, while..." that follows
  "presented in sub-article" is a cross-reference broken across lines, not a new
  section, so it stays in the text. Very short sections stay as they are
  ("SBB/87/2024:5.3 Intraday interbank exposures."): one section, one document.
- Lead-in. Text between an article heading and its first section ("For the purpose of
  this Directive:") is joined to the first section when the two fit in MAX_WORDS;
  otherwise it is a document of its own, labelled with the article number.
- Long sections. A section over MAX_WORDS words is split at its next numbering level
  (12.3 into 12.3.1, 12.3.2, ...), and consecutive sub-sections are grouped back into
  documents of at most MAX_WORDS words. The section's opening lines (its title) go
  with its first sub-section. This repeats one level down if needed. A section with
  no deeper numbered level is cut at its list items ("a.", "i.", "1.") into parts
  "#1", "#2" instead, because list letters restart and cannot be used in an id.
  Text with neither stays whole, however long.
- Grouping (`pack`) makes the fewest documents that fit in MAX_WORDS, of roughly
  equal length, so a split never leaves a 10-word scrap at the end.
- Definitions (an article whose heading says "Definition"). Each definition is a
  section, but 90 one-line documents would be silly, so consecutive definitions are
  grouped into documents of at most MAX_WORDS words ("2.6-2.13"). A definition is only
  cut if it is itself over MAX_WORDS (e.g. SBB/90/2024 2.25 and its parts 2.25.1-6).
- Articles. A bold number and title on their own line. Article numbers must go up
  (by at most MAX_ARTICLE_JUMP), so a bold "1. Residents of Ethiopia" inside Article 14
  is a list item, not a new article. A repeated number (an OCR slip, e.g. FIS/03/2020
  has two "9."s) becomes "9b". A bold line right after the heading with no number is
  the heading's second line ("**14.** **FCY ACCOUNTS ... ETHIOPIANS,**" /
  "**INCLUDING FOREIGN NATIONALS ...**").
- Preamble. Everything before Article 1 (cover letter, table of contents, the
  "WHEREAS" clauses) has no numbering to split on, so it becomes one document per PDF
  page that has text ("preamble:p1", "preamble:p2", in page order).
- PART headings ("PART FIVE: FOREIGN CURRENCY ACCOUNTS") are headings, not text. Any
  text between a PART heading and the next article is its own document ("part5").
- Annexes. A bold or "#" line starting "Annex", "Appendix", "Schedule" or "Form-"
  starts an annex. Its label comes from its own name: Annex One / Annex 1 / Annex I =
  A1, Schedule II = S2, Form-BSD2 = F2. "Annex 1 (Cont.)" is the same annex continuing
  on the next page, so it is just text. There are two kinds:
    * Rule annexes (FXD/01/2024 Annexes One to Six, SBB/90/2024 Annex I) restart their
      article and section numbering at 1, so they are split exactly like the main text
      and get ids such as "A2:1.6". The annex title goes in `annex`, not in the text;
      text before the annex's article 1 is "A3:0".
    * Blank report forms: an annex whose title lines mention a form, report, return,
      table or "Name of Bank". Their numbered lines are table rows ("1.1 Term Loans
      0"), not sections, so a form becomes one document per PDF page, title included.
      Pages are not split further (the longest is about 220 words).
- Boilerplate is KEPT: the preamble, Short Title, Effective Date and Repeal articles
  or sections, and blank forms carry no rules, but a real search index would contain
  them. `boilerplate` marks them so that dropping them can be measured later; nothing
  in the search code reads it.
- OCR noise is KEPT (letterheads, stray symbols, "Ethiopian Birr 2, 500,000.00"):
  scanned PDFs really look like that, and it is part of the problem. So are the
  directives' own numbering slips (FXD/01/2024 Annex Two has no 1.8): left as printed.

Removed: the page markers ("## Page 5", "--- end of page=4 ---"), the printed page
number at the foot of each page ("**4**"), the title line at the top of each file,
the "ANNEXES" divider page, and markup (bold "**", heading "#", italic "_x_").
"""
import csv
import json
import math
import re
import statistics
from dataclasses import dataclass, field

from src.dataset import ARTICLES, ROOT

SOURCES = ROOT / "data" / "sources.csv"
TEXT = ROOT / "data" / "text"

MAX_WORDS = 200  # "short document": a long section is split, definitions are grouped, up to this
MAX_ARTICLE_JUMP = 2  # article numbers go up by 1 (2 allows one missed heading)

PAGE_START = re.compile(r"^## Page \d+\s*$")
PAGE_END = re.compile(r"^--- end of page=\d+ ---\s*$")
PAGE_NUMBER = re.compile(r"^[\s*#]*\d{1,3}[\s*]*$")  # "**4**" or "12" alone on a line

# An article heading is a number and a title on their own line, with bold markup on the
# number or the title. Plain "1. Application letter;" list items are not bold.
ARTICLE = re.compile(
    r"^\s*(?:#+\s*)?(?:\*\*\s*(?P<n1>\d{1,2})\.?\s*\*\*\s*\*\*(?P<t1>[^*]{2,120})\*\*"
    r"|\*\*\s*(?P<n2>\d{1,2})\.\s+(?P<t2>[^*]{2,120})\*\*"
    r"|(?P<n3>\d{1,2})\.\s+\*\*(?P<t3>[^*]{2,120})\*\*)\s*:?\s*$"
)
# An annex starts on a bold or "#" heading line: "**ANNEX ONE: ...**", "###### Annex",
# "# **Schedule I**", "**Form – BSD2/SBB/90/2024**". "ANNEXES" (the divider page) is not one.
ANNEX = re.compile(r"(?i)^\s*(?:#+\s*(?:\*\*)?|\*\*)\s*(?P<kind>annex|appendix|schedule|form)(?:\b|\s*[-–])(?P<rest>.*)")
FORM_TITLE = re.compile(r"(?i)\b(forms?|reports?|returns?|tables?|name of bank|reporting)\b")
FILL_IN = re.compile(r"(?i)__|:\s*$|^(name of|reporting|total capital|for the (quarter|week))")
PART = re.compile(r"(?i)^\W*part\s+(one|two|three|four|five|six|seven|eight)\b")
ANNEXES_DIVIDER = re.compile(r"(?i)^\W*annexes\W*$")
DEFINITIONS = re.compile(r"(?i)definition")
BOILERPLATE = re.compile(r"(?i)^(short title|title|effective date|repeal)")
# A number at the start of a line that only continues a cross-reference broken across
# lines ("... presented in sub-article" / "7.2 below, ...") is not a new section.
REFERENCE_BEFORE = re.compile(r"(?i)(\bsub-?\s?articles?|\barticles?|\bparagraphs?|\d\s*,\s*(and|or)?|\d\s+(and|or|to))\s*$")
REFERENCE_AFTER = re.compile(r"^[.)]?\s*(of this|of the|of article|above|below|herein|hereunder|,)")
# A list item at the start of a line: "a.", "a)", "(a)", "iv.", "A.", "1.", "2)". These are
# the cut points for a long section that has no deeper numbered sections.
LIST_ITEM = re.compile(r"^\s*(?:\*\*\s*)?(?:\(?[a-zA-Z]\)|[a-zA-Z]\.|\(?[ivxIVX]{1,5}\)|[ivxIVX]{1,5}\.|\d{1,2}[.)])\s")

NUMBER_WORDS = {w: i for i, w in enumerate(
    "one two three four five six seven eight nine ten".split(), start=1)}
ROMAN = {r: i for i, r in enumerate("i ii iii iv v vi vii viii ix x".split(), start=1)}
ANNEX_LETTER = {"annex": "A", "appendix": "A", "schedule": "S", "form": "F"}


def source_text(directive):
    """The extracted text of one directive: data/text/FXD-01-2024.md for FXD/01/2024."""
    return (TEXT / f"{directive.replace('/', '-')}.md").read_text(encoding="utf-8")


def plain(line):
    """Drop the extracted text's markdown markup (bold, heading marks, italics); keep the words."""
    line = re.sub(r"^\s*#+\s*", "", line.replace("**", ""))
    line = re.sub(r"(?<![\w_])_([^_\s](?:[^_]*[^_\s])?)_(?![\w_])", r"\1", line)  # _italic_
    return line.strip()


def words(lines):
    """Word count of (page, line) pairs, after markup is removed."""
    return sum(len(plain(line).split()) for _, line in lines)


def is_bold_only(line):
    s = re.sub(r"^\s*#+\s*", "", line).strip()
    return s.startswith("**") and s.endswith("**") and len(s) > 4


@dataclass
class Block:
    """A run of source lines with one heading: an article, an annex form, a preamble..."""
    kind: str      # "preamble", "article", "part" (text under a PART heading) or "form"
    label: str     # "22", "A2:1", "preamble", "part5", "F2"
    number: str    # the number printed in the directive ("22", "1" in an annex), or ""
    heading: str
    annex: str = None
    lines: list = field(default_factory=list)  # (page, raw line)


# ---------- step 1: clean lines -------------------------------------------------------

def page_lines(markdown):
    """(page, raw line) for every line of text, minus page markers and printed page numbers."""
    pages, current, page = [], None, 0
    for line in markdown.splitlines():
        if PAGE_START.match(line):
            page += 1
            current = []
            pages.append(current)
        elif PAGE_END.match(line):
            current = None
        elif current is not None:
            current.append(line)
        # lines outside a page (the title line at the top) are dropped
    out = []
    for page, lines in enumerate(pages, start=1):
        filled = [i for i, line in enumerate(lines) if line.strip()]
        if filled and PAGE_NUMBER.match(lines[filled[-1]]):
            lines = lines[:filled[-1]]  # the printed page number at the foot of the page
        out += [(page, line) for line in lines]
    return out


# ---------- step 2: lines -> blocks (preamble, articles, parts, annexes) -------------

def annex_label(kind, rest, count):
    """Annex One / Annex 1 / ANNEX I -> A1; Schedule II -> S2; Form-BSD2 -> F2."""
    letter = ANNEX_LETTER[kind.lower()]
    rest = rest.replace("*", " ")
    token = (re.findall(r"[A-Za-z0-9]+", rest) or [""])[0].lower()
    if kind.lower() == "form":
        digits = re.search(r"\d+", rest)
        number = int(digits.group()) if digits else None
    elif token.isdigit():
        number = int(token)
    else:
        number = NUMBER_WORDS.get(token) or ROMAN.get(token)
    return f"{letter}{number or count + 1}"


def article_heading(line):
    m = ARTICLE.match(line)
    if not m:
        return None
    number = int(m.group("n1") or m.group("n2") or m.group("n3"))
    title = (m.group("t1") or m.group("t2") or m.group("t3")).strip(" :")
    return number, title


def blocks(lines):
    """Group the lines into blocks. Headings become fields; every other line is kept."""
    out = []
    block = Block("preamble", "preamble", "", "Preamble")
    annex = None            # {"label", "title", "form"} once inside an annex
    annexes = 0             # annexes seen so far (to number an annex with no number)
    last_number = 0         # last article number (restarts at 0 in each annex)
    seen_article = False
    i = 0
    while i < len(lines):
        page, line = lines[i]
        text = plain(line)
        m = ANNEX.match(line)
        if m:
            label = annex_label(m.group("kind"), m.group("rest"), annexes)
            if annex is None or label != annex["label"]:  # not "Annex 1 (Cont.)"
                # the annex title: this line and the bold, un-numbered lines under it
                title_lines = [lines[i]]
                j = i + 1
                while j < len(lines) and (not lines[j][1].strip() or
                                          (is_bold_only(lines[j][1]) and not re.match(r"^\W*\d", lines[j][1]))):
                    title_lines.append(lines[j])
                    j += 1
                block_text = [plain(l) for _, l in title_lines if plain(l)]
                form = bool(FORM_TITLE.search(" ".join(block_text)))
                # its name: the annex line and the first title line that is not a blank to
                # fill in ("Name of Bank: ____"), e.g. "ANNEX 1 Monthly Return on Large Exposures"
                title = " ".join(block_text[:1] + [t for t in block_text[1:] if not FILL_IN.search(t)][:1])
                out.append(block)
                annexes += 1
                annex, last_number = {"label": label, "title": title, "form": form}, 0
                if form:  # a blank form: keep every line, title included, split by page later
                    block = Block("form", label, "", title, title, list(title_lines))
                else:     # a rule annex: its title is a heading; text before article 1 is kept
                    block = Block("article", f"{label}:0", "0", title, title)
                i = j
                continue
        if annex and annex["form"]:
            block.lines.append((page, line))
            i += 1
            continue
        if ANNEXES_DIVIDER.match(text):  # the "ANNEXES" divider page: layout, dropped
            i += 1
            continue
        if seen_article and PART.match(text):
            out.append(block)
            n = PART.match(text).group(1).lower()
            block = Block("part", f"part{NUMBER_WORDS[n]}", "", text, annex and annex["title"])
            i += 1
            continue
        heading = article_heading(line)
        if heading and last_number <= heading[0] <= last_number + MAX_ARTICLE_JUMP:
            number, title = heading
            num = f"{number}b" if number == last_number else str(number)
            last_number, seen_article = number, True
            i += 1
            # a bold, un-numbered line right after the heading is the heading's next line
            while i < len(lines):
                nxt = lines[i][1]
                if not nxt.strip():
                    i += 1
                    continue
                if is_bold_only(nxt) and not re.match(r"^\W*\d", nxt) and not ANNEX.match(nxt):
                    title = f"{title} {plain(nxt)}".strip(" :")
                    i += 1
                    continue
                break
            out.append(block)
            label = f"{annex['label']}:{num}" if annex else num
            block = Block("article", label, str(number), title, annex and annex["title"])
            continue
        block.lines.append((page, line))
        i += 1
    out.append(block)
    return out


# ---------- step 3: an article -> sections -> documents ------------------------------

def child_pattern(parent, style):
    if style == ")":  # FIS/03/2020: "1)", "2)" under an article
        return re.compile(r"^\s*(?:#+\s*)?(?:\*\*\s*)?(\d{1,2})\)")
    return re.compile(rf"^\s*(?:#+\s*)?(?:\*\*\s*)?{re.escape(parent)}\.(\d{{1,2}})(?!\d)(?!\.\d)")


def split_numbered(lines, parent):
    """Split lines at the numbered children of `parent` ("22" -> 22.1, 22.2, ...).

    Returns (lead-in lines, [(child number, lines), ...]). Child numbers must go up.
    """
    styles = [None] if "." in parent else [None, ")"]
    for style in styles:
        pattern = child_pattern(parent, style)
        intro, children, last, previous = [], [], 0, ""
        for page, line in lines:
            m = pattern.match(line)
            if m:
                n = int(m.group(1))
                after = plain(line)[len(plain(m.group(0))):]
                cross_reference = REFERENCE_BEFORE.search(previous) or REFERENCE_AFTER.match(after)
                if n > last and not cross_reference:
                    children.append((f"{parent}.{n}", [(page, line)]))
                    last = n
                    previous = plain(line)
                    continue
            (children[-1][1] if children else intro).append((page, line))
            if plain(line):
                previous = plain(line)
        if children:
            return intro, children
    return lines, []


@dataclass
class Piece:
    first: str
    last: str
    lines: list

    @property
    def label(self):
        return self.first if self.first == self.last else f"{self.first}-{self.last}"


def pack(pieces):
    """Group consecutive pieces into the fewest documents of at most MAX_WORDS words,
    of roughly equal length (so there is no 10-word leftover at the end).

    A piece cut at list items ("1.6#2") is never grouped with another section.
    """
    total = sum(words(p.lines) for p in pieces)
    target = total / max(1, math.ceil(total / MAX_WORDS))  # e.g. 450 words -> 3 x 150
    out, done = [], 0  # done = words already placed
    for p in pieces:
        n = words(p.lines)
        fits = out and words(out[-1].lines) + n <= MAX_WORDS
        before_cut = done + n / 2 <= target * len(out)  # p's middle is before the next cut
        if fits and before_cut and "#" not in out[-1].label + p.label:
            out[-1] = Piece(out[-1].first, p.last, out[-1].lines + p.lines)
        else:
            out.append(p)
        done += n
    return out


def split_long(number, lines):
    """A section over MAX_WORDS is split at its next numbering level, then re-grouped.

    12.3 -> 12.3.1, 12.3.2, ... The section's opening lines (its title, a lead-in) stay
    with the first sub-section. With no deeper numbering, it is cut at its list items.
    """
    if words(lines) <= MAX_WORDS:
        return [Piece(number, number, lines)]
    intro, children = split_numbered(lines, number)
    if not children:
        return split_items(number, lines)
    pieces = []
    for k, (child, child_lines) in enumerate(children):
        parts = split_long(child, intro + child_lines if k == 0 else child_lines)
        if k == 0 and words(intro):
            parts[0] = Piece(number, parts[0].last, parts[0].lines)
        pieces += parts
    return pack(pieces)


def split_items(number, lines):
    """Last resort for a long section with no numbered sub-sections: cut it at its list
    items ("a.", "i.", "1."), re-group up to MAX_WORDS, and label the parts 1.6#1, 1.6#2.
    (List letters restart inside a section, so they cannot be used in an id.)"""
    units = [[]]
    for page, line in lines:
        if LIST_ITEM.match(line) and words(units[-1]):
            units.append([])
        units[-1].append((page, line))
    parts = pack([Piece(number, number, u) for u in units])
    if len(parts) == 1:
        return parts  # nothing to cut at: kept whole, however long
    return [Piece(f"{number}#{k}", f"{number}#{k}", p.lines) for k, p in enumerate(parts, start=1)]


def article_pieces(block):
    own = block.label.split(":")[-1]  # "9b" for a repeated number, else the number
    intro, sections = split_numbered(block.lines, block.number)
    if not sections:
        return split_long(own, block.lines)
    if DEFINITIONS.search(block.heading):
        pieces = [Piece(own, own, intro)] if words(intro) else []
        for number, lines in sections:
            pieces += split_long(number, lines)
        return pack(pieces)
    pieces = []
    for k, (number, lines) in enumerate(sections):
        parts = split_long(number, lines)
        if k == 0 and words(intro):
            if words(intro) + words(parts[0].lines) <= MAX_WORDS:
                parts[0] = Piece(parts[0].first, parts[0].last, intro + parts[0].lines)
            else:
                pieces.append(Piece(own, own, intro))
        pieces += parts
    return pieces


def by_page(lines):
    """One piece per PDF page that has text, labelled p1, p2, ... in page order."""
    pages = {}
    for page, line in lines:
        pages.setdefault(page, []).append((page, line))
    filled = [p for p in pages.values() if words(p)]
    return [Piece(f"p{k}", f"p{k}", p) for k, p in enumerate(filled, start=1)]


def to_text(lines):
    return re.sub(r"\n{3,}", "\n\n", "\n".join(plain(line) for _, line in lines)).strip()


def split_directive(markdown, directive, title):
    docs = []
    for block in blocks(page_lines(markdown)):
        if block.kind == "article":
            pieces = article_pieces(block)
        elif block.kind == "part":
            pieces = [Piece(block.label, block.label, block.lines)]
        else:  # preamble, form: no numbering, one document per PDF page
            pieces = by_page(block.lines)
        prefix = block.label.split(":")[0] + ":" if ":" in block.label else ""
        for p in pieces:
            text = to_text(p.lines)
            if not text:
                continue
            if block.kind == "article":
                where = prefix + p.label
                article, section = block.label, p.label
            elif block.kind == "part":
                where = article = section = block.label
            else:
                where = f"{block.label}:{p.label}"
                article, section = block.label, p.label
            first_line = re.sub(r"^[\d.)\s]+", "", text.split("\n")[0])
            docs.append({
                "id": f"{directive}:{where}", "directive": directive, "directive_title": title,
                "article": article, "section": section, "heading": block.heading,
                "annex": block.annex,
                "boilerplate": block.kind in ("preamble", "form") or bool(
                    BOILERPLATE.match(block.heading) or BOILERPLATE.match(first_line)),
                "text": text,
            })
    return docs


# ---------- run ----------------------------------------------------------------------

def summary(docs, rows):
    print(f"\n{'directive':16} {'docs':>5} {'boilerplate':>12}")
    for r in rows:
        mine = [d for d in docs if d["directive"] == r["directive"]]
        print(f"{r['directive']:16} {len(mine):5} {sum(d['boilerplate'] for d in mine):12}")
    n = [len(d["text"].split()) for d in docs]
    q = statistics.quantiles(n, n=4)
    print(f"{'total':16} {len(docs):5} {sum(d['boilerplate'] for d in docs):12}"
          f"  ({sum(d['boilerplate'] for d in docs) / len(docs):.0%} boilerplate)")
    print(f"\nwords per document: min {min(n)}, quartiles {q[0]:.0f} / {q[1]:.0f} / {q[2]:.0f}, max {max(n)}")
    for lo, hi in [(1, 20), (21, 50), (51, 100), (101, 200), (201, 300), (301, 10**6)]:
        k = sum(lo <= x <= hi for x in n)
        print(f"  {lo:>4}-{hi if hi < 10**6 else '':<4} words: {k:4} docs ({k / len(n):.0%})")


def main():
    rows = list(csv.DictReader(open(SOURCES)))
    docs = []
    for r in rows:
        docs += split_directive(source_text(r["directive"]), r["directive"], r["title"])
    ids = [d["id"] for d in docs]
    assert len(ids) == len(set(ids)), "duplicate document ids"
    assert all(d["text"].strip() for d in docs), "empty document"
    with open(ARTICLES, "w", encoding="utf-8") as f:
        f.writelines(json.dumps(d, ensure_ascii=False) + "\n" for d in docs)
    summary(docs, rows)
    print(f"\nwrote {len(docs)} documents to {ARTICLES.relative_to(ROOT)}")


if __name__ == "__main__":
    main()
