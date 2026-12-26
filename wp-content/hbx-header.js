/* HBX Solar navigation — Brand V4.0
   Mega-menu + mobile accordion + sticky shadow.
   Independent of the theme: never modifies body/html styles or intercepts URLs. */
(function () {
  document.querySelectorAll('.hbx-header').forEach(function (header) {
    var toggle = header.querySelector('.hbx-header__toggle');
    var mobile = window.matchMedia('(max-width: 1120px)');

    function closeAll(restoreFocus) {
      header.classList.remove('hbx-header--open');
      if (mobile.matches) {
        header.querySelectorAll('.hbx-has-mega').forEach(function (li) {
          li.classList.remove('hbx-mega-open');
          var trigger = li.querySelector(':scope > a');
          if (trigger) trigger.setAttribute('aria-expanded', 'false');
        });
      }
      if (toggle) {
        toggle.setAttribute('aria-expanded', 'false');
        toggle.setAttribute('aria-label', 'Open navigation');
        if (restoreFocus) toggle.focus();
      }
    }

    header.classList.add('hbx-header--ready');

    /* Highlight the nav item matching the current route. */
    (function () {
      var norm = function (p) {
        return (p || '/').replace(/index\.html?$/i, '').replace(/\/+$/, '/') || '/';
      };
      var here = norm(location.pathname);
      header.querySelectorAll('.hbx-header__links > li > a').forEach(function (a) {
        var path;
        try { path = norm(new URL(a.getAttribute('href'), location.origin).pathname); } catch (e) { return; }
        if (path === here) a.setAttribute('aria-current', 'page');
      });
    })();

    if (toggle) {
      toggle.addEventListener('click', function () {
        var open = toggle.getAttribute('aria-expanded') !== 'true';
        header.classList.toggle('hbx-header--open', open);
        toggle.setAttribute('aria-expanded', String(open));
        toggle.setAttribute('aria-label', open ? 'Close navigation' : 'Open navigation');
      });
    }

    /* Mega-menu triggers: toggle accordion on mobile, follow the link on desktop. */
    header.querySelectorAll('.hbx-has-mega > a').forEach(function (trigger) {
      trigger.setAttribute('aria-haspopup', 'true');
      trigger.setAttribute('aria-expanded', 'false');
      trigger.addEventListener('click', function (event) {
        if (!mobile.matches) return; // desktop: hover handles the panel, link navigates
        event.preventDefault();
        var li = trigger.parentElement;
        var willOpen = !li.classList.contains('hbx-mega-open');
        header.querySelectorAll('.hbx-has-mega').forEach(function (other) {
          other.classList.remove('hbx-mega-open');
          var otherTrigger = other.querySelector(':scope > a');
          if (otherTrigger) otherTrigger.setAttribute('aria-expanded', 'false');
        });
        li.classList.toggle('hbx-mega-open', willOpen);
        trigger.setAttribute('aria-expanded', String(willOpen));
      });
    });

    header.querySelectorAll('a').forEach(function (link) {
      if (link.matches('.hbx-has-mega > a')) return;
      link.addEventListener('click', function () { closeAll(false); });
    });

    document.addEventListener('keydown', function (event) {
      if (event.key === 'Escape' && (header.classList.contains('hbx-header--open') || header.querySelector('.hbx-mega-open'))) {
        closeAll(true);
      }
    });
    document.addEventListener('click', function (event) {
      if (!header.contains(event.target)) closeAll(false);
    });

    mobile.addEventListener('change', function () { closeAll(false); });
    window.addEventListener('pageshow', function (event) { if (event.persisted) closeAll(false); });

    /* Sticky shadow */
    var onScroll = function () {
      var stuck = (window.pageYOffset || document.documentElement.scrollTop || 0) > 8;
      header.classList.toggle('hbx-header--stuck', stuck);
    };
    onScroll();
    window.addEventListener('scroll', onScroll, { passive: true });
  });
})();
