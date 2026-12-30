/* Include in local activities; wrap content in #etamu-activity. */
(() => {
  const start = () => {
    document.documentElement.dataset.embedded = String(window.parent !== window);
    const root = document.getElementById('etamu-activity');
    if (!root) return;
    const compact = true;
    const report = () => {
      const rect = root.getBoundingClientRect();
      const bottom = compact ? Math.max(0, parseFloat(getComputedStyle(root).marginBottom) || 0) + Math.max(0, parseFloat(getComputedStyle(document.body).marginBottom) || 0) : 0;
      if (window.parent !== window && location.origin !== "null") window.parent.postMessage({type:'etamu:height', height: Math.ceil(rect.bottom + window.scrollY + bottom + 2)}, location.origin);
    };
    window.addEventListener('message', e => {
      if (location.origin === "null" || e.origin !== location.origin || e.source !== window.parent || e.data?.type !== 'etamu:layout') return;
      if (['light','dark'].includes(e.data.theme)) document.documentElement.dataset.theme = e.data.theme;
      requestAnimationFrame(report);
    });
    let pending = false;
    const schedule = () => { if (!pending) { pending = true; requestAnimationFrame(() => { pending = false; report(); }); } };
    new ResizeObserver(schedule).observe(root);
    new MutationObserver(schedule).observe(root, {subtree:true, attributes:true, attributeFilter:['hidden']});
    window.addEventListener('resize', report);
    if (compact) {
      window.addEventListener('load', report);
      document.fonts?.ready.then(report);
      root.addEventListener('load', report, true);
    }
    report();
  };
  if (document.readyState === 'loading') document.addEventListener('DOMContentLoaded', start); else start();
})();
