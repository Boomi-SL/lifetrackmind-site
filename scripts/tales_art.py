"""Doodle drawings for Life Track Tales. Run alone: python3 scripts/tales_art.py <outdir>"""
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
from doodle import *  # noqa: F401,F403

SAND = '#E9D3A8'; MUD = '#C9A574'; MUD_D = '#A9824F'; ICE = '#DCEFF5'; NIGHT = '#24405A'


def dome(x, y, s=1.0, cut=False):
    """Beehive-shaped yakhchal dome, base centre at (x, y)."""
    b = [f'<path d="M-170 0C-170-120-60-330 0-360C60-330 170-120 170 0Z" fill="{MUD}"/>']
    for i, yy in enumerate((-60, -120, -180, -240, -300)):
        w = 170 - i * 26 - (12 if i > 2 else 0)
        b.append(f'<path d="M{-w + 6} {yy}h{2 * w - 12}" stroke="{MUD_D}" stroke-width="4"/>')
    if not cut:
        b.append(f'<path d="M-30 0v-60c0-30 60-30 60 0v60" fill="#6E5534"/>')
    return G(x, y, s, ''.join(b))


def stars(pts):
    return ''.join(f'<path d="M{x} {y - 8}v16M{x - 8} {y}h16" stroke="#F6E3B8" stroke-width="4"/>' for x, y in pts)


def drawings():
    P = {}

    # 1. hot traveler, dome and village behind
    b = bg('#F6E9CF')
    b.append(sun(1040, 130, 80))
    b.append(f'<path d="M0 560c200-40 380-30 560-10s400 10 640-20v210H0z" fill="{SAND}" stroke="none"/>')
    for x, w, h in ((560, 110, 90), (690, 130, 110), (1040, 120, 80)):
        b.append(f'<rect x="{x}" y="{F - h}" width="{w}" height="{h}" fill="{MUD}"/><rect x="{x + w / 2 - 14}" y="{F - 44}" width="28" height="44" fill="#6E5534"/>')
    b.append(dome(900, F, .95))
    b.append(person(300, F, 'sad', '#D9B98C', arms=[(SH_R, SH_Y, 74, -300, 8), (SH_L, SH_Y, -60, -110, 0)]))
    for dx, dy in ((372, 300), (392, 340), (226, 320)):
        b.append(f'<path d="M{dx} {dy}c-8 12-8 20 0 24 8-4 8-12 0-24z" fill="#BFE3F0" stroke-width="3"/>')
    b.append(f'<path d="M140 250c20-14 40 14 60 0s40 14 60 0" stroke="{GOLD}" stroke-width="4"/>')
    P['yakhchal-1-desert'] = b

    # 2. winter night: shallow pool, tall shade wall, water from a channel
    b = bg('#DDE5EC')
    b.append(f'<rect width="{W}" height="380" fill="{NIGHT}" stroke="none"/>')
    b.append(stars([(120, 80), (260, 150), (420, 60), (700, 110), (880, 60), (1120, 140), (560, 200)]))
    b.append(f'<path d="M1010 90a50 50 0 1 0 40 80a40 40 0 1 1-40-80z" fill="#F6E3B8" stroke="#F6E3B8"/>')
    b.append(f'<path d="M0 380h1200v380H0z" fill="#D9C9A8" stroke="none"/>')
    b.append(f'<path d="M180 {F}L230 230H970L1020 {F}Z" fill="{MUD}"/><path d="M215 330h770M200 430h800M190 530h820" stroke="{MUD_D}" stroke-width="4"/>')
    b.append(text(600, 300, 'shade wall', 34, '#FAF3E6', 800))
    b.append(f'<path d="M120 {F + 4}h960l-30 50H150z" fill="{ICE}"/>')
    b.append(f'<path d="M300 {F + 20}l30 14M560 {F + 18}l24 16M820 {F + 20}l30 14" stroke="#FFFFFF" stroke-width="5"/>')
    b.append(f'<path d="M10 {F + 24}c40-6 70-6 110-4" stroke="#7FB7CC" stroke-width="12"/>')
    b.append(text(600, 742, 'shallow ice pool: a thin layer, night after night', 26, TEAL, 800))
    b.append(sparkle(1100, 600, .6, '#FFFFFF'))
    P['yakhchal-2-pool'] = b

    # 3. cut-away dome: thick walls, ice underground, warm air out the top
    b = bg('#F3EFE6')
    b.append(f'<path d="M0 560h1200v200H0z" fill="#D9C29A" stroke="none"/>')
    b.append(f'<path d="M370 560C370 420 500 170 600 120C700 170 830 420 830 560Z" fill="{MUD}"/>')
    b.append(f'<path d="M440 560C440 440 540 240 600 200C660 240 760 440 760 560Z" fill="#FAF3E6"/>')
    b.append(f'<path d="M440 560v150h320V560" fill="#EADDC4"/>')
    for r in range(3):
        for c in range(4):
            b.append(f'<rect x="{462 + c * 72}" y="{600 + r * 34}" width="64" height="30" rx="4" fill="{ICE}" stroke-width="3"/>')
    b.append(f'<path d="M600 440c-14-30 14-50 0-80M640 460c-14-30 14-50 0-80M560 460c-14-30 14-50 0-80" stroke="#D9826A" stroke-width="5"/>')
    b.append(f'<path d="M600 110v-60M580 70l20-20 20 20" stroke="#D9826A" stroke-width="5"/>')
    b.append(text(230, 300, 'thick sarooj walls', 26, TEAL, 800) + f'<path d="M300 320c40 30 70 60 110 90" stroke="{TEAL}" stroke-width="4"/>')
    b.append(text(990, 230, 'warm air rises out', 26, '#B5543C', 800) + f'<path d="M900 250c-80 0-160-40-250-120" stroke="#B5543C" stroke-width="4"/>')
    b.append(text(1000, 650, 'ice stays deep', 26, TEAL, 800) + f'<path d="M890 650h-110" stroke="{TEAL}" stroke-width="4"/>')
    P['yakhchal-3-dome'] = b

    # 4. summer: villagers share icy dessert beside the dome
    b = bg('#F7ECD6')
    b.append(sun(160, 120, 70))
    b.append(f'<path d="M0 580c300-30 700-30 1200 0v180H0z" fill="{SAND}" stroke="none"/>')
    b.append(dome(1000, F, .8))
    b.append(person(380, F, 'smile', '#C96F53', arms=[(SH_R, SH_Y, 90, -300, -10), (SH_L, SH_Y, -60, -110, 0)]))
    b.append(person(640, F, 'smile', YEL, arms=[(SH_L, SH_Y, -90, -300, 10), (SH_R, SH_Y, 60, -110, 0)]))
    for x in (470, 548):
        b.append(f'<path d="M{x - 34} 352h68l-10 40h-48z" fill="#FFFFFF"/><path d="M{x - 26} 352c6-26 46-26 52 0" fill="{ICE}"/>')
    b.append(sparkle(510, 280, .8)); b.append(sparkle(820, 300, .6))
    P['yakhchal-4-summer'] = b
    return P


def main(outdir):
    out = Path(outdir); out.mkdir(parents=True, exist_ok=True)
    import tales_data
    alts = {a: t for tale in tales_data.TALES for a, t in zip(tale['art'], tale['alts'])}
    for i, (name, body) in enumerate(drawings().items()):
        (out / f'{name}.svg').write_text(svg(body, 300 + i, alts.get(name, name)))
        print('drew', name)


if __name__ == '__main__':
    main(sys.argv[1] if len(sys.argv) > 1 else 'assets/stories')
