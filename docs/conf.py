# Configuration file for the Sphinx documentation builder.
import os
import sys
from datetime import date

#
# ============================================================================
# GUIDE SETTINGS — edit these to configure your guide
# ============================================================================

guide_name = 'advISO Glossary of Terms'
author = 'Cardiff University, Public Health Wales, Wellcome Sanger Institute & University of the Western Cape'
copyright = f'{date.today().year}, {author}'
release = '1.0.0'
version = '1.0.0'

under_development = False

guide_subtitle = 'Glossary of Terms'

# Series sidebar colour, shared by every advISO guide (do not change per guide)
sidebar_color = '#22324A'

# This guide's colour: a bright tone for the dark sidebar, logo and button,
# and a deeper tone for accents on the page.
guide_color = '#C592EA'
guide_color_deep = '#774E94'

github_repo = 'https://github.com/advISO-project/advISO_glossary'

html_logo = '_static/images/logo.png'


# ============================================================================
# Everything below here is Sphinx plumbing — you shouldn't need to change it.
# ============================================================================

project = guide_name

exclude_patterns = [
    '_build',
    '_scripts',
    '_includes',
    'intro.md',
    'toc.md',
]

# -- Extensions --------------------------------------------------------------

extensions = [
    'myst_parser',
    'sphinx.ext.duration',
    'sphinx.ext.doctest',
    'sphinx.ext.autodoc',
    'sphinx.ext.autosummary',
    'sphinx.ext.intersphinx',
    'sphinx.ext.ifconfig',
    'sphinx_design',
    'sphinx_tabs.tabs',
]

# -- MyST (Markdown) configuration ------------------------------------------

myst_enable_extensions = [
    'colon_fence',
    'substitution',
]

today_fmt = "%Y-%m-%d"

myst_substitutions = {
    'guide_name': guide_name,
    'guide_subtitle': guide_subtitle,
    'sidebar_color': sidebar_color,
    'guide_color': guide_color,
    'guide_color_deep': guide_color_deep,

    'release': release,
    'version': version,
    'github_repo': github_repo,
    'github_issues_link': f'[GitHub repository]({github_repo}/issues)',
    'today_date': date.today().strftime(today_fmt),
}

# -- Intersphinx -------------------------------------------------------------

intersphinx_mapping = {
    'python': ('https://docs.python.org/3/', None),
    'sphinx': ('https://www.sphinx-doc.org/en/master/', None),
}
intersphinx_disabled_domains = ['std']

# -- HTML output -------------------------------------------------------------

html_theme = 'sphinx_rtd_theme'

html_static_path = ['_static']
templates_path = ['_templates']

html_css_files = [
    'custom.css',
    'lightbox.css',
    'glossary.css',
]

html_js_files = [
    'lightbox.js',
    'glossary.js',
]

html_show_sphinx = False
html_context = {
    'guide_color': guide_color,
    'guide_color_deep': guide_color_deep,
    'github_repo': github_repo,
    'github_branch': 'main',
    'release_date_long': f"{date.today().day} {date.today():%B %Y}",
}

html_theme_options = {
    'logo_only': True,
    'display_version': False,
    'collapse_navigation': False,
    'navigation_depth': 3,
}

# -- EPUB output -------------------------------------------------------------

epub_show_urls = 'footnote'

# -- Build-time asset generation ---------------------------------------------

sys.path.insert(0, os.path.join(os.path.dirname(__file__), '_scripts'))
from generate_logo import generate_logo
from generate_buttons import generate_buttons
from generate_contributors import generate_contributors
generate_logo(guide_subtitle, guide_color)
generate_buttons(guide_subtitle, guide_color)
generate_contributors(github_repo)

