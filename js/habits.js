// 30-day habit tracker: up to three habits, one tap per day. Saved only in this browser.
(function () {
  'use strict';
  var root = document.getElementById('habit-board');
  if (!root) return;
  var startInput = document.getElementById('habit-start');
  var clearBtn = document.getElementById('habit-clear');
  var printBtn = document.getElementById('habit-print');
  var msg = document.getElementById('habit-msg');
  var KEY = 'ltm-habits', DAYS = 30;

  function iso(d) { return d.getFullYear() + '-' + String(d.getMonth() + 1).padStart(2, '0') + '-' + String(d.getDate()).padStart(2, '0'); }
  function blank() { return { start: iso(new Date()), habits: [{ name: '', done: [] }, { name: '', done: [] }, { name: '', done: [] }] }; }
  var state;
  try { state = JSON.parse(localStorage.getItem(KEY)) || blank(); } catch (e) { state = blank(); }
  function save() { try { localStorage.setItem(KEY, JSON.stringify(state)); } catch (e) { /* storage off */ } }

  function dayIndexToday() {
    var s = new Date(state.start + 'T00:00:00'), t = new Date(); t.setHours(0, 0, 0, 0);
    return Math.round((t - s) / 86400000);
  }
  function streak(done, upto) {
    var n = 0;
    for (var i = Math.min(upto, DAYS - 1); i >= 0; i--) { if (done.indexOf(i) >= 0) n++; else if (i === upto) continue; else break; }
    return n;
  }
  function render() {
    root.innerHTML = '';
    startInput.value = state.start;
    var todayIdx = dayIndexToday();
    var total = 0, missedYesterday = false;
    state.habits.forEach(function (h, hi) {
      var box = document.createElement('section'); box.className = 'habit';
      var name = document.createElement('input');
      name.type = 'text'; name.className = 'habit-name'; name.maxLength = 40;
      name.placeholder = ['Habit 1, e.g. 10-minute walk', 'Habit 2, e.g. read 5 pages', 'Habit 3 (optional)'][hi];
      name.value = h.name; name.setAttribute('aria-label', 'Habit ' + (hi + 1) + ' name');
      name.addEventListener('input', function () { h.name = name.value; save(); });
      box.appendChild(name);
      var grid = document.createElement('div'); grid.className = 'habit-grid';
      for (var d = 0; d < DAYS; d++) {
        var b = document.createElement('button');
        b.type = 'button'; b.className = 'habit-day';
        var on = h.done.indexOf(d) >= 0;
        if (on) b.classList.add('is-done');
        if (d === todayIdx) b.classList.add('is-today');
        if (d > todayIdx) b.disabled = true;
        b.textContent = d + 1;
        b.setAttribute('aria-pressed', on ? 'true' : 'false');
        b.setAttribute('aria-label', 'Day ' + (d + 1) + (on ? ', done' : ''));
        b.addEventListener('click', (function (day) {
          return function () {
            var i = h.done.indexOf(day);
            if (i >= 0) h.done.splice(i, 1); else h.done.push(day);
            save(); render();
          };
        })(d));
        grid.appendChild(b);
      }
      box.appendChild(grid);
      var info = document.createElement('p'); info.className = 'tool-note habit-info';
      var s = streak(h.done, todayIdx);
      info.textContent = h.done.length + ' of ' + DAYS + ' days' + (s > 1 ? ' · ' + s + '-day streak' : '');
      box.appendChild(info);
      root.appendChild(box);
      total += h.done.length;
      if (h.name && todayIdx > 0 && h.done.indexOf(todayIdx - 1) < 0 && h.done.length) missedYesterday = true;
    });
    if (todayIdx >= DAYS) msg.textContent = 'Your 30 days are done. Look back at what worked, then start a new month with a new date.';
    else if (missedYesterday) msg.textContent = 'Missed a day? That is normal. Just tick today. One missed day does not undo your progress.';
    else if (total === 0) msg.textContent = 'Name a small habit, then tap today’s box each time you do it.';
    else msg.textContent = 'Day ' + Math.max(1, todayIdx + 1) + ' of 30. Keep it small and keep going.';
  }

  startInput.addEventListener('change', function () { if (startInput.value) { state.start = startInput.value; save(); render(); } });
  clearBtn.addEventListener('click', function () { state = blank(); save(); render(); });
  printBtn.addEventListener('click', function () { window.print(); });
  render();
})();
