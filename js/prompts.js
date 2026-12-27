// Journal prompt generator: one gentle prompt at a time, by theme. Nothing is stored.
(function () {
  'use strict';
  var box = document.getElementById('prompt-text');
  if (!box) return;
  var themes = document.querySelectorAll('input[name="prompt-theme"]');
  var next = document.getElementById('prompt-next');
  var copy = document.getElementById('prompt-copy');
  var label = document.getElementById('prompt-theme-label');

  var P = {
    calm: ['What is one thing that is weighing on me right now? What part of it can I control?',
      'If my worry could talk, what would it say? What would I say back, kindly?',
      'What does my body feel like right now? Where am I holding tension?',
      'What is one thing I can let go of today, even just for tonight?',
      'Describe a place where I feel completely safe and calm.',
      'What would I tell a friend who felt the way I feel today?',
      'What am I trying to predict that I cannot know yet?',
      'Which thought kept coming back today? Is it a fact or a story?',
      'What helped me feel calmer the last time I was stressed?',
      'What can wait until tomorrow?'],
    gratitude: ['What are three small things that went right today?',
      'Who made my life a little easier this week? How?',
      'What is something I usually take for granted that I am glad to have?',
      'What made me smile or laugh recently?',
      'What is one thing about my home that I appreciate?',
      'Which skill or strength of mine helped me today?',
      'What is a simple pleasure I enjoyed this week?',
      'Who is someone I have not thanked yet? What would I say?',
      'What is something my body did for me today?',
      'What is a hard time I got through that I am grateful for now?'],
    kindness: ['What did I do well today, even if it was small?',
      'What would I say to myself if I spoke like a good friend?',
      'What mistake am I still carrying? What did I learn from it?',
      'What do I need more of right now: rest, connection, fun or quiet?',
      'Which unfair rule do I hold myself to that I would never hold others to?',
      'How have I grown in the last year?',
      'What is one way I can take care of myself tomorrow?',
      'What does “good enough” look like today?',
      'What part of me deserves more patience?',
      'Write a short note of encouragement to my future self.'],
    clarity: ['What matters most to me this month? Why?',
      'If I could only finish one thing this week, what would it be?',
      'What am I saying yes to that I want to say no to?',
      'What would a calm, wise version of me decide here?',
      'What is one small step I keep putting off? What is stopping me?',
      'What does a good day look like for me, from morning to night?',
      'What am I comparing myself to? Is it a fair comparison?',
      'What do I want more of in my life, and what do I want less of?',
      'What is the next right step, not the whole plan?',
      'What would I do if I trusted myself more?'],
    hard: ['What is the hardest part of today? I can write it out without fixing it.',
      'What do I wish someone understood about how I feel?',
      'What has helped me get through hard days before?',
      'Who could I reach out to, even with a short message?',
      'What is one tiny thing that would make the next hour easier?',
      'What am I feeling right now? Can I name it in one word?',
      'What would I need to hear today?',
      'What is still okay, even now?',
      'What can I take off my plate this week?',
      'What is one thing I am looking forward to, however small?']
  };
  var NAMES = { calm: 'Calm', gratitude: 'Gratitude', kindness: 'Self-kindness', clarity: 'Clarity', hard: 'Hard days' };
  var last = '';

  function theme() { for (var i = 0; i < themes.length; i++) if (themes[i].checked) return themes[i].value; return 'calm'; }
  function show() {
    var t = theme(), list = P[t], p;
    do { p = list[Math.floor(Math.random() * list.length)]; } while (p === last && list.length > 1);
    last = p;
    box.textContent = p;
    label.textContent = NAMES[t];
    copy.textContent = 'Copy prompt';
  }
  next.addEventListener('click', show);
  for (var i = 0; i < themes.length; i++) themes[i].addEventListener('change', show);
  copy.addEventListener('click', function () {
    var done = function () { copy.textContent = 'Copied'; };
    if (navigator.clipboard) navigator.clipboard.writeText(box.textContent).then(done, function () {});
  });
  show();
})();
