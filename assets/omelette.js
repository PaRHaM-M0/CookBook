/* Choices are local to this recipe; valid combinations remain shareable. */
(() => {
  const variants = ['classic','shapouri','onion','sausage','fiery'];
  const bases = ['fresh','mother','half'];
  const fats = ['regular','dizi','stock'];
  const url = new URL(location.href);
  let variant = variants.includes(url.searchParams.get('omelette')) ? url.searchParams.get('omelette') : 'classic';
  let base = bases.includes(url.searchParams.get('base')) ? url.searchParams.get('base') : 'fresh';
  let fat = fats.includes(url.searchParams.get('fat')) ? url.searchParams.get('fat') : 'regular';
  // The research's onion recipe specifies its own paste-and-onion base.
  if (variant === 'onion' && base === 'mother') base = 'fresh';
  if (variant !== 'onion' && base === 'half') base = 'fresh';
  if (base !== 'fresh' || ['onion','sausage'].includes(variant)) fat = 'regular';
  const update = (sync) => {
    document.querySelectorAll('[data-variants], [data-bases], [data-fats]').forEach(el => {
      const v = !el.dataset.variants || el.dataset.variants.split(' ').includes(variant);
      const b = !el.dataset.bases || el.dataset.bases.split(' ').includes(base);
      const f = !el.dataset.fats || el.dataset.fats.split(' ').includes(fat);
      el.hidden = !(v && b && f);
    });
    document.querySelectorAll('[data-variant]').forEach(button => {
      const selected = button.dataset.variant === variant;
      button.classList.toggle('active', selected); button.setAttribute('aria-pressed', String(selected));
    });
    document.querySelectorAll('[data-base]').forEach(button => {
      const selected = button.dataset.base === base;
      button.classList.toggle('active', selected); button.setAttribute('aria-pressed', String(selected));
    });
    document.querySelectorAll('[data-fat]').forEach(button => {const selected = button.dataset.fat === fat; button.classList.toggle('active', selected); button.setAttribute('aria-pressed', String(selected));});
    const summary = document.getElementById('choiceSummary');
    const activeVariant = document.querySelector('[data-variant].active');
    const activeBase = [...document.querySelectorAll('[data-base].active')].find(el => !el.closest('[hidden]'));
    const activeFat = [...document.querySelectorAll('[data-fat].active')].find(el => !el.closest('[hidden]'));
    if (summary) summary.textContent = (document.documentElement.lang === 'en' ? 'Path: ' : 'مسیر: ') + [activeVariant, activeBase, activeFat].filter(Boolean).map(el => el.textContent.trim()).join(' · ');
    if (sync) window.CookBookURL.set({omelette: variant === 'classic' ? null : variant, base: base === 'fresh' ? null : base, fat: fat === 'regular' ? null : fat});
  };
  document.querySelectorAll('[data-variant]').forEach(button => button.addEventListener('click', () => {
    variant = button.dataset.variant;
    if (variant === 'onion' && base === 'mother') base = 'fresh';
    if (variant !== 'onion' && base === 'half') base = 'fresh';
    if (base !== 'fresh' || ['onion','sausage'].includes(variant)) fat = 'regular';
    update(true);
  }));
  document.querySelectorAll('[data-base]').forEach(button => button.addEventListener('click', () => {base = button.dataset.base; if (base !== 'fresh') fat = 'regular'; update(true)}));
  document.querySelectorAll('[data-fat]').forEach(button => button.addEventListener('click', () => {fat = button.dataset.fat; update(true)}));
  update(false);
})();
