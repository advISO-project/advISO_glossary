"""Page banner and next/previous cards for the advISO guides.

Reads the numbered sections from the landing page's "What's inside" list (intro.md),
so section numbers, colours and one-line summaries have a single source. For each page
it adds to the template context:

  adv_sec      {'num', 'total', 'summary', 'color'} for the page's top-level section, or None
  adv_prev     {'title', 'link', 'num', 'color'} for the previous page, or None
  adv_next     the same for the next page
"""

import os
import re

ITEM = re.compile(r'<a href="(pages/[^"]+)\.html"><span class="gh-n" style="background:(#[0-9A-Fa-f]{6})">(\d+)</span>'
                  r'<span><b>(.*?)</b><small>(.*?)</small>')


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
               'summary': s['summary'] if top == pagename else ''}
    context['adv_sec'] = sec

    def card(key, idx):
        link = context.get(key)
        doc = rel.get(pagename, [None, None, None])[idx]
        if not link or not doc:
            return None
        t = _top(doc, rel, secs)
        title = 'Home' if doc == app.config.root_doc else link.get('title', '')
        return {'title': title, 'link': link.get('link', '#'),
                'num': secs[t]['num'] if t and t == doc else None,
                'color': secs[t]['color'] if t else None}

    context['adv_prev'] = card('prev', 1)
    context['adv_next'] = card('next', 2)


def _init(app):
    app.builder._adv_secs = _sections(app)
    app.builder._adv_rel = {}


def _rel(app, env):
    app.builder._adv_rel = env.collect_relations()


def setup_page_nav(app):
    app.connect('builder-inited', _init)
    app.connect('env-updated', lambda app, env: _rel(app, env))
    app.connect('html-page-context', _page_context)
