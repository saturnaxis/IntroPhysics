/* Include in local activities; wrap content in #etamu-activity. */
(() => {
  const start = () => {
    document.documentElement.dataset.embedded = String(window.parent !== window);
    const root = document.getElementById('etamu-activity');
    if (!root) return;
    const report = () => {
      if (window.parent !== window && location.origin !== "null") window.parent.postMessage({type:'etamu:height', height: Math.ceil(root.getBoundingClientRect().height + root.getBoundingClientRect().top + window.scrollY)}, location.origin);
    };
    window.addEventListener('message', e => {
      if (location.origin === "null" || e.origin !== location.origin || e.source !== window.parent || e.data?.type !== 'etamu:layout') return;
      if (['light','dark'].includes(e.data.theme)) document.documentElement.dataset.theme = e.data.theme;
      requestAnimationFrame(report);
    });
    new ResizeObserver(report).observe(root);
    window.addEventListener('resize', report);
    report();
  };
  if (document.readyState === 'loading') document.addEventListener('DOMContentLoaded', start); else start();
})();