_css_path = os.path.join(os.path.dirname(__file__), '_static', 'custom.css')
with open(_css_path, 'w') as _f:
    _f.write(f"""/* advISO series sidebar: shared navy, with this guide's colour as the accent */
.wy-nav-side {{ background: #1B2940; }}
.wy-side-nav-search {{ border-bottom: 4px solid {guide_color}; }}
.wy-side-nav-search input[type=text] {{ border-color: transparent; }}
.wy-menu-vertical a {{ color: #C9D4E2; }}
.wy-menu-vertical a:hover {{ background: #2C3E59; color: #fff; }}
.wy-menu-vertical li.current {{ background: #26385A; }}
.wy-menu-vertical li.current > a, .wy-menu-vertical li.toctree-l1.current > a {{ background: #2C3E59; color: #fff; border: none; border-left: 3px solid {guide_color}; font-weight: 700; }}
.wy-menu-vertical li.toctree-l2 a, .wy-menu-vertical li.current li a {{ color: #AEBBCC; background: transparent; border: none; }}
.wy-menu-vertical li.toctree-l2 a:hover {{ background: #2C3E59; color: #fff; }}
.wy-menu-vertical li.current li.current > a {{ color: #fff; font-weight: 700; }}
.wy-menu-vertical button.toctree-expand {{ color: #7F8DA3; }}
.wy-nav-top {{ background: {sidebar_color}; }}

.wy-side-nav-search,
.wy-nav-top {{
    background: {sidebar_color};
}}

.guide-button {{
  border-radius: 12px;
  box-shadow: 0 2px 6px rgba(0,0,0,.15);
  transition: transform .15s, box-shadow .15s;
}}
.guide-button:hover {{
  transform: translateY(-3px);
  box-shadow: 0 6px 14px rgba(0,0,0,.25);
}}

/* Figures: image and caption in one card, caption in a grey strip with a bold label */
.rst-content figure {{ border: 1px solid #E1E4E8; border-radius: 10px; overflow: hidden; background: #fff; margin: 1.2em auto 1.6em !important; }}
.rst-content figure > a, .rst-content figure > img {{ display: block; padding: 14px 14px 10px; }}
.rst-content figure img {{ display: block; margin: 0 auto !important; }}
.rst-content figure figcaption {{ background: #F3F5F7; border-top: 1px solid #E1E4E8; padding: 9px 14px; margin: 0 !important; text-align: left; font-style: normal; font-size: 14px; line-height: 1.5; color: #555D6A; }}
.rst-content figure figcaption p, .rst-content figure figcaption .caption-text {{ margin: 0 !important; font-size: inherit; line-height: inherit; font-style: normal; }}
.rst-content figure figcaption .caption-text > em:first-child {{ font-style: normal; font-weight: 700; color: #14171C; margin-right: 4px; }}
""")

_settings_path = os.path.join(os.path.dirname(__file__), '_brand_assets', '_settings.html')
with open(_settings_path, 'w') as _f:
    _f.write(f'<p>Current settings: subtitle <strong>"{guide_subtitle}"</strong>, colour <span style="display:inline-block;width:14px;height:14px;background:{guide_color};border-radius:3px;vertical-align:middle;margin-right:4px;border:1px solid #ccc;"></span><strong>{guide_color}</strong>, on the shared navy sidebar.</p>')

# -- Landing page banner: release number and development status ---------------

with open(os.path.join(os.path.dirname(__file__), '_static', 'landing.css'), 'w') as _f:
    _f.write(f':root {{ --g-bright: {guide_color}; --g-deep: {guide_color_deep}; }}\n'
             f'.gh-rel::before {{ content: "Release {release}"; }}\n'
             f'.gh-dev {{ display: {"inline-block" if under_development else "none"}; }}\n')
html_css_files.append('landing.css')
html_css_files.append('pages.css')
html_context['guide_label'] = guide_subtitle

# -- Cache busting: version stamp on our stylesheets ----------------------------
# Browsers keep old copies of CSS files. A short hash of each file's contents is
# added to its link, so an updated stylesheet is always fetched after a change.
import hashlib as _hashlib


def _stamp(name):
    path = os.path.join(os.path.dirname(__file__), '_static', name)
    if '?' in name or not os.path.exists(path):
        return name
    with open(path, 'rb') as _fh:
        return f"{name}?v={_hashlib.md5(_fh.read()).hexdigest()[:8]}"


html_css_files = [_stamp(f) for f in html_css_files]

# -- Custom config values ----------------------------------------------------

def setup(app):
    from page_nav import setup_page_nav
    setup_page_nav(app)
    app.add_config_value('under_development', False, 'env')
