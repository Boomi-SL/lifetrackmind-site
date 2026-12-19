"""Small helper for Life Track Mind doodle drawings (1200x760 SVG, wobbly hand-drawn line).
Matches the style of the existing assets/stories/*.svg drawings."""
INK = '#12302E'; TEAL = '#0F4C4A'; GOLD = '#B8872A'; SAGE = '#C5D9CE'; SKIN = '#F3E3CF'
SUN = '#F6E3B8'; YEL = '#F2CF63'; PINK = '#E9B7B0'; GREY = '#9AA7A4'; NAVY = '#5D6F86'
W, H, F = 1200, 760, 650
SH_L, SH_R, SH_Y = -44, 44, -228


def svg(body, seed, title):
    return (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" role="img" aria-label="{title}">\n'
            f'<defs><filter id="w" x="-5%" y="-5%" width="110%" height="110%"><feTurbulence type="fractalNoise" baseFrequency="0.018" numOctaves="2" seed="{seed}" result="n"/>'
            f'<feDisplacementMap in="SourceGraphic" in2="n" scale="6"/></filter></defs>\n<rect width="{W}" height="{H}" fill="#FAF7EF"/>\n'
            f'<g filter="url(#w)" fill="none" stroke="{INK}" stroke-width="5" stroke-linecap="round" stroke-linejoin="round">\n'
            + '\n'.join(body) + '\n</g>\n</svg>\n')


def bg(color='#F3EFE6'):
    return [f'<rect width="{W}" height="{H}" fill="{color}" stroke="none"/>',
            f'<ellipse cx="600" cy="{F}" rx="470" ry="30" fill="#E4ECE6" stroke="none"/>',
            f'<path d="M90 {F}c220-8 440 6 660-2s250 4 360 0"/>']


def G(x, y, s, body, flip=False):
    sx = -s if flip else s
    return f'<g transform="translate({x} {y}) scale({sx} {s})">{body}</g>'


def arm(x0, y0, x1, y1, bend=0):
    mx, my = (x0 + x1) / 2 + bend, (y0 + y1) / 2 + abs(bend) / 2
    return f'<path d="M{x0} {y0}Q{mx:.1f} {my:.1f} {x1} {y1}"/>'


FACES = {'smile': '<path d="M0 -268c8 8 22 8 30 0"/>', 'sad': '<path d="M0 -262c8-8 22-8 30 0"/>',
         'flat': '<path d="M2 -264h26"/>'}


def person(x, y=F, face='smile', color=SAGE, s=1.0, arms=None, hair=True):
    body = (f'<path d="M-24 -110l-8 108M24 -110l8 108"/>'
            f'<path d="M-48 -240c-16 40-12 90 6 132h84c18-42 22-92 6-132z" fill="{color}"/>'
            f'<circle cx="0" cy="-292" r="52" fill="{SKIN}"/>' + ('<path d="M-44 -310c10-40 76-44 92-6"/>' if hair else '') +
            f'<circle cx="0" cy="-292" r="4" fill="{INK}"/><circle cx="30" cy="-292" r="4" fill="{INK}"/>' + FACES[face])
    for a in (arms or [(SH_L, SH_Y, -40, -150, -18), (SH_R, SH_Y, 40, -150, 18)]):
        body += arm(*a)
    return G(x, y, s, body)


def sparkle(x, y, s=1.0, color=GOLD):
    return G(x, y, s, f'<path d="M-14 0h28M0 -14v28M-9 -9l18 18M-9 9l18-18" stroke="{color}" stroke-width="4"/>')


def qmark(x, y, s=1.0, color=GOLD):
    return G(x, y, s, f'<path d="M-18 -30c0-28 38-32 38-4c0 20-20 18-20 38M0 34v2" stroke="{color}" stroke-width="6"/>')


