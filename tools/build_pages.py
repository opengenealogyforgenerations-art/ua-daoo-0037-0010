"""Generate the static archive catalog and a case 40 transcription page."""

import csv
from html import escape
from pathlib import Path
from urllib.parse import urlsplit


ROOT = Path(__file__).resolve().parents[1]
DOCS = ROOT / "docs"
CASE = "0037_10_0040_DAOO"
CASE_PAGE = "case-0040.html"
RECORDS = f"records/{CASE.removesuffix('_DAOO')}"
BIRTHS = f"{RECORDS}/births.csv"
STRUCTURE = f"{RECORDS}/structure.csv"
REVIEW = {
    "pending": "Visual review pending",
    "ai_reviewed": "Reviewed by AI",
    "needs_review": "Unresolved readings",
    "human_verified": "Human verified",
}

STYLE = """
:root { color-scheme: light; font-family: system-ui, sans-serif; color: #24231f; background: #f7f5ee }
body { margin: 0 auto; max-width: 76rem; padding: 2rem clamp(1rem, 4vw, 3rem); line-height: 1.55 }
header { border-bottom: 1px solid #c9c4b5; margin-bottom: 1.5rem }
h1, h2 { font-family: Georgia, serif; line-height: 1.15 }
h1 { font-size: clamp(2rem, 5vw, 3.5rem) }
a { color: #1a5760; text-underline-offset: .15em }
a:focus-visible, .table:focus-visible { outline: 2px solid #1a5760; outline-offset: 3px }
.table { overflow-x: auto }
table { border-collapse: collapse; width: 100%; background: #fffdf7 }
th, td { padding: .65rem; border-bottom: 1px solid #d5d0c3; text-align: left; vertical-align: top }
thead { background: #ece7d9 }
td { white-space: pre-wrap }
caption { text-align: left; font-weight: bold; margin-bottom: .5rem }
"""


def read_csv(relative_path):
    with (ROOT / relative_path).open(encoding="utf-8", newline="") as stream:
        return list(csv.DictReader(stream))


def page(title, description, body):
    return f"""<!doctype html>
<html lang="en">
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<meta name="description" content="{escape(description)}">
<title>{escape(title)}</title>
<style>{STYLE}</style>
{body}
</html>
"""


def table(caption, headings, rows):
    headers = "".join(f'<th scope="col">{escape(heading)}</th>' for heading in headings)
    return (
        f'<div class="table" tabindex="0" role="region" aria-label="{escape(caption)}">'
        f'<table><caption>{escape(caption)}</caption><thead><tr>{headers}</tr></thead>'
        f'<tbody>{"".join(rows)}</tbody></table></div>'
    )


def text_row(values, record_id=None):
    anchor = f' id="{escape(record_id)}"' if record_id else ""
    return f"<tr{anchor}>" + "".join(f"<td>{escape(value)}</td>" for value in values) + "</tr>"


def archive_link(url):
    parsed = urlsplit(url)
    if parsed.scheme != "https" or parsed.hostname != "archive.od.gov.ua":
        raise ValueError(f"Unexpected archive URL: {url}")
    return f'<a href="{escape(url)}">DAOO digitization list</a>'


def main():
    sources = read_csv("sources.csv")
    progress = read_csv(f"progress/{CASE}.csv")
    source = next(item for item in sources if item["delo"] == "40")
    events = [row for row in read_csv(BIRTHS) if row["source_id"] == source["source_id"]]
    structural = [row for row in read_csv(STRUCTURE) if row["source_id"] == source["source_id"]]
    frames = {int(row["frame"]) for row in progress if row["source_id"] == source["source_id"]}
    coverage = f"Frames {min(frames)}–{max(frames)} ({len(frames)} cataloged), {len(events)} birth and baptism entries."
    catalog_rows = []
    for item in sources:
        available = item["source_id"] == source["source_id"]
        case = f'Case {escape(item["delo"])}'
        label = f'<a href="{CASE_PAGE}">{case}</a>' if available else case
        detail = coverage if available else "Source registered"
        catalog_rows.append(
            f'<tr><th scope="row">{label}</th><td>{escape(item["frames_count"])}</td>'
            f'<td>{escape(detail)}</td><td>{archive_link(item["source_url"])}</td></tr>'
        )

    catalog = table("Registered sources", ("Case", "DjVu frames", "Coverage", "Archive reference"), catalog_rows)
    index = f"""<header><p>Open Genealogy for Generations</p>
<h1>State Archives of Odesa Region</h1>
<p>Fond 37 · Inventory 10 · Metrical books</p></header>
<main>{catalog}</main>"""
    fields = (
        "frame", "archival_leaf", "record_number", "sex", "child_name", "birth_date",
        "baptism_date", "parents_and_religion", "godparents", "officiant", "transcription", "notes",
    )
    headings = (
        "Frame", "Leaf", "No.", "Sex", "Child", "Birth", "Baptism", "Parents and denomination",
        "Godparents", "Officiant", "Transcription", "Notes", "Review",
    )
    event_table = table("Births and baptisms", headings, (
        text_row([*(row[field] for field in fields), REVIEW[row["review_status"]]], row["record_id"])
        for row in events
    ))
    structure_table = table(
        "Headings, annotations and totals",
        ("Frame", "Leaf", "Section", "Transcription", "Notes", "Review"),
        (text_row([
            row["frame"], row["archival_leaf"], row["frame_section"], row["transcription"],
            row["notes"], REVIEW[row["review_status"]],
        ], row["record_id"]) for row in structural),
    )
    case_body = f"""<header><nav><a href="index.html">Archive catalog</a></nav>
<h1>Case 40 · Metrical book, {escape(source["year_from"])}</h1>
<p>State Archives of Odesa Region · Fond 37 · Inventory 10 · Case 40</p></header>
<main><p>{escape(coverage)} Dates use the source calendar. The review column identifies
unresolved readings and entries awaiting visual review.</p>
<p>{archive_link(source["source_url"])} · <a href="case-0040.csv" download>Download births and baptisms CSV</a> ·
<a href="case-0040-structure.csv" download>Download headings, annotations and totals CSV</a></p>
{event_table}
{structure_table}</main>"""
    DOCS.mkdir(exist_ok=True)
    (DOCS / "index.html").write_text(page("DAOO · Fond 37, inventory 10", "Catalog of selected metrical books.", index), encoding="utf-8")
    (DOCS / CASE_PAGE).write_text(page("DAOO · Case 40 · Metrical book", coverage, case_body), encoding="utf-8")
    (DOCS / "case-0040.csv").write_bytes((ROOT / BIRTHS).read_bytes())
    (DOCS / "case-0040-structure.csv").write_bytes((ROOT / STRUCTURE).read_bytes())
    (DOCS / ".nojekyll").touch()


if __name__ == "__main__":
    main()
