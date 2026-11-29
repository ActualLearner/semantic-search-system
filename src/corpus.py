"""Build data/articles.jsonl: split each directive into articles (run once).

    python -m src.corpus            (reads data/text/<directive>.md)

Source text: the text extracted from each NBE directive PDF, one markdown file per
directive in data/text/ (PDF links in data/sources.csv). Scanned PDFs keep
their OCR noise (letterheads, stray symbols): that mess is part of the real problem.

One document = one article ("**22.** **CASH LIMITS**"). Text before Article 1 becomes a
"Preamble" document. Annex sections restart their numbering, so they get ids like
"FXD/01/2024:A3.10" (third annex, section 10).

Article numbers must go up: a bold "1. Residents of Ethiopia" inside Article 14 is a list
item, not a new article. A repeated number (an OCR slip, e.g. two "9."s) becomes "9b".
"""
import csv
import json
import re

from src.dataset import ARTICLES, ROOT

SOURCES = ROOT / "data" / "sources.csv"
TEXT = ROOT / "data" / "text"

# An article heading is a number and a title on their own line, with bold markup on the
# number or the title. Plain "1. Application letter;" list items are not bold, so they
# stay inside their article.
HEADING = re.compile(
    r"^\s*(?:\*\*\s*(?P<n1>\d{1,2})\.?\s*\*\*\s*\*\*(?P<t1>[^*]{2,90})\*\*"
    r"|\*\*\s*(?P<n2>\d{1,2})\.\s+(?P<t2>[^*]{2,90})\*\*"
    r"|(?P<n3>\d{1,2})\.\s+\*\*(?P<t3>[^*]{2,90})\*\*)\s*:?\s*$"
)
ANNEX = re.compile(r"(?i)^\s*\*\*\s*(annex|appendix|schedule)\b")  # bold, starts the line
PAGE_MARKER = re.compile(r"^(## Page \d+|--- end of page=\d+ ---)\s*$")
PART = re.compile(r"(?i)^\W*part\s+(one|two|three|four|five|six|seven|eight)\b")


def source_text(directive):
    """The extracted text of one directive: data/text/FXD-01-2024.md for FXD/01/2024."""
    return (TEXT / f"{directive.replace('/', '-')}.md").read_text(encoding="utf-8")


def plain(line):
    """Drop the extracted text's markdown markup (bold, heading marks); keep the words."""
    return re.sub(r"^#+\s*", "", line.replace("**", "")).strip()


def split_articles(markdown, directive, title):
    articles, annex, last_number = [], None, 0
    current = {"label": "0", "heading": "Preamble", "lines": []}

    def close():
        body = re.sub(r"\n{3,}", "\n\n", "\n".join(current["lines"])).strip()
        if body:
            label = f"A{annex}.{current['label']}" if current.get("annex") else current["label"]
            articles.append({
                "id": f"{directive}:{label}", "directive": directive, "directive_title": title,
                "article": label, "heading": current["heading"],
                "text": f"{current['heading']}\n{body}",
            })

    for line in markdown.splitlines():
        if PAGE_MARKER.match(line) or PART.match(plain(line)):
            continue  # page breaks and PART titles are layout, not article content
        if ANNEX.match(line):
            close()
            annex, last_number = (annex or 0) + 1, 0  # annex sections restart at 1
            current = {"label": "0", "heading": plain(line), "lines": [], "annex": True}
            continue
        m = HEADING.match(line)
        number = int(m.group("n1") or m.group("n2") or m.group("n3")) if m else 0
        if m and number >= last_number:
            label = f"{number}b" if number == last_number else str(number)
            last_number = number
            heading = (m.group("t1") or m.group("t2") or m.group("t3")).strip(" :")
            close()
            current = {"label": label, "heading": heading, "lines": [], "annex": annex is not None}
            continue
        current["lines"].append(plain(line))
    close()
    return articles


def main():
    rows = list(csv.DictReader(open(SOURCES)))
    articles = []
    for r in rows:
        markdown = source_text(r["directive"])
        found = split_articles(markdown, r["directive"], r["title"])
        articles += found
        words = [len(a["text"].split()) for a in found]
        print(f"{r['directive']:16} {len(found):3} articles, median {sorted(words)[len(words)//2]} words, "
              f"max {max(words)}")
    ids = [a["id"] for a in articles]
    assert len(ids) == len(set(ids)), "duplicate article ids"
    with open(ARTICLES, "w", encoding="utf-8") as f:
        f.writelines(json.dumps(a, ensure_ascii=False) + "\n" for a in articles)
    print(f"wrote {len(articles)} articles to {ARTICLES.relative_to(ROOT)}")


if __name__ == "__main__":
    main()
