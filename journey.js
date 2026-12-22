// The complete story remains readable if scripts are disabled.
(() => {
  const figure = document.querySelector('.journey');
  const controls = figure.querySelector('.journey-controls');
  const buttons = controls.querySelectorAll('button');
  const entries = figure.querySelectorAll('li');
  function show(step) {
    figure.dataset.step = String(step + 1);
    buttons.forEach((button, i) => button.setAttribute('aria-pressed', String(i === step)));
    entries.forEach((entry, i) => { entry.hidden = i !== step; });
  }
  buttons.forEach((button, i) => button.addEventListener('click', () => show(i)));
  show(0);
  controls.hidden = false;
})();
