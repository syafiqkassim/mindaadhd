// Focus mode: show one section at a time.
(() => {
  const root = document.documentElement;
  const parts = [...document.querySelectorAll('.part')];
  const pager = document.getElementById('pager');
  const count = document.getElementById('count');
  const [back, next] = pager.querySelectorAll('[data-step]');
  let at = 0;

  function show(i) {
    at = i;
    parts.forEach((p, n) => p.classList.toggle('on', n === i));
    count.textContent = `${i + 1} ${count.dataset.of} ${parts.length}`;
    back.disabled = i === 0;
    next.disabled = i === parts.length - 1;
    parts[i].focus({ preventScroll: true });
    parts[i].scrollIntoView();
  }
  function leave(target) {
    root.classList.remove('focus');
    pager.hidden = true;
    target.focus({ preventScroll: true });
    target.scrollIntoView();
  }

  document.getElementById('focus-start').hidden = false;
  document.addEventListener('click', (e) => {
    const b = e.target.closest('button');
    if (b?.dataset.focus === 'on') { root.classList.add('focus'); pager.hidden = false; show(0); }
    else if (b?.dataset.focus === 'off') leave(parts[at]);
    else if (b?.dataset.step) show(at + Number(b.dataset.step));
    // Source links point at a list that focus mode hides, so leave focus mode first.
    else if (root.classList.contains('focus') && e.target.closest('sup a')) {
      root.classList.remove('focus'); pager.hidden = true;
    }
  });
})();
