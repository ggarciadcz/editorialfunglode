/* Pone la versión elegida la última vez, antes de pintar la página. Solo para la maqueta */
try {
  if (localStorage.getItem('version-banner') === 'crema') document.body.classList.add('crema');
} catch {}
