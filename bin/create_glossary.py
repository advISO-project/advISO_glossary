"""Build docs/pages/glossary.md from resources/iso_terms.xlsx.

Each term becomes a collapsible entry with a one-line summary, the laboratory
(ISO) meaning and the bioinformatics translation side by side, an optional
"Common confusion" note, ontology badges and a copy-link button. The page has
full-text search with a result count and an A-Z bar. Styling and behaviour
live in docs/_static/glossary.css and docs/_static/glossary.js.
"""
import html
import re
import sys

import pandas as pd

input_excel = "resources/iso_terms.xlsx"
output_md = "docs/pages/glossary.md"
issues_url = "https://github.com/advISO-project/advISO_glossary/issues/new/choose"

# Ontology prefix -> sphinx-design badge colour
ontology_colors = {
    "mesh": "primary",
    "NCIT": "danger",
    "OBI": "success",
    "SIO": "warning",
    "OBCS": "info",
    "default": "secondary",
}

# Bioinformatics translations that mean "the ISO definition applies as written"
SAME_MEANING = {"as above", "same as above", "as above."}


def make_anchor(term):
    """MyST label for a term (kept unchanged so existing {ref} links still work)."""
    return re.sub(r"[^a-z0-9_]", "", term.lower().replace(" ", "_"))


def html_id(anchor):
    """The fragment Sphinx uses when linking to the label (a raw HTML block
    gets no id of its own, so the entry carries it)."""
    return anchor


def clean(value):
    value = "" if value is None else str(value).strip()
    return "" if value.lower() == "nan" else value


def esc(text):
    return html.escape(text, quote=True)


def paras(text):
    """Plain text with blank lines -> <p> blocks; single newlines -> <br>."""
    blocks = [b.strip() for b in re.split(r"\n\s*\n", text) if b.strip()]
    return "".join(f"<p>{esc(b).replace(chr(10), '<br>')}</p>" for b in blocks)


def summary_line(definition, limit=150):
    first = re.split(r"(?<=[.!?])\s", definition.strip(), maxsplit=1)[0]
    if len(first) > limit:
        first = first[:limit].rsplit(" ", 1)[0].rstrip(",;:") + "…"
    return first


def example_html(text):
    if not text:
        return ""
    return f'<div class="gl-example"><span class="gl-label">Example</span><p>“{esc(text)}”</p></div>'


# Terms on the "Draft terms" sheet are included and marked "Draft for review".
# Pass --no-drafts to build the glossary from Sheet1 only.
include_drafts = "--no-drafts" not in sys.argv

df = pd.read_excel(input_excel, sheet_name="Sheet1")
rows = []
for _, row in df.iterrows():
    term = clean(row.get("Term"))
    if term:
        row["_draft"] = False
        rows.append((term, row))
if include_drafts:
    for _, row in pd.read_excel(input_excel, sheet_name="Draft terms").iterrows():
        term = clean(row.get("Term"))
        if term:
            row["_draft"] = True
            rows.append((term, row))
rows.sort(key=lambda r: r[0].lower())

