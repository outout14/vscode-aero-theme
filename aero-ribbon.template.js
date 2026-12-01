// Aero ribbon: Office 2007-style orb + text tabs in the window title bar,
// replacing the activity bar ("workbench.activityBar.location": "hidden").
// Generated into aero-ribbon.js by build.py; loaded by Custom CSS and JS Loader.
//
// Each tab sends a hidden ctrl+alt+cmd(+shift)+F<n> chord; keybindings.json maps those to
// view commands (see keybindings.aero.json). Clicking the active tab again
// hides the sidebar, like the real activity bar.
(function () {
  const ITEMS = /*ITEMS*/[];
  const ORB = /*ORB*/null;
  const TOGGLE = /*TOGGLE*/'';
  const TRAFFIC_LIGHTS = 78; // px reserved for the macOS window buttons

  // chord = { code: 'F5', keyCode: 116, mods: ['ctrl', 'alt', 'cmd'] }
  function press(chord) {
    const target = document.activeElement || document.body;
    for (const type of ['keydown', 'keyup']) {
      const ev = new KeyboardEvent(type, {
        key: chord.code, code: chord.code,
        ctrlKey: chord.mods.includes('ctrl'), shiftKey: chord.mods.includes('shift'),
        altKey: chord.mods.includes('alt'), metaKey: chord.mods.includes('cmd'),
        bubbles: true, cancelable: true, composed: true,
      });
      Object.defineProperty(ev, 'keyCode', { get: () => chord.keyCode });
      Object.defineProperty(ev, 'which', { get: () => chord.keyCode });
      target.dispatchEvent(ev);
    }
  }

  function activeView() {
    const sidebar = document.querySelector('.monaco-workbench .part.sidebar');
    if (!sidebar || !sidebar.offsetWidth) return null;
    for (const c of sidebar.querySelectorAll('.content > .composite')) {
      if (c.offsetWidth && getComputedStyle(c).display !== 'none') return c.id;
    }
    return null;
  }

  function clickable(el, letterFor) {
    el.addEventListener('mousedown', (e) => e.preventDefault()); // keep editor focus
    el.addEventListener('click', () => press(letterFor()));
    return el;
  }

  function tab(item) {
    const t = document.createElement('div');
    t.className = 'aero-ribbon-tab';
    t.title = item.label;
    t.textContent = item.text;
    t.dataset.view = item.view || '';
    return clickable(t, () => (item.view && activeView() === item.view ? TOGGLE : item.key));
  }

  function build() {
    const host = document.querySelector('.monaco-workbench .part.titlebar .titlebar-left');
    if (!host || document.getElementById('aero-ribbon')) return;
    const ribbon = document.createElement('div');
    ribbon.id = 'aero-ribbon';

    const orb = document.createElement('div');
    orb.className = 'aero-ribbon-orb';
    orb.title = ORB.label;
    clickable(orb, () => ORB.key);

    const tabs = document.createElement('div');
    tabs.className = 'aero-ribbon-tabs';
    const tail = document.createElement('div');
    tail.className = 'aero-ribbon-tabs aero-ribbon-tail';
    for (const item of ITEMS) (item.tail ? tail : tabs).appendChild(tab(item));

    ribbon.append(orb, tabs, tail);
    host.appendChild(ribbon);
  }

  function placeAfterTrafficLights() {
    const ribbon = document.getElementById('aero-ribbon');
    if (!ribbon || ribbon.classList.contains('aero-ribbon-off')) return;
    const fullscreen = !!document.querySelector('.monaco-workbench.fullscreen');
    const want = fullscreen ? 6 : TRAFFIC_LIGHTS;
    const current = parseFloat(ribbon.style.marginLeft) || 0;
    const left = ribbon.getBoundingClientRect().left - current;
    const margin = Math.max(0, want - left);
    if (Math.abs(margin - current) > 0.5) ribbon.style.marginLeft = margin + 'px';
  }

  // Only show the ribbon when the activity bar is hidden, so switching is just
  // View > Appearance > Activity Bar Position (Default <-> Hidden).
  function activityBarShown() {
    const bar = document.querySelector('.monaco-workbench .part.activitybar');
    return !!(bar && bar.offsetWidth);
  }

  function sync() {
    build();
    const ribbon = document.getElementById('aero-ribbon');
    if (ribbon) {
      const off = activityBarShown();
      ribbon.classList.toggle('aero-ribbon-off', off); // title bar layout rules key off this
      ribbon.style.display = off ? 'none' : '';
    }
    placeAfterTrafficLights();
    const view = activeView();
    for (const t of document.querySelectorAll('#aero-ribbon .aero-ribbon-tab')) {
      t.classList.toggle('checked', !!t.dataset.view && t.dataset.view === view);
    }
  }

  // The workbench renders asynchronously and can rebuild the title bar.
  setInterval(sync, 300);
})();
