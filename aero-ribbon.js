// Aero ribbon: Office 2007-style orb + text tabs in the window title bar,
// replacing the activity bar ("workbench.activityBar.location": "hidden").
// Generated into aero-ribbon.js by build.py; loaded by Custom CSS and JS Loader.
//
// Each tab sends a hidden ctrl+alt+cmd(+shift)+F<n> chord; keybindings.json maps those to
// view commands (see keybindings.aero.json). Clicking the active tab again
// hides the sidebar, like the real activity bar.
(function () {
  const ITEMS = [{"label": "Explorer", "text": "Explorer", "key": {"code": "F1", "keyCode": 112, "mods": ["ctrl", "shift", "alt", "cmd"]}, "view": "workbench.view.explorer", "tail": false}, {"label": "Search", "text": "Search", "key": {"code": "F2", "keyCode": 113, "mods": ["ctrl", "shift", "alt", "cmd"]}, "view": "workbench.view.search", "tail": false}, {"label": "Source Control", "text": "Git", "key": {"code": "F3", "keyCode": 114, "mods": ["ctrl", "shift", "alt", "cmd"]}, "view": "workbench.view.scm", "tail": false}, {"label": "Run and Debug", "text": "Debug", "key": {"code": "F4", "keyCode": 115, "mods": ["ctrl", "shift", "alt", "cmd"]}, "view": "workbench.view.debug", "tail": false}, {"label": "Extensions", "text": "Extensions", "key": {"code": "F5", "keyCode": 116, "mods": ["ctrl", "shift", "alt", "cmd"]}, "view": "workbench.view.extensions", "tail": false}, {"label": "Remote Explorer", "text": "Remote", "key": {"code": "F6", "keyCode": 117, "mods": ["ctrl", "shift", "alt", "cmd"]}, "view": "workbench.view.remote", "tail": false}, {"label": "Claude Code", "text": "Claude", "key": {"code": "F7", "keyCode": 118, "mods": ["ctrl", "shift", "alt", "cmd"]}, "view": "workbench.view.extension.claude-sidebar", "tail": false}, {"label": "Containers", "text": "Containers", "key": {"code": "F8", "keyCode": 119, "mods": ["ctrl", "shift", "alt", "cmd"]}, "view": "workbench.view.extension.containersView", "tail": false}, {"label": "Database", "text": "Database", "key": {"code": "F9", "keyCode": 120, "mods": ["ctrl", "shift", "alt", "cmd"]}, "view": "workbench.view.extension.github-cweijan-mysql", "tail": false}, {"label": "PostgreSQL", "text": "Postgres", "key": {"code": "F10", "keyCode": 121, "mods": ["ctrl", "shift", "alt", "cmd"]}, "view": "workbench.view.extension.postgres-explorer", "tail": false}, {"label": "Python", "text": "Python", "key": {"code": "F11", "keyCode": 122, "mods": ["ctrl", "shift", "alt", "cmd"]}, "view": "workbench.view.extension.python", "tail": false}, {"label": "Terraform", "text": "Terraform", "key": {"code": "F12", "keyCode": 123, "mods": ["ctrl", "shift", "alt", "cmd"]}, "view": "workbench.view.extension.terraform", "tail": false}, {"label": "HCP Terraform", "text": "HCP", "key": {"code": "F13", "keyCode": 124, "mods": ["ctrl", "shift", "alt", "cmd"]}, "view": "workbench.view.extension.terraform-cloud", "tail": false}];
  const ORB = {"label": "Command Palette", "key": {"code": "F14", "keyCode": 125, "mods": ["ctrl", "shift", "alt", "cmd"]}};
  const TOGGLE = {"code": "F15", "keyCode": 126, "mods": ["ctrl", "shift", "alt", "cmd"]};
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
