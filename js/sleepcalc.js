// Sleep calculator: suggests bedtimes or wake-up times using average 90-minute
// sleep cycles plus about 15 minutes to fall asleep. Nothing is stored.
(function () {
  'use strict';
  var form = document.getElementById('sleep-form');
  if (!form) return;
  var wakeInput = document.getElementById('sleep-wake');
  var out = document.getElementById('sleep-results');
  var nowBtn = document.getElementById('sleep-now');
  var CYCLE = 90, FALL = 15, CHOICES = [6, 5, 4];

  function fmt(d) { return d.toLocaleTimeString([], { hour: 'numeric', minute: '2-digit' }); }
  function hours(c) { var m = c * CYCLE; return (m / 60) + ' hours'; }
  function render(title, rows, note) {
    out.innerHTML = '';
    var h = document.createElement('h2'); h.className = 'sleep-results-title'; h.textContent = title; out.appendChild(h);
    var ul = document.createElement('ul'); ul.className = 'sleep-times';
    rows.forEach(function (r, i) {
      var li = document.createElement('li'); li.className = 'sleep-time' + (i === 0 ? ' is-best' : '');
      var t = document.createElement('strong'); t.textContent = fmt(r.time);
      var s = document.createElement('span'); s.textContent = r.cycles + ' cycles · ' + hours(r.cycles) + ' of sleep' + (r.cycles >= 5 ? '' : ' (short night)');
      li.appendChild(t); li.appendChild(s); ul.appendChild(li);
    });
    out.appendChild(ul);
    var p = document.createElement('p'); p.className = 'tool-note'; p.textContent = note; out.appendChild(p);
    out.hidden = false;
    out.scrollIntoView({ behavior: 'smooth', block: 'nearest' });
  }

  form.addEventListener('submit', function (e) {
    e.preventDefault();
    if (!wakeInput.value) { wakeInput.focus(); return; }
    var parts = wakeInput.value.split(':').map(Number);
    var wake = new Date(); wake.setHours(parts[0], parts[1], 0, 0);
    if (wake <= new Date()) wake.setDate(wake.getDate() + 1);
    var rows = CHOICES.map(function (c) { return { cycles: c, time: new Date(wake - (c * CYCLE + FALL) * 60000) }; });
    render('To wake up at ' + fmt(wake) + ', try going to bed at:', rows,
      'These times include about 15 minutes to fall asleep. Most adults need at least 7 hours, so 5 or 6 cycles is the best choice for most nights.');
  });

  nowBtn.addEventListener('click', function () {
    var now = new Date();
    var rows = CHOICES.map(function (c) { return { cycles: c, time: new Date(now.getTime() + (c * CYCLE + FALL) * 60000) }; });
    render('If you go to bed now, try waking up at:', rows,
      'Waking near the end of a cycle may help you feel less groggy. Cycles vary from person to person, so treat these as a starting point.');
  });
})();