def sun(x, y, r=70):
    rays = ''.join(f'<path d="M{x + (r + 16) * c:.0f} {y + (r + 16) * s:.0f}L{x + (r + 40) * c:.0f} {y + (r + 40) * s:.0f}" stroke="{GOLD}" stroke-width="5"/>'
                   for c, s in [(1, 0), (-1, 0), (0, 1), (0, -1), (.7, .7), (-.7, .7), (.7, -.7), (-.7, -.7)])
    return f'<circle cx="{x}" cy="{y}" r="{r}" fill="{SUN}" stroke="{GOLD}" stroke-width="5"/>' + rays


def arrow(x0, y0, x1, y1, color=GOLD):
    return (f'<path d="M{x0} {y0}C{(x0 + x1) / 2} {y0 - 50} {(x0 + x1) / 2} {y1 - 50} {x1} {y1}" stroke="{color}" stroke-width="5" stroke-dasharray="6 14"/>'
            f'<path d="M{x1 - 16} {y1 - 18}l16 18-24 8" stroke="{color}" stroke-width="5"/>')


def text(x, y, t, size=30, color=INK, weight=800):
    return f'<text x="{x}" y="{y}" text-anchor="middle" font-family="Manrope, sans-serif" font-size="{size}" font-weight="{weight}" fill="{color}" stroke="none">{t}</text>'


