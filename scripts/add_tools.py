"""Build the extra tool pages (focus timer, sleep calculator, habit tracker,
journal prompts) from breathe.html, add them to the homepage tools grid and
the sitemap. Safe to run again.  Run: python3 scripts/add_tools.py
"""
import html, json, re, subprocess, sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
SITE = 'https://lifetrackmind.com/'
DATE = '2026-12-27'
CARD = ('<article style="background: #FFFFFF; border: 1px solid #DCE5DE; border-radius: 20px; padding: 32px 28px; '
        'display: flex; flex-direction: column; gap: 14px">\n'
        '<svg aria-hidden="true" width="32" height="32" viewBox="0 0 24 24" fill="none" stroke="#0F4C4A" stroke-width="1.6" '
        'stroke-linecap="round" stroke-linejoin="round">{icon}</svg>\n'
        '<h3 style="font-size: 21px">{name}</h3>\n'
        '<p style="margin: 0; color: #4B625F; flex: 1">{blurb}</p>\n'
        '<a href="/{slug}" style="font-weight: 600; padding: 10px 0">{cta}</a>\n</article>')

TOOLS = [
 dict(slug='focus-timer', js='focus', name='Focus timer', cta='Start focusing',
  icon='<circle cx="12" cy="13" r="8"></circle><path d="M12 9v4l2.5 2"></path><path d="M9 2h6"></path>',
  blurb='Work in calm, timed rounds with short breaks in between. 25, 50 or 15 minutes.',
  title='Free Focus Timer: Pomodoro With Gentle Breaks',
  desc='A free, simple focus timer. Work for 25 minutes, rest for 5, with a soft chime and a count of your rounds. No sign-up, no ads.',
  main='''<p class="tool-kicker">Focus timer</p>
<h1 class="tool-title">One calm round at a time</h1>
<p class="tool-lead">Pick a length, press start and give one task your full attention. When the round ends, take a real break.</p>
<div id="focus-ring" class="focus-ring"><div class="focus-core">
<span id="focus-phase" class="breathe-phase" aria-live="polite">Focus</span>
<span id="focus-time" class="focus-time" role="timer" aria-live="off">25:00</span>
</div></div>
<fieldset class="breathe-lengths">
<legend>Round length</legend>
<label><input type="radio" name="focus-preset" value="25-5" checked><span>25 / 5 min</span></label>
<label><input type="radio" name="focus-preset" value="50-10"><span>50 / 10 min</span></label>
<label><input type="radio" name="focus-preset" value="15-3"><span>15 / 3 min</span></label>
</fieldset>
<label class="focus-task"><span>What will you work on? (optional)</span><input type="text" maxlength="80" placeholder="e.g. Write the first paragraph"></label>
<div class="tool-actions">
<button type="button" id="focus-toggle" class="quiz-next">Start</button>
<button type="button" id="focus-skip" class="quiz-back" hidden>Skip to next</button>
<button type="button" id="focus-reset" class="quiz-back" hidden>Reset</button>
</div>
<label class="focus-sound"><input type="checkbox" id="focus-sound" checked> Soft chime when a round ends</label>
<p id="focus-rounds" class="tool-note"></p>''',
  guide='''<h2>How to use the focus timer</h2>
<p>This timer is based on the Pomodoro Technique, a time-management method created by Francesco Cirillo in the late 1980s. The idea is simple: you work on one thing for a short, fixed time, then you rest. The classic round is 25 minutes of focus and a 5-minute break. After about four rounds, take a longer break of 15 to 30 minutes.</p>
<ul>
<li><strong>Choose one task.</strong> Write it in the box so your mind knows what this round is for.</li>
<li><strong>Remove one distraction.</strong> Put your phone face down or in another room before you press start.</li>
<li><strong>If a thought pops up,</strong> jot it on paper and come back to it later. The <a href="/brain-dump">brain dump</a> works well for this.</li>
<li><strong>Rest for real.</strong> Stand up, stretch, drink water or look out the window. Try not to scroll.</li>
</ul>
<p>Short rounds can make a big task feel smaller, which helps when you are procrastinating. Read <a href="/article-how-to-stop-procrastinating">how to stop procrastinating</a> for more ideas.</p>'''),

 dict(slug='sleep-calculator', js='sleepcalc', name='Sleep calculator', cta='Find your bedtime',
  icon='<path d="M20 14.5A8 8 0 1 1 9.5 4a6.5 6.5 0 0 0 10.5 10.5z"></path>',
  blurb='Find a bedtime that fits your wake-up time, based on average sleep cycles.',
  title='Sleep Calculator: What Time Should I Go to Bed?',
  desc='Enter the time you need to wake up and get bedtimes based on 90-minute sleep cycles, or find the best time to wake if you go to bed now. Free.',
  main='''<p class="tool-kicker">Sleep calculator</p>
<h1 class="tool-title">What time should I go to bed?</h1>
<p class="tool-lead">Tell us when you need to wake up. We will suggest bedtimes that line up with average 90-minute sleep cycles.</p>
<form id="sleep-form" class="sleep-form">
<label for="sleep-wake" class="sleep-label">I need to wake up at</label>
<input type="time" id="sleep-wake" value="07:00" required>
<div class="tool-actions">
<button type="submit" class="quiz-next">Show bedtimes</button>
<button type="button" id="sleep-now" class="quiz-back">I am going to bed now</button>
</div>
</form>
<section id="sleep-results" class="sleep-results" aria-live="polite" hidden></section>''',
  guide='''<h2>How the sleep calculator works</h2>
<p>During the night you move through several sleep cycles. Each cycle includes light sleep, deep sleep and REM (dreaming) sleep. Cycles are not all the same length, but on average they last about 90 minutes, and most people go through four to six of them each night. Waking up at the end of a cycle, instead of in the middle of deep sleep, may help you feel less groggy.</p>
<p>This calculator counts back from your wake-up time in 90-minute steps and adds about 15 minutes to fall asleep. It shows 6, 5 and 4 cycles, which is 9, 7.5 and 6 hours of sleep.</p>
<h2>How much sleep do you need?</h2>
<p>The CDC recommends that adults get at least 7 hours of sleep a day. For most adults, that means choosing the 5 or 6 cycle bedtime. A 4-cycle night now and then is fine, but it should not become your normal.</p>
<h2>Keep in mind</h2>
<ul>
<li>Everyone is different. Your cycles may be shorter or longer, and they change through the night.</li>
<li>A regular bedtime and wake-up time, even on weekends, matters more than hitting an exact minute.</li>
<li>If you often feel tired after a full night, snore loudly or struggle to sleep for weeks, talk to a doctor.</li>
</ul>
<p>Want to sleep better? Read our <a href="/article-bedtime-routine-for-better-sleep">bedtime routine guide</a> or <a href="/article-racing-mind-at-night">what to do when your mind races at night</a>.</p>
<h2>Sources</h2>
<ul class="sources">
<li><a href="https://www.sleepfoundation.org/stages-of-sleep" rel="noopener">Stages of sleep</a>, Sleep Foundation</li>
<li><a href="https://www.cdc.gov/sleep/data-and-statistics/adults.html" rel="noopener">FastStats: Sleep in adults</a>, CDC</li>
<li><a href="https://www.nhlbi.nih.gov/health/sleep/stages-of-sleep" rel="noopener">Sleep phases and stages</a>, NHLBI</li>
</ul>
<p class="tool-note">This calculator is for general information and is not medical advice.</p>'''),

 dict(slug='habit-tracker', js='habits', name='30-day habit tracker', cta='Track a habit',
  icon='<rect x="4" y="5" width="16" height="15" rx="2"></rect><path d="M4 10h16"></path><path d="M8.5 15l2 2 4-4"></path>',
  blurb='Track up to three small habits for 30 days. One tap a day, saved in your browser.',
  title='Free 30-Day Habit Tracker: Tap a Box Each Day',
  desc='A free online 30-day habit tracker. Track up to three habits, see your streaks and restart after a missed day. Saved only in your browser.',
  main='''<p class="tool-kicker">Habit tracker</p>
<h1 class="tool-title">30 days, one small tap at a time</h1>
<p class="tool-lead">Name up to three small habits. Each day you do one, tap that day’s box. Your tracker is saved only in this browser.</p>
<p id="habit-msg" class="habit-msg" aria-live="polite"></p>
<div id="habit-board" class="habit-board"></div>
<div class="habit-controls">
<label>Start date <input type="date" id="habit-start"></label>
<button type="button" id="habit-print" class="quiz-back">Print</button>
<button type="button" id="habit-clear" class="quiz-back">Start over</button>
</div>''',
  guide='''<h2>How to use the habit tracker</h2>
<ul>
<li><strong>Pick small habits.</strong> “Walk for 10 minutes” is easier to keep than “get fit.” You can grow it later.</li>
<li><strong>Tap today’s box</strong> each time you do the habit. Days in the future stay locked.</li>
<li><strong>Missed a day? Keep going.</strong> One missed day makes little difference in the long run. What matters is coming back the next day.</li>
<li><strong>Your data stays with you.</strong> Everything is saved in this browser only. It is not sent to us. If you clear your browser data or switch devices, the tracker starts fresh.</li>
</ul>
<p>Research on habit formation suggests new daily habits take about 66 days on average to feel automatic, so 30 days is a strong start, not the finish line. For more help, read <a href="/article-how-to-build-self-discipline">how to build self-discipline</a>, or print our <a href="/printables">free habit restart tracker</a>.</p>'''),

 dict(slug='journal-prompts', js='prompts', name='Journal prompts', cta='Get a prompt',
  icon='<path d="M6 3h11a1 1 0 0 1 1 1v16l-3-2-3 2-3-2-3 2V4a1 1 0 0 1 0-1z"></path><path d="M9 8h6M9 12h4"></path>',
  blurb='One gentle writing prompt at a time, for calm, gratitude, clarity or hard days.',
  title='Journal Prompt Generator: 50 Gentle Prompts',
  desc='Get one journal prompt at a time for calm, gratitude, self-kindness, clarity or hard days. Free, simple and private. Great for beginners.',
  main='''<p class="tool-kicker">Journal prompts</p>
<h1 class="tool-title">One question to write about</h1>
<p class="tool-lead">Choose a theme, read the prompt, and write for five minutes. There are no wrong answers.</p>
<fieldset class="breathe-lengths">
<legend>Theme</legend>
<label><input type="radio" name="prompt-theme" value="calm" checked><span>Calm</span></label>
<label><input type="radio" name="prompt-theme" value="gratitude"><span>Gratitude</span></label>
<label><input type="radio" name="prompt-theme" value="kindness"><span>Self-kindness</span></label>
<label><input type="radio" name="prompt-theme" value="clarity"><span>Clarity</span></label>
<label><input type="radio" name="prompt-theme" value="hard"><span>Hard days</span></label>
</fieldset>
<figure class="prompt-card">
<figcaption id="prompt-theme-label" class="tool-kicker">Calm</figcaption>
<blockquote id="prompt-text" class="prompt-text" aria-live="polite"></blockquote>
</figure>
<div class="tool-actions">
<button type="button" id="prompt-next" class="quiz-next">New prompt</button>
<button type="button" id="prompt-copy" class="quiz-back">Copy prompt</button>
</div>''',
  guide='''<h2>How to use journal prompts</h2>
<p>A prompt is a question that gives your writing a starting point, so you are not staring at a blank page. Pick the theme that fits your day, set a timer for five minutes and write whatever comes. Spelling and grammar do not matter. Nobody else needs to read it.</p>
<ul>
<li><strong>Calm:</strong> for busy, anxious or overthinking days.</li>
<li><strong>Gratitude:</strong> to notice what is going right.</li>
<li><strong>Self-kindness:</strong> when you are being hard on yourself.</li>
<li><strong>Clarity:</strong> when you need to decide what matters.</li>
<li><strong>Hard days:</strong> to get heavy feelings out of your head and onto paper.</li>
</ul>
<p>New to journaling? Read <a href="/article-how-to-start-journaling">how to start journaling</a>. If writing brings up feelings that are too much to handle alone, talk to someone you trust or a professional.</p>'''),
]


