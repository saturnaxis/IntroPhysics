/* Parent bridge: only same-origin, explicitly marked local frames. */
(() => {
  const frames = () => [...document.querySelectorAll('iframe.etamu-interactive')];
  const sync = frame => {
    if (location.origin === "null") return;
    if (!frame.getClientRects().length || !frame.clientWidth) return;
    const theme = document.documentElement.dataset.theme;
    frame.contentWindow?.postMessage({type: 'etamu:layout', theme: theme === 'dark' || (theme !== 'light' && matchMedia('(prefers-color-scheme: dark)').matches) ? 'dark' : 'light'}, location.origin);
  };
  window.addEventListener('message', event => {
    if (location.origin === "null" || event.origin !== location.origin || event.data?.type !== 'etamu:height') return;
    const frame = frames().find(f => f.contentWindow === event.source);
    const h = event.data.height;
    if (frame && Number.isFinite(h) && h > 0 && frame.clientWidth) {
      const style = getComputedStyle(frame);
      const border = parseFloat(style.borderTopWidth) + parseFloat(style.borderBottomWidth);
      const next = Math.ceil(Math.min(10000, h + border + 2)) + 'px';
      if (frame.style.height !== next) frame.style.height = next;
    }
  });
  const start = () => {
    const list = frames();
    const observer = new ResizeObserver(entries => entries.forEach(e => sync(e.target)));
    list.forEach(f => { observer.observe(f); f.addEventListener('load', () => sync(f)); sync(f); });
    const refresh = () => requestAnimationFrame(() => list.forEach(sync));
    document.addEventListener('change', refresh);
    new MutationObserver(refresh).observe(document.documentElement, {attributes:true, attributeFilter:['data-theme']});
    matchMedia('(prefers-color-scheme: dark)').addEventListener('change', refresh);
  };
  if (document.readyState === 'loading') document.addEventListener('DOMContentLoaded', start); else start();
})();