def drawings():
    P = {}
    # procrastination: a big scary task vs one small first step
    b = bg()
    b.append(f'<rect x="120" y="180" width="300" height="380" rx="14" fill="#FFFFFF"/><path d="M150 230h240M150 280h200M150 330h230M150 380h180M150 430h220M150 480h160" stroke="{GREY}" stroke-width="6"/>')
    b.append(text(270, 160, 'BIG TASK', 30, GOLD))
    b.append(person(520, F, 'sad', '#D8CDBA', arms=[(SH_L, SH_Y, -60, -110, 0), (SH_R, SH_Y, 60, -110, 0)]))
    b.append(arrow(640, 420, 800, 430))
    b.append(f'<rect x="860" y="380" width="200" height="150" rx="12" fill="#FFFFFF"/><rect x="884" y="414" width="30" height="30" rx="6"/><path d="M890 426l10 12 18-22" stroke="{TEAL}" stroke-width="5"/><path d="M930 430h100" stroke="#9DB3AC" stroke-width="6"/>')
    b.append(text(960, 500, '2 minutes', 26, TEAL, 700))
    b.append(sparkle(1090, 360, .7))
    P['article-procrastination'] = ('A person frozen in front of a huge task list, then a small card with one ticked two-minute step', b)

    # people pleasing: saying yes to everyone, then one kind no
    b = bg('#F4EEE8')
    for i, x in enumerate((120, 250)):
        b.append(person(x, F, 'flat', SAGE, s=.7, arms=[(SH_R, SH_Y, 110, -170, -10), (SH_L, SH_Y, -60, -110, 0)]))
    b.append(person(470, F, 'sad', PINK, arms=[(SH_L, SH_Y, -40, -300, 0), (SH_R, SH_Y, 40, -300, 0)]))
    for i in range(4):
        b.append(f'<rect x="{424 + (i % 2) * 14}" y="{306 - i * 44}" width="80" height="40" rx="6" fill="{["#E3B955", "#C96F53", "#9DBBAD", "#E3B955"][i]}"/>')
    b.append(text(470, 120, 'YES! YES! YES!', 28, GOLD))
    b.append(arrow(600, 420, 760, 430))
    b.append(person(900, F, 'smile', PINK, arms=[(SH_R, SH_Y, 90, -150, -10), (SH_L, SH_Y, -60, -110, 0)]))
    b.append(f'<path d="M960 250c40-50 200-40 210 10-10 44-120 56-170 30l-30 24 8-30c-26-10-30-24-18-34z" fill="#FFFFFF"/>')
    b.append(text(1068, 280, 'Not this time', 24, TEAL, 700))
    P['article-people-pleasing'] = ('A tired person stacked with requests saying yes to everyone, then the same person calmly saying not this time', b)

    # confidence: small steps build a taller person
    b = bg('#EFF2EE')
    for i in range(4):
        x = 160 + i * 150; h = 50 + i * 50
        b.append(f'<rect x="{x}" y="{F - h}" width="150" height="{h}" fill="{["#E5DCC8", "#D8CDBA", "#C9D9D2", "#B8CCC4"][i]}"/>')
        b.append(sparkle(x + 75, F - h - 30, .5))
    b.append(person(840, F - 200, 'smile', YEL, s=.9, arms=[(SH_L, SH_Y, -60, -300, 0), (SH_R, SH_Y, 60, -300, 0)]))
    b.append(f'<path d="M760 {F - 200}h170v{200}"/>')
    b.append(person(300, F - 100, 'flat', '#D8CDBA', s=.6))
    b.append(text(1050, 220, 'I did it', 30, GOLD))
    P['article-confidence'] = ('A small unsure person on a low step and a confident person cheering at the top of four steps', b)

    # journaling: notebook, pen, calm person
    b = bg('#F6F0E2')
    b.append(f'<path d="M560 300h280v300H560z" fill="#FFFFFF"/><path d="M700 300v300" stroke="{GREY}"/><path d="M590 350h90M590 390h80M590 430h95M590 470h70M730 350h90M730 390h70M730 430h85" stroke="#9DB3AC" stroke-width="5"/>')
    b.append(f'<path d="M880 280l-120 170" stroke="{GOLD}" stroke-width="10"/><path d="M760 450l-6 22 18-12" fill="{GOLD}"/>')
    b.append(person(340, F, 'smile', '#B8CCC4', arms=[(SH_R, SH_Y, 230, -150, -10), (SH_L, SH_Y, -60, -110, 0)]))
    b.append(f'<path d="M330 260c-30-40-80-30-80 10s50 40 80 20" fill="#FFFFFF" stroke="{GREY}"/>')
    b.append(qmark(290, 280, .5, GREY))
    b.append(sparkle(960, 240, .7)); b.append(sparkle(500, 200, .5))
    P['article-journaling'] = ('A calm person writing in an open notebook with a pen, a small worry cloud shrinking above their head', b)

    # winter blues: dark morning vs walk in daylight
    b = [f'<rect width="{W}" height="{H}" fill="#E3E7EC" stroke="none"/>', f'<ellipse cx="600" cy="{F}" rx="470" ry="30" fill="#E4ECE6" stroke="none"/>', f'<path d="M90 {F}c220-8 440 6 660-2s250 4 360 0"/>']
    b.append(f'<rect x="80" y="160" width="400" height="490" fill="#D2D8DF"/><path d="M120 200h140v140H120z" fill="#B9C3CE"/><circle cx="200" cy="250" r="26" fill="#FFFFFF" stroke="{GREY}"/>')
    b.append(person(330, F, 'sad', '#9AA7A4', arms=[(SH_L, SH_Y, -40, -100, 0), (SH_R, SH_Y, 40, -100, 0)]))
    b.append(arrow(500, 400, 660, 410))
    b.append(sun(980, 200, 70))
    b.append(person(860, F, 'smile', '#C96F53', arms=[(SH_R, SH_Y, 80, -140, -10), (SH_L, SH_Y, -70, -120, 0)]))
    b.append(f'<path d="M800 {F - 250}h120" stroke="{YEL}" stroke-width="16"/>')
    b.append(f'<path d="M1080 {F}v-120M1050 {F - 90}l30-30 30 30M1040 {F - 50}l40-40 40 40" stroke="#7E9C70" stroke-width="6"/>')
    P['article-winter-blues'] = ('A person feeling low indoors on a grey day, then the same person in a scarf walking happily in winter sunshine', b)
    return P


if __name__ == '__main__':
    import os, sys
    out = sys.argv[1] if len(sys.argv) > 1 else 'assets/stories'
    for i, (k, (alt, body)) in enumerate(drawings().items()):
        open(os.path.join(out, k + '.svg'), 'w').write(svg(body, 500 + i * 7, alt))
        print('drew', k)
