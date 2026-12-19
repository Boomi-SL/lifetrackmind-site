"""Add new articles to Life Track Mind without the old build pipeline.

Each article is cloned from an existing article page (same header, footer, styles and scripts),
then given its own title, SEO tags, structured data, drawing, body, product box and sources.
It also adds the card to read.html (top of Articles), puts the newest 3 on the homepage,
adds sitemap entries, draws the illustrations (scripts/doodle.py) and makes share images.

Run from the site folder:  python3 scripts/add_articles.py
Article content lives in scripts/articles_data.py (ARTICLES list).
"""
import html, json, pathlib, re, subprocess, sys

ROOT = pathlib.Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / 'scripts'))
from articles_data import ARTICLES  # noqa: E402
import doodle  # noqa: E402

SITE = 'https://lifetrackmind.com/'
TEMPLATE = 'article-how-to-keep-new-years-resolutions.html'


def esc(s):
    return html.escape(s, quote=True)


def product_cards(keys):
    src = (ROOT / 'books.html').read_text() + (ROOT / 'shop.html').read_text()
    out = []
    for k in keys:
        m = re.search(r'<li class="(?:shelf|shop)-card" data-amz="' + re.escape(k) + r'">.*?</li>', src, re.S)
        if not m:
            raise SystemExit(f'no product card for {k}')
        out.append(m.group(0))
    return ('<aside class="pick" aria-labelledby="pick-title">\n<p class="pick-kicker" id="pick-title">Things that may help</p>\n'
            '<ul class="pick-list">\n' + '\n'.join(out) + '\n</ul>\n<p class="pick-note">We earn a small commission from qualifying Amazon purchases, '
            'at no extra cost to you. <a href="disclosure.html">How this works</a></p>\n</aside>')


def page(a, alt):
    t = (ROOT / TEMPLATE).read_text()
    head, rest = t.split('<main', 1)
    _, foot = rest.split('</main>', 1)
    old_slug = TEMPLATE[:-5]
    url = SITE + a['slug']
    seo_title, seo_desc = a['seo']
    full_title = seo_title + ' | Life Track Mind'
    head = re.sub(r'<title>.*?</title>', f'<title>{esc(full_title)}</title>', head)
    head = re.sub(r'<meta name="description" content=".*?">', f'<meta name="description" content="{esc(seo_desc)}">', head)
    head = re.sub(r'<meta property="og:title" content=".*?">', f'<meta property="og:title" content="{esc(full_title)}">', head)
    head = re.sub(r'<meta property="og:description" content=".*?">', f'<meta property="og:description" content="{esc(seo_desc)}">', head)
    head = re.sub(r'<meta property="og:image:alt" content=".*?">', f'<meta property="og:image:alt" content="{esc(a["title"])} | Life Track Mind">', head)
    head = head.replace(old_slug, a['slug'])
    ld = json.loads(re.search(r'<script type="application/ld\+json">(.*?)</script>', head, re.S).group(1))
    art, crumbs = ld['@graph']
    art.update(headline=seo_title, description=seo_desc, datePublished=a['date'], dateModified=a['date'], mainEntityOfPage=url,
               image=f'{SITE}assets/share/{a["slug"]}.png')
    crumbs['itemListElement'][2].update(name=seo_title, item=url)
    head = re.sub(r'<script type="application/ld\+json">.*?</script>',
                  lambda m: '<script type="application/ld+json">' + json.dumps(ld, ensure_ascii=False) + '</script>', head, flags=re.S)
    body = a['body'].replace('{PICK}', product_cards(a['pick']))
    sources = '\n'.join(f'<li><a href="{esc(u)}" rel="noopener">{esc(n)}</a>, {esc(p)}</li>' for n, p, u in a['sources'])
    main = f'''<main class="tool-page">
<article class="tool-wrap prose lesson story">
<p class="tool-kicker"><a href="read.html#articles">Articles</a> · {esc(a['group'])}</p>
<h1 class="tool-title">{esc(a['title'])}</h1>
<p class="tool-lead">{esc(a['sub'])}</p>
<figure class="story-fig"><img src="assets/stories/{a['art']}.svg" alt="{esc(alt)}" width="1200" height="760"></figure>
{body}
<section class="sources" aria-labelledby="sources-title">
<h2 id="sources-title">Sources</h2>
<ul>
{sources}
</ul>
<p class="tool-note">This article is general self-help information, not medical advice. If you are struggling, talk to a doctor or a mental health professional.</p>
</section>
<div class="quiz-actions lesson-nav">
<a class="quiz-back" href="read.html#articles">All articles</a>
<a class="quiz-next" href="index.html#quiz">Take the overthinker quiz</a>
</div>
''' + re.search(r'<aside class="follow".*?</aside>', rest, re.S).group(0) + '\n</article>\n'
    return head + main + '</main>' + foot


def card(a):
    return f'''<li class="story-card">
<a class="story-card-art" href="{a['slug']}.html" tabindex="-1" aria-hidden="true"><img src="assets/stories/{a['art']}.svg" alt="" width="1200" height="760" loading="lazy"></a>
<span class="lesson-num">{esc(a['group'])}</span>
<h3 class="story-card-title"><a href="{a['slug']}.html">{esc(a['title'])}</a></h3>
<p class="tool-note">{esc(a['card'])}</p>
</li>'''


def main():
    pics = doodle.drawings()
    for i, (k, (alt, b)) in enumerate(pics.items()):
        (ROOT / 'assets/stories' / f'{k}.svg').write_text(doodle.svg(b, 500 + i * 7, alt))
    new = [a for a in ARTICLES]
    for a in new:
        (ROOT / f'{a["slug"]}.html').write_text(page(a, pics[a['art']][0]))
    # read.html: newest first at the top of the Articles grid
    r = (ROOT / 'read.html').read_text()
    marker = '<section id="articles"'
    i = r.index(marker); j = r.index('<ul class="story-grid">', i) + len('<ul class="story-grid">')
    block = ''.join('\n' + card(a) for a in new if f'href="{a["slug"]}.html"' not in r and f'href="/{a["slug"]}"' not in r)
    r = r[:j] + block + r[j:]
    (ROOT / 'read.html').write_text(r)
    # homepage: keep the newest 3 article cards
    s = (ROOT / 'index.html').read_text()
    i = s.index('<section id="articles"'); j = s.index('<ul class="story-grid">', i) + len('<ul class="story-grid">'); k = s.index('</ul>', j)
    s = s[:j] + ''.join('\n' + card(a) for a in new[:3]) + '\n' + s[k:]
    (ROOT / 'index.html').write_text(s)
    # sitemap
    sm = (ROOT / 'sitemap.xml').read_text()
    add = ''.join(f'  <url><loc>{SITE}{a["slug"]}</loc><lastmod>{a["date"]}</lastmod></url>\n' for a in new if a['slug'] + '<' not in sm)
    sm = sm.replace('  <url><loc>https://lifetrackmind.com/read</loc>', add + '  <url><loc>https://lifetrackmind.com/read</loc>', 1)
    (ROOT / 'sitemap.xml').write_text(sm)
    subprocess.run([sys.executable, str(ROOT / 'scripts/make_share_images.py'), '--chrome', '/usr/bin/google-chrome'], check=True, cwd=ROOT)
    subprocess.run([sys.executable, str(ROOT / 'scripts/seo_tidy.py')], check=True, cwd=ROOT)
    print('added', len(new))


if __name__ == '__main__':
    main()
