// One reading preference across chapters. Never rewrite highlighted code or clipboard text.
(() => {
  const key = 'IntroPhysics.codeWrap';
  function install() {
    const blocks = document.querySelectorAll('.cell_input .highlight pre, .highlight-ipython3 pre, .highlight-python pre');
    if (!blocks.length) return;
    let wrap = true;
    try { wrap = localStorage.getItem(key) !== 'off'; } catch {}
    const buttons = [];
    function apply() {
      document.documentElement.classList.toggle('etamu-wrap', wrap);
      for (const button of buttons) {
        button.setAttribute('aria-pressed', String(wrap));
        button.title = wrap ? 'Turn off line wrapping' : 'Wrap lines to fit the cell';
      }
    }
    for (const pre of blocks) {
      const box = pre.closest('.highlight');
      if (!box || box.classList.contains('etamu-code')) continue;
      box.classList.add('etamu-code');
      const button = document.createElement('button');
      button.type = 'button';
      button.className = 'etamu-wrap-button';
      button.textContent = 'Wrap';
      button.setAttribute('aria-label', 'Wrap code lines in all cells');
      button.addEventListener('click', () => {
        wrap = !wrap;
        apply();
        try { localStorage.setItem(key, wrap ? 'on' : 'off'); } catch {}
      });
      box.append(button);
      buttons.push(button);
    }
    apply();
  }
  if (document.readyState === 'loading') document.addEventListener('DOMContentLoaded', install);
  else install();
})();
