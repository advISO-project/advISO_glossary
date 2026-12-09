"""Page banner and next/previous cards for the advISO guides.

Reads the numbered sections from the landing page's "What's inside" list (intro.md),
so section numbers, colours and one-line summaries have a single source. For each page
it adds to the template context:

  adv_sec      {'num', 'total', 'summary', 'color'} for the page's top-level section, or None
  adv_prev     {'title', 'link', 'kind', 'num', 'color'} for the previous page, or None;
               kind is 'num' (numbered, e.g. '4' or '4.2'), 'home' or 'page' (unnumbered)
  adv_next     the same for the next page
  adv_toc      [(title, anchor)] for the page's main sections, when there are three or more
  adv_keypoints  HTML of the page's "In brief" list, repeated as "Key points" at the end of long pages
"""

import copy
import os
import re

from docutils import nodes

ITEM = re.compile(r'<a href="(pages/[^"]+)\.html"><span class="gh-n" style="background:(#[0-9A-Fa-f]{6})">(\d+)</span>'
                  r'<span><b>(.*?)</b><small>(.*?)</small>')

# Pages shorter than this skip the end-of-page Key points recap
KEYPOINTS_MIN_WORDS = 900


def _sections(app):
    path = os.path.join(app.confdir, 'intro.md')
    if not os.path.exists(path):
        return {}
    text = open(path, encoding='utf-8').read()
    return {doc: {'num': int(n), 'color': col, 'title': t, 'summary': s} for doc, col, n, t, s in ITEM.findall(text)}


def _top(doc, rel, secs):
    seen = set()
    while doc and doc not in secs and doc not in seen:
        seen.add(doc)
        doc = rel.get(doc, [None])[0]
    return doc if doc in secs else None


def _page_context(app, pagename, templatename, context, doctree):
    secs = app.builder._adv_secs
    rel = app.builder._adv_rel
    if not secs:
        context.update(adv_sec=None, adv_prev=None, adv_next=None)
        return
    total = max(s['num'] for s in secs.values())
    top = None if pagename == app.config.root_doc else _top(pagename, rel, secs)
    sec = None
    if top:
        s = secs[top]
        sec = {'num': s['num'], 'total': total, 'color': s['color'],
               'summary': s['summary'] if top == pagename else '',
               'parent': '' if top == pagename else s['title']}
    context['adv_sec'] = sec

    def card(key, idx):
        link = context.get(key)
        doc = rel.get(pagename, [None, None, None])[idx]
        if not link or not doc:
            return None
        t = _top(doc, rel, secs)
        title = 'Home' if doc == app.config.root_doc else link.get('title', '')
        kind = 'home' if doc == app.config.root_doc else ('num' if t else 'page')
        return {'title': title, 'link': link.get('link', '#'), 'kind': kind,
                'num': _label(doc, t, rel, secs, app.builder._adv_inc) if t else None,
                'color': secs[t]['color'] if t else None}

    context['adv_toc'] = _toc(doctree) if pagename != app.config.root_doc else []
    # The end-of-page recap only earns its place on long pages, where In brief is well out of view
    long_page = doctree is not None and len(doctree.astext().split()) >= KEYPOINTS_MIN_WORDS
    context['adv_keypoints'] = _keypoints(app, doctree) if pagename != app.config.root_doc and long_page else ''
    context['adv_prev'] = card('prev', 1)
    context['adv_next'] = card('next', 2)


def _label(doc, top, rel, secs, inc):
    """'4' for a section page, '4.2' for the second page inside section 4, and so on."""
    parts = []
    while doc and doc != top:
        parent = rel.get(doc, [None])[0]
        kids = inc.get(parent, [])
        if doc not in kids:
            return str(secs[top]['num'])
        parts.insert(0, str(kids.index(doc) + 1))
        doc = parent
    return '.'.join([str(secs[top]['num'])] + parts)


def _toc(doctree):
    if doctree is None:
        return []
    top = next(iter(doctree.findall(nodes.section)), None)
    if top is None:
        return []
    out = []
    for sec in top.children:
        if isinstance(sec, nodes.section) and sec.get('ids'):
            title = sec.next_node(nodes.title)
            if title is not None:
                out.append((title.astext(), sec['ids'][0]))
    return out if len(out) >= 3 else []


def _keypoints(app, doctree):
    if doctree is None:
        return ''
    for adm in doctree.findall(nodes.admonition):
        title = adm.next_node(nodes.title)
        if title is not None and title.astext().strip().lower() == 'in brief':
            box = nodes.container()
            for child in adm.children:
                if not isinstance(child, nodes.title):
                    box += copy.deepcopy(child)
            try:
                html = app.builder.render_partial(box)['fragment']
                # The recap sits at the end of the page, so 'below' no longer applies
                return html.replace(' provided below.', ' provided on this page.').replace(' below.', ' on this page.')
            except Exception:
                return ''
    return ''


def _init(app):
    app.builder._adv_secs = _sections(app)
    app.builder._adv_rel = {}
    app.builder._adv_inc = {}


def _rel(app, env):
    app.builder._adv_rel = env.collect_relations()
    app.builder._adv_inc = dict(env.toctree_includes)


def setup_page_nav(app):
    app.connect('builder-inited', _init)
    app.connect('env-updated', lambda app, env: _rel(app, env))
    app.connect('html-page-context', _page_context)
