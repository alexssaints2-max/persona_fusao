// Vira a carta de tarô e mostra o personagem no verso.
document.querySelectorAll('.flip').forEach(function (b) {
  function virar(v) { b.classList.toggle('virada', v); b.setAttribute('aria-pressed', v ? 'true' : 'false'); }
  b.addEventListener('click', function () { virar(!b.classList.contains('virada')); });
  var calmo = window.matchMedia && matchMedia('(prefers-reduced-motion: reduce)').matches;
  if (b.classList.contains('tem-retrato') && b.dataset.auto !== 'nao' && !calmo) setTimeout(function () { virar(true); }, 1200);
});
