"""Generate pages/contributors.md from contributors.yml.

Each person may have an optional `organisation`, shown on their card.

Each person is listed once, with role labels (Author, Maintainer, Contributor)
merged from the authors, maintainers and contributors lists. The GitHub
organisation that owns the repository is shown as a line of text rather than
as a person.
"""

import os
from html import escape
from pathlib import Path

import yaml

ROLES = [
    ("authors", "Author", "#E5F1F8", "#0B5F8E"),
    ("maintainers", "Maintainer", "#E7F4EC", "#1F6743"),
    ("contributors", "Contributor", "#F1F2F4", "#555D6A"),
]

CSS = """
<style>
.ct-grid { display:grid; grid-template-columns:1fr 1fr; gap:8px; margin:12px 0 8px; }
.rst-content a.ct-card, a.ct-card { display:flex; align-items:center; gap:12px; padding:10px 12px; border:1px solid #E1E4E8; border-radius:10px; background:#fff; color:inherit !important; text-decoration:none !important; }
a.ct-card:hover { border-color:#2980B9; }
.rst-content .ct-card img, .ct-card img { width:44px; height:44px; border-radius:50%; box-shadow:0 0 0 3px #fff, 0 0 0 4px #E1E4E8; margin:0; flex:0 0 44px; }
.ct-name { flex:1; min-width:0; }
.ct-name strong { display:block; color:#14171C; line-height:1.3; }
.ct-orgname { display:block; color:#404040; font-size:90%; line-height:1.3; }
.ct-gh { display:block; color:#6B7280; font-size:85%; }
.ct-chips { display:flex; gap:4px; flex-wrap:wrap; justify-content:flex-end; }
.ct-chip { font-size:11px; font-weight:700; padding:1px 8px; border-radius:10px; white-space:nowrap; }
.ct-org { color:#555D6A; font-size:95%; margin:10px 0 0 !important; }
.ct-ack { color:#404040; margin:14px 0 0 !important; }
.ct-help { margin:20px 0 24px; background:#ECF3F2; border-left:5px solid #5E8E8A; border-radius:8px; padding:14px 18px; }
.ct-help strong { display:block; color:#14171C; }
.ct-help p { margin:4px 0 8px !important; }
.ct-links { display:flex; gap:10px; flex-wrap:wrap; }
.ct-links span { color:#9AA0A8; }
@media (max-width:720px) { .ct-grid { grid-template-columns:1fr; } }
</style>
"""


def _people(config, org):
    """Merge the role lists into one ordered list of people with their roles."""
    people = {}
    for key, label, *_ in ROLES:
        for person in config.get(key) or []:
            gh = person["github"]
            if org and gh.lower() == org.lower():
                continue
            entry = people.setdefault(gh, {"name": person["name"], "github": gh, "roles": []})
            if person.get("organisation") and not entry.get("organisation"):
                entry["organisation"] = person["organisation"]
            if label not in entry["roles"]:
                entry["roles"].append(label)
    # "Contributor" is implied for authors and maintainers, so only show it on its own
    for entry in people.values():
        if len(entry["roles"]) > 1 and "Contributor" in entry["roles"]:
            entry["roles"].remove("Contributor")
    return list(people.values())


def _card(person):
    colours = {label: (bg, fg) for _, label, bg, fg in ROLES}
    gh = escape(person["github"])
    chips = "".join(
        f'<span class="ct-chip" style="background:{colours[r][0]};color:{colours[r][1]}">{r}</span>'
        for r in person["roles"]
    )
    return (
        f'  <a class="ct-card" href="https://github.com/{gh}">'
        f'<img src="https://github.com/{gh}.png?size=88" alt="">'
        f'<span class="ct-name"><strong>{escape(person["name"])}</strong>'
        + (f'<span class="ct-orgname">{escape(person["organisation"])}</span>' if person.get("organisation") else "")
        + f'<span class="ct-gh">@{gh}</span></span>'
        f'<span class="ct-chips">{chips}</span></a>'
    )


def generate_contributors(github_repo):
    docs_dir = Path(os.path.dirname(__file__)).parent
    config_path = docs_dir / "contributors.yml"
    out_path = docs_dir / "pages" / "contributors.md"

    with open(config_path) as f:
        config = yaml.safe_load(f)

    repo = github_repo.rstrip("/")
    org = repo.split("/")[-2] if repo.count("/") >= 4 else None
    people = _people(config, org)

    sections = ["# Contributors\n"]
    if config.get("intro"):
        sections.append(config["intro"].strip() + "\n")

    html = ["```{raw} html", '<div class="ct-grid">']
    html += [_card(p) for p in people]
    html.append("</div>")
    for line in config.get("acknowledgements") or []:
        html.append(f'<p class="ct-ack">{escape(line.strip())}</p>')
    if org:
        html.append(
            f'<p class="ct-org">Maintained by the <a href="https://github.com/{escape(org)}">advISO Project</a> team on GitHub.</p>'
        )
    html.append(
        '<div class="ct-help"><strong>Want to contribute?</strong>'
        "<p>Spotted a mistake, or have a term you'd like to see added? We'd love your help. "
        "Every page has a link at the bottom to suggest an edit, and you can propose a new term through the issue form.</p>"
        f'<div class="ct-links"><a href="{repo}/issues/new/choose">Suggest a new term</a><span>&middot;</span><a href="{repo}/issues">Report an issue</a><span>&middot;</span>'
        f'<a href="{repo}">View on GitHub</a></div></div>'
    )
    html.append(CSS.strip())
    html.append("```")
    sections.append("\n".join(html) + "\n")

    with open(out_path, "w") as f:
        f.write("\n".join(sections))
