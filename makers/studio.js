// Maker studio: four tabs and a price calculator. Nothing is stored or sent.
(function () {
  var tabs = document.querySelectorAll('[data-go]'), panes = document.querySelectorAll('[data-tab]');
  function show(k) {
    panes.forEach(function (p) { p.hidden = p.getAttribute('data-tab') !== k; });
    tabs.forEach(function (t) {
      var on = t.getAttribute('data-go') === k;
      t.style.background = on ? '#2C5A60' : '#FFFFFF';
      t.style.color = on ? '#FFFFFF' : '#2C5A60';
      t.setAttribute('aria-selected', on ? 'true' : 'false');
    });
  }
  tabs.forEach(function (t) { t.addEventListener('click', function () { show(t.getAttribute('data-go')); }); });
  show('sell');
  var price = document.getElementById('price');
  function calc() {
    var p = parseFloat(price.value); if (!(p > 0)) { p = 0; }
    document.getElementById('gets').textContent = (p * 0.88).toFixed(2);
    document.getElementById('keeps').textContent = (p * 0.108).toFixed(2);
    document.getElementById('given').textContent = (p * 0.012).toFixed(2);
  }
  price.addEventListener('input', calc); calc();
})();
