(function () {
  document.documentElement.classList.add('js-enabled');

  const ensureToastHost = () => {
    let host = document.querySelector('.toast-host');
    if (!host) {
      host = document.createElement('div');
      host.className = 'toast-host';
      document.body.appendChild(host);
    }
    return host;
  };

  const showToast = (message, tone) => {
    const host = ensureToastHost();
    const toast = document.createElement('div');
    toast.className = `toast ${tone || 'success'}`;
    toast.textContent = message;
    host.appendChild(toast);
    requestAnimationFrame(() => toast.classList.add('show'));
    setTimeout(() => {
      toast.classList.remove('show');
      setTimeout(() => toast.remove(), 250);
    }, 2400);
  };

  window.WellNestToast = { show: showToast };

  const params = new URLSearchParams(window.location.search);
  const toastMessage = params.get('toast');
  if (toastMessage) {
    showToast(toastMessage, params.get('tone') || 'success');
  }

  const revealTargets = document.querySelectorAll('.wn-card, .wn-glass-card, .wn-btn-primary, .wn-btn-outline, .wn-btn-coral, .nav-link');
  revealTargets.forEach((el, index) => {
    el.classList.add('reveal-item');
    el.style.animationDelay = `${Math.min(index * 70, 700)}ms`;
    requestAnimationFrame(() => {
      el.classList.add('is-visible');
    });
  });

  const header = document.querySelector('header');
  if (header) header.classList.add('page-fade');

  const notifToggle = document.getElementById('notif-toggle');
  const notifPanel = document.getElementById('notif-panel');

  if (notifToggle && notifPanel) {
    notifToggle.addEventListener('click', function () {
      notifPanel.classList.toggle('hidden');
    });
    document.addEventListener('click', function (evt) {
      const target = evt.target;
      if (!target.closest('#notif-toggle') && !target.closest('#notif-panel')) {
        notifPanel.classList.add('hidden');
      }
    });
  }

  const orb = document.getElementById('nesti-orb');
  const drawer = document.getElementById('nesti-drawer');
  const overlay = document.getElementById('nesti-drawer-overlay');
  const close = document.getElementById('nesti-close');

  function closeDrawer() {
    if (drawer) drawer.classList.add('hidden');
    if (overlay) overlay.classList.add('hidden');
  }

  if (orb && drawer && overlay) {
    orb.addEventListener('click', function () {
      drawer.classList.remove('hidden');
      overlay.classList.remove('hidden');
      drawer.classList.add('page-fade');
    });
  }

  if (overlay) overlay.addEventListener('click', closeDrawer);
  if (close) close.addEventListener('click', closeDrawer);
})();