with open(output_md, "w") as f:
    f.write("(glossary)=\n\n")
    f.write("# Glossary of ISO terms\n\n")
    # Key numbers, counted from the spreadsheet so they stay correct
    # Drafts are counted in, since they are reviewed before each release
    tiles = [(len(rows), "ISO 15189 terms, each translated for bioinformatics"),
             (3, "download formats: PDF, Excel and CSV")]
    stats_html = ("<div class=\"{cls}\">"
                  + "".join(f"\n  <div><b>{n}</b><span>{d}</span></div>" for n, d in tiles)
                  + "\n</div>")
    f.write("```{raw} html\n" + stats_html.format(cls="adv-stats") + "\n```\n\n")
    f.write(
        "Each entry gives the meaning of the term in an ISO 15189 laboratory alongside "
        "what it means for bioinformatics. The examples are drawn from "
        "{ref}`Pathogen Exemplar <case-study>`, the fictional worked example used across the "
        "advISO Guide Series.\n\n"
    )
    f.write(
        "Entries marked <span class='gl-badge gl-badge-ws'>Pilot Site Workshop</span> include definitions contributed by "
        "participants at the advISO October 2026 Pilot Site Workshop.\n\n"
    )
    # Draft entries keep their "Draft for review" pill for the team's own review,
    # so the page does not explain the pill to readers

    # Search box, result count and A-Z bar
    letters = sorted({t[0].upper() for t, _ in rows})
    az = "".join(
        f'<a href="#gl-letter-{l}" data-letter="{l}">{l}</a>' if l in letters
        else f'<span class="gl-az-off">{l}</span>'
        for l in "ABCDEFGHIJKLMNOPQRSTUVWXYZ"
    )
    f.write("```{raw} html\n")
    f.write(
        '<div class="gl-downloads"><span>Download the glossary:</span>'
        '<a href="../_static/downloads/advISO_Glossary_of_Terms.pdf" download>PDF</a>'
        '<a href="../_static/downloads/advISO_Glossary_of_Terms.xlsx" download>Excel</a>'
        '<a href="../_static/downloads/advISO_Glossary_of_Terms.csv" download>CSV</a></div>\n'
        '<div class="gl-toolbar">\n'
        '  <div class="gl-search">\n'
        '    <input type="search" id="glossarySearch" placeholder="Search terms, definitions and examples…" aria-label="Search the glossary">\n'
        '    <button type="button" id="glossaryClear" aria-label="Clear search" hidden>Clear</button>\n'
        "  </div>\n"
        f'  <nav class="gl-az" aria-label="Jump to letter">{az}</nav>\n'
        f'  <p class="gl-count" id="glossaryCount" aria-live="polite">{len(rows)} terms</p>\n'
        "</div>\n"
        '<p class="gl-empty" id="glossaryEmpty" hidden>No terms match your search. '
        f'<a href="{issues_url}">Suggest a new term</a>.</p>\n'
    )
    f.write("```\n\n")

    current = None
    for term, row in rows:
        letter = term[0].upper()
        if letter != current:
            if current is not None:
                f.write("```{raw} html\n</section>\n```\n\n")
            f.write("```{raw} html\n")
            f.write(f'<section class="gl-group" data-letter="{letter}"><h2 class="gl-letter" id="gl-letter-{letter}">{letter}</h2>\n')
            f.write("```\n\n")
            current = letter

        anchor = make_anchor(term)
        hid = html_id(anchor)
        definition = clean(row.get("Definition"))
        example = clean(row.get("Example usage"))
        bio_def = clean(row.get("Bioinformatics translation"))
        bio_example = clean(row.get("Bioinformatics example sentence"))
        confusion = clean(row.get("Common Confusion/ Motivation"))
        ontology_refs = clean(row.get("Ontological reference(s)"))
        ontology_links = clean(row.get("Link to reference"))
        source = clean(row.get("Source"))

        same = bio_def.lower() in SAME_MEANING
        search_text = " ".join(
            x for x in [term, definition, example, "" if same else bio_def, bio_example, confusion, source, "draft for review" if row.get("_draft") else ""] if x
        ).lower()

        badges = []
        if row.get("_draft"):
            badges.append('<span class="gl-badge gl-badge-draft">Draft for review</span>')
        if same:
            badges.append('<span class="gl-badge gl-badge-same" title="The ISO definition applies to bioinformatics as written">Same meaning in bioinformatics</span>')
        if source:
            badges.append('<span class="gl-badge gl-badge-ws">Pilot Site Workshop</span>')

        # Laboratory column
        lab = (
            '<div class="gl-col gl-col-lab"><h3 class="gl-col-title">In the laboratory (ISO)</h3>'
            f"{paras(definition)}{example_html(example)}</div>"
        )

        # Bioinformatics column
        if same:
            bio_body = '<p class="gl-same">The laboratory definition applies to bioinformatics as written.</p>'
        elif bio_def:
            bio_body = paras(bio_def)
        else:
            bio_body = (
                '<p class="gl-missing">No bioinformatics translation yet. '
                f'<a href="{issues_url}">Suggest one</a>.</p>'
            )
        bio = (
            '<div class="gl-col gl-col-bio"><h3 class="gl-col-title">In bioinformatics</h3>'
            f"{bio_body}{example_html(bio_example)}</div>"
        )

        extra = ""
        if confusion:
            extra += (
                '<div class="gl-confusion"><span class="gl-label">Common confusion</span>'
                f"{paras(confusion)}</div>"
            )
        if source:
            extra += f'<p class="gl-source">{esc(source)}</p>'

        refs_html = ""
        if ontology_refs and ontology_links:
            ref_items = [r.strip() for r in ontology_refs.split("|")]
            link_items = [l.strip() for l in ontology_links.split("|")]
            if len(ref_items) == len(link_items) and all(ref_items) and all(link_items):
                links = []
                for ref, link in zip(ref_items, link_items):
                    if "[" in ref and "]" in ref:
                        label = ref.split("[")[0].strip()
                        ont_def = ref.split("[")[1].strip(" ]")
                        prefix = label.split(":")[0].strip()
                        color = ontology_colors.get(prefix, ontology_colors["default"])
                        links.append(
                            f'<a class="sd-badge sd-bg-{color} sd-text-white" href="{esc(link)}" title="{esc(ont_def)}">{esc(label)}</a>'
                        )
                if links:
                    refs_html = '<div class="gl-refs"><span class="gl-label">Ontology</span>' + " ".join(links) + "</div>"

        footer = (
            f'<div class="gl-entry-foot">{refs_html}'
            f'<button type="button" class="gl-copy" data-target="{hid}" title="Copy a link to this term">Copy link</button></div>'
        )

        f.write(f"({anchor})=\n\n")
        f.write("```{raw} html\n")
        f.write(
            f'<details class="gl-entry" id="{hid}" data-id="{hid}" data-search="{esc(search_text)}">'
            f'<summary><span class="gl-term">{esc(term)}</span>'
            f'<span class="gl-badges">{"".join(badges)}</span>'
            f'<span class="gl-summary">{esc(summary_line(definition))}</span></summary>'
            f'<div class="gl-body"><div class="gl-cols">{lab}{bio}</div>{extra}{footer}</div>'
            "</details>\n"
        )
        f.write("```\n\n")

    if current is not None:
        f.write("```{raw} html\n</section>\n```\n")


# Keep the same key numbers on the landing page (docs/intro.md) in step
intro_md = "docs/intro.md"
with open(intro_md) as f:
    intro = f.read()
new_intro = re.sub(r'<div class="gh-stats">.*?\n</div>', lambda m: stats_html.format(cls="gh-stats"), intro, count=1, flags=re.S)
if new_intro != intro:
    with open(intro_md, "w") as f:
        f.write(new_intro)
