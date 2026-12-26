"""Life Track Tales: true stories of clever ideas, from Charith's Facebook videos.

Add a new tale to TALES (newest last), add its drawings in tales_art.py,
then run:  python3 scripts/add_tales.py
"""

FB_PAGE = 'https://www.facebook.com/profile.php?id=61550543782914'

TALES = [
 dict(
  slug='tale-yakhchal', num=1, date='2026-12-26',
  title='The Yakhchal: how ancient Persia made ice in the desert',
  short='The Yakhchal: ice in the desert',
  seo=('The Yakhchal: How Ancient Persia Made Ice in the Desert',
       'How did people make ice in the desert with no electricity? The true story of the Persian yakhchal, how it worked, and a lesson about small daily progress.'),
  lead='No electricity. No fridge. Just mud, shade, cold nights and a lot of patience.',
  card='How people in the desert made ice without electricity, and what thin nightly layers of ice can teach us about progress.',
  video='https://www.facebook.com/reel/2035358287436980',
  art=['yakhchal-1-desert', 'yakhchal-2-pool', 'yakhchal-3-dome', 'yakhchal-4-summer'],
  alts=['A hot, tired traveler in the desert sun, with a tall mud dome rising beside a village behind him',
        'On a cold winter night under the stars, water freezes in a long shallow pool beside a tall shade wall',
        'A cut-away view of the mud dome, with thick walls, ice blocks stored deep underground and warm air escaping at the top',
        'On a hot summer day, happy villagers share bowls of icy dessert beside the dome'],
  body='''<figure class="story-fig"><img src="assets/stories/{a0}.svg" alt="{t0}" width="1200" height="760"></figure>
<h2>The story</h2>
<p>Imagine walking through the desert in the middle of summer. The sun is fierce, the ground is hot through your sandals, and the air shimmers. Then someone in a small village hands you a cup of water with ice in it.</p>
<p>Ice. In the desert. Hundreds of years before anyone had a refrigerator.</p>
<p>Near the village stands a huge mud dome, shaped a bit like a giant beehive. People called it a <em>yakhchal</em>, which means “ice pit” in Persian. Records suggest people in Persia were storing ice like this as far back as around 400 BCE, and some yakhchals built hundreds of years ago still stand in Iran today.</p>

<figure class="story-fig"><img src="assets/stories/{a1}.svg" alt="{t1}" width="1200" height="760" loading="lazy"></figure>
<h2>Step 1: make ice on winter nights</h2>
<p>Desert days can be hot, but winter nights can drop below freezing. Next to many yakhchals, people dug long, shallow pools, often only 30 to 50 centimeters deep. A tall wall ran along the pool’s south side, sometimes 10 meters high, to keep the low winter sun off the water.</p>
<p>On cold nights, water was let into the pool from a <em>qanat</em>, an underground water channel. Only a thin layer, about 5 to 10 centimeters, was added at a time so it would freeze overnight. The next night, another thin layer went on top. Night by night, the ice grew thicker.</p>
<p>When the ice was ready, workers broke it into blocks and carried them into the dome. In some villages, the ice harvest was a time to celebrate.</p>

<figure class="story-fig"><img src="assets/stories/{a2}.svg" alt="{t2}" width="1200" height="760" loading="lazy"></figure>
<h2>Step 2: keep it cold all summer</h2>
<p>The ice was stored in a deep pit under the dome, where the ground stays cooler. The walls were made of a special mortar called <em>sarooj</em>, a mix of sand, clay, egg whites, lime, goat hair and ash. It resisted both water and heat, and the walls were very thick at the base.</p>
<p>The tall dome shape helped too. Warm air rises, so it collected near the top, away from the ice below. Melted water could drain away so the stored ice stayed dry.</p>

<figure class="story-fig"><img src="assets/stories/{a3}.svg" alt="{t3}" width="1200" height="760" loading="lazy"></figure>
<h2>Step 3: enjoy it when it matters most</h2>
<p>When summer came, the ice was used to keep food fresh, cool drinks and make <em>faloodeh</em>, a traditional Persian frozen dessert made with thin noodles. Months of patient work in the cold paid off in the heat.</p>
<p class="story-pull">The ice was not made in one night. It was made one thin layer at a time.</p>

<h2>What this tale teaches us</h2>
<p>The people who built yakhchals did not have powerful machines. They had cold nights, mud, shade and patience, and they used each one well. They also did not try to freeze a giant block all at once. A deep pool would never have frozen overnight. A thin layer would.</p>
<p>Big goals work the same way. Trying to change everything at once often fails. A small, thin layer of progress, repeated night after night, can build something that lasts through the hardest season. And just like the shade wall, it helps to protect your progress from whatever melts it, whether that is distraction, stress or too much on your plate.</p>

<h2>Three questions for your life</h2>
<ol>
<li>What big goal are you trying to “freeze” all at once? What would one thin layer look like today?</li>
<li>What are your “cold nights”: the times or resources you already have but are not using?</li>
<li>What is melting your progress? What could be your shade wall?</li>
</ol>
<p><a href="brain-dump.html">Write your answers in the brain dump</a></p>
<p class="lesson-keep">Clever solutions often come from using what you already have, a little at a time.</p>''',
  sources=[('Yakhchal', 'Archnet', 'https://archnet.org/sites/6442'),
           ('Yaḵčāl', 'Encyclopaedia Iranica', 'https://iranicaonline.org/articles/yakcal'),
           ('Yakhchāls', 'Atlas Obscura', 'https://www.atlasobscura.com/places/yakhchals'),
           ('Yakhchaal', 'Stony Brook University', 'https://www.stonybrook.edu/commcms/nacil/Iran/architecture/yakhchaal.php'),
           ('Yakhchāl', 'Wikipedia', 'https://en.wikipedia.org/wiki/Yakhch%C4%81l')]),
]
