/* HBX TitaniumMount™ X2 — mobile accordion for technical feature cards.
   Desktop shows every card expanded (CSS); this only drives the small-screen
   expand/collapse behaviour and keeps aria-expanded in sync. */
(function () {
  var mq = window.matchMedia('(max-width:900px)');

  function setOpen(card, open) {
    card.classList.toggle('is-open', open);
    var btn = card.querySelector('.hbx-tm__cardhead');
    if (btn) btn.setAttribute('aria-expanded', open ? 'true' : 'false');
  }

  var cards = document.querySelectorAll('.hbx-tm__card');
  cards.forEach(function (card) {
    var btn = card.querySelector('.hbx-tm__cardhead');
    if (!btn) return;
    btn.addEventListener('click', function () {
      if (mq.matches) setOpen(card, !card.classList.contains('is-open'));
    });
  });

  document.querySelectorAll('.hbx-tm__hot').forEach(function (hot) {
    hot.addEventListener('click', function () {
      var id = (hot.getAttribute('href') || '').slice(1);
      var card = id && document.getElementById(id);
      if (card && mq.matches) {
        cards.forEach(function (c) { setOpen(c, false); });
        setOpen(card, true);
      }
    });
  });
})();
