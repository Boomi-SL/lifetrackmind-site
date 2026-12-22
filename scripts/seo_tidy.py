"""Keep Life Track Mind pages tidy for SEO audits. Safe to run again any time.

- Internal links point at the final clean address (/read, not read.html), so
  Cloudflare does not have to redirect them.
- Page titles stay at 60 characters or less: the " | Life Track Mind" ending
  is dropped when it would make a title too long.
- Google Fonts load without blocking the page from showing.
- Every page links the phone home-screen icon.

Run: python3 scripts/seo_tidy.py
"""
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
SUFFIX = ' | Life Track Mind'
FONT_RE = re.compile(r'(?<!<noscript>)<link rel="stylesheet" href="(https://fonts\.googleapis\.com/[^"]+)">')
NESTED = re.compile(r'(<noscript>)<link rel="stylesheet" href="([^"]+)" media="print" onload="this\.media=\'all\'"><noscript>(<link rel="stylesheet" href="[^"]+">)</noscript>(</noscript>)')
ICON = '<link rel="apple-touch-icon" href="/assets/apple-touch-icon.png">'


def clean_href(m):
    attr, name, frag = m.group(1), m.group(2), m.group(3) or ''
    path = '/' if name == 'index' else '/' + name
    return f'{attr}="{path}{frag}"'


def tidy(text):
    # internal page links: href="read.html#x" -> href="/read#x"
    text = re.sub(r'(href)="([a-z0-9][a-z0-9-]*)\.html(#[^"]*)?"', clean_href, text)
    # titles over 60 characters lose the brand ending
    def title(m):
        t = m.group(1)
        if len(t.replace('&amp;', '&')) > 60 and t.endswith(SUFFIX):
            t = t[:-len(SUFFIX)]
        return f'<title>{t}</title>'
    text = re.sub(r'<title>(.*?)</title>', title, text, count=1, flags=re.S)
    # non-blocking Google Fonts (and repair any double-wrapped tag)
    text = NESTED.sub(r'\1\3\4', text)
    text = FONT_RE.sub(lambda m: (f'<link rel="stylesheet" href="{m.group(1)}" media="print" onload="this.media=\'all\'">'
                                  f'<noscript><link rel="stylesheet" href="{m.group(1)}"></noscript>'), text)
    # home-screen icon for phones
    if 'apple-touch-icon' not in text:
        text = re.sub(r'(<link rel="icon"[^>]*>)', r'\1\n' + ICON, text, count=1)
    return text


def main():
    changed = 0
    for f in sorted(ROOT.glob('*.html')):
        old = f.read_text()
        new = tidy(old)
        if new != old:
            f.write_text(new)
            changed += 1
    print(f'seo_tidy: updated {changed} pages')


if __name__ == '__main__':
    main()
