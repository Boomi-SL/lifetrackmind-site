// Focus timer: work for a set time, then take a short break. Rounds done today
// are kept only in this browser.
(function () {
  'use strict';
  var display = document.getElementById('focus-time');
  if (!display) return;
  var phaseText = document.getElementById('focus-phase');
  var toggle = document.getElementById('focus-toggle');
  var reset = document.getElementById('focus-reset');
  var skip = document.getElementById('focus-skip');
  var roundsText = document.getElementById('focus-rounds');
  var ring = document.getElementById('focus-ring');
  var presets = document.querySelectorAll('input[name="focus-preset"]');
  var soundBox = document.getElementById('focus-sound');
  var baseTitle = document.title;
  var KEY = 'ltm-focus';

  var mode = 'focus', remaining = 0, total = 0, timer = null, endAt = 0;

  function preset() {
    for (var i = 0; i < presets.length; i++) if (presets[i].checked) return presets[i].value.split('-').map(Number);
    return [25, 5];
  }
  function today() { var d = new Date(); return d.getFullYear() + '-' + (d.getMonth() + 1) + '-' + d.getDate(); }
  function load() { try { var s = JSON.parse(localStorage.getItem(KEY) || '{}'); return s.day === today() ? s : { day: today(), rounds: 0 }; } catch (e) { return { day: today(), rounds: 0 }; } }
  function save(s) { try { localStorage.setItem(KEY, JSON.stringify(s)); } catch (e) { /* storage off */ } }
  function fmt(sec) { var m = Math.floor(sec / 60), s = sec % 60; return (m < 10 ? '0' : '') + m + ':' + (s < 10 ? '0' : '') + s; }

  function showRounds() {
    var n = load().rounds;
    roundsText.textContent = n === 0 ? 'No focus rounds yet today.' : 'Focus rounds today: ' + n + (n >= 4 ? '. Great work. Consider a longer break.' : '.');
  }
  function paint() {
    display.textContent = fmt(remaining);
    phaseText.textContent = mode === 'focus' ? 'Focus' : 'Break';
    document.body.classList.toggle('focus-on-break', mode === 'break');
    var frac = total ? 1 - remaining / total : 0;
    ring.style.setProperty('--p', (frac * 360).toFixed(1) + 'deg');
    document.title = timer ? fmt(remaining) + ' · ' + (mode === 'focus' ? 'Focus' : 'Break') : baseTitle;
  }
  function setMode(m) {
    mode = m;
    var p = preset();
    total = remaining = (m === 'focus' ? p[0] : p[1]) * 60;
    paint();
  }
  function chime() {
    if (!soundBox.checked) return;
    try {
      var ctx = new (window.AudioContext || window.webkitAudioContext)();
      [0, 0.35].forEach(function (t, i) {
        var o = ctx.createOscillator(), g = ctx.createGain();
        o.frequency.value = i ? 660 : 523; o.type = 'sine';
        g.gain.setValueAtTime(0.0001, ctx.currentTime + t);
        g.gain.exponentialRampToValueAtTime(0.2, ctx.currentTime + t + 0.05);
        g.gain.exponentialRampToValueAtTime(0.0001, ctx.currentTime + t + 1.2);
        o.connect(g); g.connect(ctx.destination); o.start(ctx.currentTime + t); o.stop(ctx.currentTime + t + 1.3);
      });
    } catch (e) { /* no audio */ }
  }
  function finish() {
    chime();
    if (mode === 'focus') { var s = load(); s.rounds += 1; save(s); showRounds(); setMode('break'); }
    else setMode('focus');
    start();
  }
  function tick() {
    remaining = Math.max(0, Math.round((endAt - Date.now()) / 1000));
    paint();
    if (remaining <= 0) { stop(); finish(); }
  }
  function start() {
    endAt = Date.now() + remaining * 1000;
    timer = setInterval(tick, 250);
    toggle.textContent = 'Pause';
    reset.hidden = false; skip.hidden = false;
    paint();
  }
  function stop() { clearInterval(timer); timer = null; toggle.textContent = 'Start'; paint(); }

  toggle.addEventListener('click', function () { if (timer) stop(); else start(); });
  reset.addEventListener('click', function () { stop(); setMode('focus'); reset.hidden = true; skip.hidden = true; });
  skip.addEventListener('click', function () { var was = !!timer; stop(); setMode(mode === 'focus' ? 'break' : 'focus'); if (was) start(); });
  for (var i = 0; i < presets.length; i++) presets[i].addEventListener('change', function () { if (!timer) setMode(mode); });

  setMode('focus');
  showRounds();
})();
