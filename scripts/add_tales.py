"""Build the Life Track Tales section: /tales hub, one page per tale, nav link,
Read page section, sitemap and share images. Safe to run again.

Run: python3 scripts/add_tales.py [--chrome /usr/bin/google-chrome]
"""
import argparse, html, json, re, subprocess, sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / 'scripts'))
import tales_data as D  # noqa: E402
import tales_art  # noqa: E402

SITE = 'https://lifetrackmind.com/'
STORY_TEMPLATE = 'story-three-feet-from-gold.html'
HUB_TEMPLATE = 'lessons.html'
HUB_TITLE = 'Life Track Tales: True Stories of Clever Ideas'
HUB_DESC = ('True stories of clever ideas from history, drawn in our doodle style, with the simple '
            'science behind them and a lesson for everyday life.')
NAV_READ = '<a href="/read" style="color: #12302E; text-decoration: none; padding: 10px 0; font-weight: 500">Read</a>'
NAV_TALES = NAV_READ.replace('href="/read"', 'href="/tales"').replace('>Read<', '>Tales<')


def esc(s):
    return html.escape(s, quote=True)


def set_head(page, slug, title, desc, crumbs, date):
    url = SITE + slug
    page = re.sub(r'<title>.*?</title>', f'<title>{esc(title)}</title>', page, count=1, flags=re.S)
    page = re.sub(r'<meta name="description" content="[^"]*">', f'<meta name="description" content="{esc(desc)}">', page, count=1)
    page = re.sub(r'(<link rel="(?:canonical|alternate)"[^>]*href=")https://lifetrackmind\.com/[^"]*(")', rf'\g<1>{url}\2', page)
    page = re.sub(r'<meta property="og:title" content="[^"]*">', f'<meta property="og:title" content="{esc(title)}">', page, count=1)
    page = re.sub(r'<meta property="og:description" content="[^"]*">', f'<meta property="og:description" content="{esc(desc)}">', page, count=1)
    page = re.sub(r'<meta property="og:url" content="[^"]*">', f'<meta property="og:url" content="{url}">', page, count=1)
    m = re.search(r'<script type="application/ld\+json">(.*?)</script>', page, re.S)
    data = json.loads(m.group(1))
    for node in data['@graph']:
        if node['@type'] in ('Article', 'CollectionPage', 'WebPage'):
            node['@type'] = 'Article' if crumbs[-1][1] != 'tales' else 'CollectionPage'
            node.update(headline=title, description=desc, mainEntityOfPage=url, datePublished=date, dateModified=date)
            node.setdefault('image', SITE + 'assets/share-logo.png')
        if node['@type'] == 'BreadcrumbList':
            node['itemListElement'] = [{'@type': 'ListItem', 'position': i + 1, 'name': n, 'item': SITE + u}
                                       for i, (n, u) in enumerate(crumbs)]
    return page[:m.start(1)] + json.dumps(data, ensure_ascii=False) + page[m.end(1):]


def follow_box():
    return f'''<aside class="follow" aria-labelledby="follow-title">
<h2 id="follow-title" class="follow-title">Watch Life Track Tales</h2>
<p class="follow-text">New true stories of clever ideas, as short animated videos. Follow the page so you see the next one.</p>
<ul class="follow-list">
<li><a class="follow-link" href="{D.FB_PAGE}" rel="noopener">Life Track Tales on Facebook</a></li>
</ul>
</aside>'''


def tale_main(t, prev_t, next_t):
    body = t['body'].format(**{f'a{i}': a for i, a in enumerate(t['art'])}, **{f't{i}': esc(a) for i, a in enumerate(t['alts'])})
    src = '\n'.join(f'<li><a href="{u}" rel="noopener">{esc(n)}</a>, {esc(w)}</li>' for n, w, u in t['sources'])
    nxt = (f'<a class="quiz-next" href="{next_t["slug"]}.html">Next tale: {esc(next_t["short"])}</a>' if next_t else
           '<a class="quiz-next" href="read.html#stories">Read our stories</a>')
    return f'''<main class="tool-page">
<article class="tool-wrap prose lesson story">
<p class="tool-kicker"><a href="tales.html">Life Track Tales</a> · Tale {t["num"]}</p>
<h1 class="tool-title">{esc(t["title"])}</h1>
<p class="tool-lead">{esc(t["lead"])}</p>
<p><a class="quiz-next" href="{t["video"]}" rel="noopener">▶ Watch the video on Facebook</a></p>
{body}
<h2>Sources</h2>
<ul class="sources">
{src}
</ul>
<div class="quiz-actions lesson-nav">
<a class="quiz-back" href="tales.html">All tales</a>
{nxt}
</div>
{follow_box()}
</article>
</main>'''