def esc(s):
    return html.escape(s, quote=True)


def build_page(tpl, t):
    url = SITE + t['slug']
    p = tpl
    p = re.sub(r'<title>.*?</title>', f'<title>{esc(t["title"])}</title>', p, count=1, flags=re.S)
    p = re.sub(r'<meta name="description" content="[^"]*">', f'<meta name="description" content="{esc(t["desc"])}">', p, count=1)
    p = p.replace(SITE + 'breathe"', url + '"')
    p = re.sub(r'<meta property="og:title" content="[^"]*">', f'<meta property="og:title" content="{esc(t["title"])}">', p, count=1)
    p = re.sub(r'<meta property="og:description" content="[^"]*">', f'<meta property="og:description" content="{esc(t["desc"])}">', p, count=1)
    m = re.search(r'<script type="application/ld\+json">(.*?)</script>', p, re.S)
    data = json.loads(m.group(1))
    app = data['@graph'][0]
    app.update(name=f'{t["name"]} | Life Track Mind', url=url, description=t['desc'])
    p = p[:m.start(1)] + json.dumps(data, ensure_ascii=False) + p[m.end(1):]
    main = (f'<main class="tool-page">\n<div class="tool-wrap tool-center">\n{t["main"]}\n'
            f'<section class="prose tool-guide" style="margin-top:32px">\n{t["guide"]}\n</section>\n</div>\n</main>')
    p = re.sub(r'<main.*?</main>', lambda _: main, p, count=1, flags=re.S)
    p = re.sub(r'<script src="js/breathe\.js\?v=\d+" defer></script>', f'<script src="js/{t["js"]}.js?v=27" defer></script>', p)
    return p


def main():
    tpl = (ROOT / 'breathe.html').read_text()
    for t in TOOLS:
        (ROOT / f'{t["slug"]}.html').write_text(build_page(tpl, t))
        print('page', t['slug'])

    idx = (ROOT / 'index.html').read_text()
    anchor = '<a href="/games" style="font-weight: 600; padding: 10px 0">'
    end = idx.index('</article>', idx.index(anchor)) + len('</article>')
    cards = ''.join('\n' + CARD.format(**t) for t in TOOLS if f'href="/{t["slug"]}"' not in idx)
    idx = idx[:end] + cards + idx[end:]
    (ROOT / 'index.html').write_text(idx)

    sm = (ROOT / 'sitemap.xml').read_text()
    for t in TOOLS:
        loc = f'<loc>{SITE}{t["slug"]}</loc>'
        if loc not in sm:
            sm = sm.replace('</urlset>', f'  <url>{loc}<lastmod>{DATE}</lastmod></url>\n</urlset>')
    (ROOT / 'sitemap.xml').write_text(sm)
    subprocess.run([sys.executable, str(ROOT / 'scripts/seo_tidy.py')], check=True, cwd=ROOT)


if __name__ == '__main__':
    main()