def card(t, heading='h2'):
    return f'''<li class="story-card">
<a class="story-card-art" href="{t["slug"]}.html" tabindex="-1" aria-hidden="true"><img src="assets/stories/{t["art"][0]}.svg" alt="" width="1200" height="760" loading="lazy"></a>
<span class="lesson-num">Tale {t["num"]}</span>
<{heading} class="story-card-title"><a href="{t["slug"]}.html">{esc(t["title"])}</a></{heading}>
<p class="tool-note">{esc(t["card"])}</p>
</li>'''


def hub_main(tales):
    cards = '\n'.join(card(t) for t in reversed(tales))
    return f'''<main class="tool-page">
<div class="tool-wrap">
<p class="tool-kicker">Life Track Tales</p>
<h1 class="tool-title">True stories of clever ideas</h1>
<p class="tool-lead">How did people make ice in the desert, or solve big problems with simple tools? Each tale comes from one of our animated videos, drawn and written out, with the simple science behind it and one lesson for everyday life.</p>
<ul class="story-grid">
{cards}
</ul>
{follow_box()}
</div>
</main>'''


def replace_main(page, new_main):
    return re.sub(r'<main.*?</main>', lambda _: new_main, page, count=1, flags=re.S)


def share_images(chrome, tales):
    import make_share_images as M
    from playwright.sync_api import sync_playwright
    with sync_playwright() as p:
        b = p.chromium.launch(executable_path=chrome) if chrome else p.chromium.launch()
        tab = b.new_page(viewport={'width': 1200, 'height': 630})
        for t in tales:
            f = ROOT / f'{t["slug"]}.html'
            src = f.read_text()
            art = (ROOT / 'assets/stories' / f'{t["art"][0]}.svg').read_text()
            tab.set_content(M.card_html(t['title'], art, M.logo_svg(src)).replace('<div class="kick">Article</div>', '<div class="kick">Life Track Tales</div>'))
            tab.wait_for_timeout(150)
            png = ROOT / 'assets/share' / f'{t["slug"]}.png'
            tab.screenshot(path=str(png))
            f.write_text(M.update_tags(src, f'{SITE}assets/share/{png.name}', t['title']))
        b.close()


def main():
    ap = argparse.ArgumentParser(); ap.add_argument('--chrome'); args = ap.parse_args()
    tales = D.TALES
    tales_art.main(ROOT / 'assets/stories')

    tpl = (ROOT / STORY_TEMPLATE).read_text()
    for i, t in enumerate(tales):
        page = set_head(tpl, t['slug'], t['seo'][0], t['seo'][1],
                        [('Home', ''), ('Life Track Tales', 'tales'), (t['seo'][0], t['slug'])], t['date'])
        page = replace_main(page, tale_main(t, tales[i - 1] if i else None, tales[i + 1] if i + 1 < len(tales) else None))
        (ROOT / f'{t["slug"]}.html').write_text(page)

    hub = (ROOT / HUB_TEMPLATE).read_text()
    hub = set_head(hub, 'tales', HUB_TITLE, HUB_DESC, [('Home', ''), ('Life Track Tales', 'tales')], tales[-1]['date'])
    (ROOT / 'tales.html').write_text(replace_main(hub, hub_main(tales)))

    # nav link on every page
    for f in ROOT.glob('*.html'):
        s = f.read_text()
        if NAV_READ in s and 'href="/tales"' not in s:
            f.write_text(s.replace(NAV_READ, NAV_READ + '\n' + NAV_TALES, 1))

    # Read page: a Tales section above the stories
    r = (ROOT / 'read.html').read_text()
    sec = ('<section id="tales" class="read-section" aria-labelledby="tales-title">\n'
           '<h2 id="tales-title" class="read-heading">Life Track Tales</h2>\n'
           '<p class="tool-note">True stories of clever ideas from history, from our animated videos. <a href="tales.html">See all tales</a></p>\n'
           '<ul class="story-grid">\n' + '\n'.join(card(t, 'h3') for t in reversed(tales[-3:])) + '\n</ul>\n</section>\n\n')
    r = re.sub(r'<section id="tales".*?</section>\n\n', '', r, flags=re.S)
    r = r.replace('<section id="stories"', sec + '<section id="stories"', 1)
    if 'href="#tales"' not in r:
        r = r.replace('<a href="#stories">Stories</a>', '<a href="#tales">Tales</a>\n<a href="#stories">Stories</a>', 1)
    (ROOT / 'read.html').write_text(r)

    # sitemap
    sm = (ROOT / 'sitemap.xml').read_text()
    for slug, date in [('tales', tales[-1]['date'])] + [(t['slug'], t['date']) for t in tales]:
        loc = f'<loc>{SITE}{slug}</loc>'
        if loc not in sm:
            sm = sm.replace('</urlset>', f'  <url>{loc}<lastmod>{date}</lastmod></url>\n</urlset>')
    (ROOT / 'sitemap.xml').write_text(sm)

    share_images(args.chrome, tales)
    subprocess.run([sys.executable, str(ROOT / 'scripts/seo_tidy.py')], check=True, cwd=ROOT)
    print('tales:', len(tales))


if __name__ == '__main__':
    main()
