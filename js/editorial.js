{
  const $ = (s, r = document) => r.querySelector(s);
  const $$ = (s, r = document) => [...r.querySelectorAll(s)];
  const rd = (n) => 'RD$' + n.toLocaleString('en-US');

  /* Versión oscura o crema del banner. Solo para la maqueta */
  const versiones = $$('.version button');
  const marcar = () => {
    const crema = document.body.classList.contains('crema');
    for (const b of versiones) b.setAttribute('aria-pressed', (b.dataset.version === 'crema') === crema);
  };
  for (const b of versiones) {
    b.addEventListener('click', () => {
      document.body.classList.toggle('crema', b.dataset.version === 'crema');
      try { localStorage.setItem('version-banner', b.dataset.version); } catch {}
      marcar();
    });
  }
  marcar();

  /* Pestañas de temas */
  const tabs = $$('[role="tab"]');
  const elegir = (tab) => {
    for (const t of tabs) {
      const activa = t === tab;
      t.setAttribute('aria-selected', activa);
      t.tabIndex = activa ? 0 : -1;
      document.getElementById(t.getAttribute('aria-controls')).hidden = !activa;
    }
  };
  tabs.forEach((tab, i) => {
    tab.addEventListener('click', () => elegir(tab));
    tab.addEventListener('keydown', (e) => {
      const paso = { ArrowRight: 1, ArrowLeft: -1 }[e.key];
      if (!paso) return;
      e.preventDefault();
      const otra = tabs[(i + paso + tabs.length) % tabs.length];
      elegir(otra);
      otra.focus();
    });
  });

  /* Mega menús: se abren al pasar el mouse, con un clic o con el teclado. Escape los cierra */
  {
    const cabecera = $('.cabecera');
    const menus = $$('.menu__boton').map((boton) => ({ boton, panel: document.getElementById(boton.getAttribute('aria-controls')) }));
    let abierto = null, fijo = false, reloj = 0;
    const poner = (m) => {
      clearTimeout(reloj);
      if (m === abierto) return;
      cabecera.classList.toggle('cambia', Boolean(m && abierto));
      abierto = m;
      if (!m) fijo = false;
      for (const x of menus) {
        x.boton.setAttribute('aria-expanded', x === m);
        x.panel.classList.toggle('abierto', x === m);
        x.panel.inert = x !== m;
      }
      cabecera.classList.toggle('con-mega', Boolean(m));
    };
    const luego = (m, ms) => { clearTimeout(reloj); reloj = setTimeout(poner, ms, m); };
    const conMouse = (f) => (e) => { if (e.pointerType === 'mouse') f(); };
    for (const m of menus) {
      m.boton.addEventListener('pointerenter', conMouse(() => luego(m, abierto ? 160 : 100)));
      m.boton.addEventListener('pointerleave', conMouse(() => { if (fijo) clearTimeout(reloj); else luego(null, 350); }));
      m.panel.addEventListener('pointerenter', conMouse(() => clearTimeout(reloj)));
      m.panel.addEventListener('pointerleave', conMouse(() => { if (!fijo) luego(null, 350); }));
      /* El primer clic lo deja fijo aunque ya se haya abierto con el mouse. El segundo lo cierra */
      m.boton.addEventListener('click', () => {
        if (abierto === m && fijo) poner(null);
        else { poner(m); fijo = true; }
      });
      m.boton.addEventListener('keydown', (e) => {
        if (e.key !== 'ArrowDown') return;
        e.preventDefault();
        poner(m);
        fijo = true;
        $('a', m.panel).focus();
      });
      m.panel.addEventListener('click', (e) => { if (e.target.closest('a')) poner(null); });
    }
    document.addEventListener('keydown', (e) => {
      if (e.key !== 'Escape' || !abierto) return;
      const { boton, panel } = abierto;
      if (panel.contains(document.activeElement)) boton.focus();
      poner(null);
    });
    document.addEventListener('pointerdown', (e) => {
      if (abierto && !abierto.panel.contains(e.target) && !e.target.closest('.menu__boton')) poner(null);
    });
    cabecera.addEventListener('focusout', (e) => {
      if (abierto && e.relatedTarget && !abierto.panel.contains(e.relatedTarget) && e.relatedTarget !== abierto.boton) poner(null);
    });

    /* Libros: cada tema enseña sus portadas. La espera corta evita cambios al cruzar en diagonal */
    const temas = $$('.mega__tema'), grupos = $$('.mega__grupo');
    let espera = 0;
    const ver = (tema) => {
      clearTimeout(espera);
      temas.forEach((t) => t.classList.toggle('activo', t === tema));
      grupos.forEach((g, i) => g.classList.toggle('activo', i === Number(tema.dataset.grupo)));
    };
    for (const tema of temas) {
      tema.addEventListener('pointerenter', conMouse(() => { clearTimeout(espera); espera = setTimeout(ver, 90, tema); }));
      tema.addEventListener('pointerleave', () => clearTimeout(espera));
      tema.addEventListener('focus', () => ver(tema));
      tema.addEventListener('click', () => { if (tema.dataset.tab) elegir(document.getElementById(tema.dataset.tab)); });
      tema.addEventListener('keydown', (e) => {
        if (e.key !== 'ArrowRight') return;
        e.preventDefault();
        $('a', grupos[tema.dataset.grupo]).focus();
      });
    }
  }

  /* Carruseles: colecciones y autores. Se deslizan con el dedo, el teclado o las flechas */
  for (const pista of [$('#pista-colecciones'), $('#pista-autores')]) {
    const flechas = $$(`[data-pista="${pista.id}"]`);
    const estado = () => {
      const fin = pista.scrollWidth - pista.clientWidth;
      if (flechas[0]) flechas[0].parentElement.classList.toggle('sin-uso', fin <= 4);
      for (const f of flechas) f.disabled = f.dataset.dir === '1' ? pista.scrollLeft >= fin - 4 : pista.scrollLeft <= 4;
    };
    for (const f of flechas) {
      f.addEventListener('click', () => {
        pista.scrollBy({ left: Number(f.dataset.dir) * (pista.firstElementChild.offsetWidth + 24) });
      });
    }
    pista.addEventListener('scroll', estado, { passive: true });
    pista.addEventListener('load', estado, true);
    addEventListener('resize', estado);
    estado();
  }

  /* Banner principal: con varios libros pasa solo cada 7 segundos. Con uno solo queda fijo.
     Se detiene con el mouse encima, al tocarlo, con el foco del teclado
     y siempre que la persona haya pedido menos movimiento.
     También se cambia deslizando con el dedo o con las teclas de flecha. */
  const laminas = $$('.banner__lamina');
  if (laminas.length > 1) {
    const banner = $('#banner');
    const quieto = matchMedia('(prefers-reduced-motion: reduce)');
    const DURA = 7000;
    let actual = 0, encima = false, visible = true, proxima = Date.now() + DURA;
    const ir = (i, espera = DURA) => {
      const conFoco = laminas[actual].contains(document.activeElement);
      actual = (i + laminas.length) % laminas.length;
      laminas.forEach((l, n) => { l.classList.toggle('activa', n === actual); l.inert = n !== actual; });
      if (conFoco) $('.numero__titulo a', laminas[actual]).focus({ preventScroll: true });
      proxima = Date.now() + espera;
    };
    banner.addEventListener('keydown', (e) => {
      const paso = { ArrowRight: 1, ArrowLeft: -1 }[e.key];
      if (!paso) return;
      e.preventDefault();
      ir(actual + paso, 12000);
    });
    banner.addEventListener('pointerenter', (e) => { if (e.pointerType === 'mouse') encima = true; });
    banner.addEventListener('pointerleave', () => { encima = false; proxima = Math.max(proxima, Date.now() + 2500); });
    new IntersectionObserver(([e]) => { visible = e.isIntersecting; }, { threshold: 0.3 }).observe(banner);
    let toque = null;
    banner.addEventListener('touchstart', (e) => {
      toque = { x: e.touches[0].clientX, y: e.touches[0].clientY };
      proxima = Date.now() + 12000;
    }, { passive: true });
    banner.addEventListener('touchend', (e) => {
      if (!toque) return;
      const dx = e.changedTouches[0].clientX - toque.x, dy = e.changedTouches[0].clientY - toque.y;
      toque = null;
      if (Math.abs(dx) > 45 && Math.abs(dx) > Math.abs(dy) * 1.5) ir(actual + (dx < 0 ? 1 : -1), 12000);
    }, { passive: true });
    setInterval(() => {
      if (quieto.matches || document.hidden || !visible || encima || $(':focus-visible', banner)) return;
      if (Date.now() >= proxima) ir(actual + 1);
    }, 250);
  }

  /* Juan Bosch: las portadas avanzan solas y dan la vuelta sin fin.
     También se mueven arrastrando, con el dedo o con las teclas de flecha.
     Se detienen con el mouse encima, al tocarlas, con el foco del teclado, fuera de la vista
     y siempre que la persona haya pedido menos movimiento. */
  {
    const pista = $('#pista-bosch');
    const originales = [...pista.children];
    for (let i = 0; i < 2; i++) {
      for (const o of originales) {
        const copia = o.cloneNode(true);
        copia.setAttribute('aria-hidden', 'true');
        for (const a of $$('a', copia)) a.tabIndex = -1;
        pista.append(copia);
      }
    }
    const vuelta = () => pista.children[originales.length].offsetLeft - originales[0].offsetLeft;
    const saltar = (x) => pista.scrollTo({ left: x, behavior: 'instant' });
    const mover = (dir) => {
      const v = vuelta();
      if (dir > 0 && pista.scrollLeft >= v - 2) saltar(pista.scrollLeft - v);
      if (dir < 0 && pista.scrollLeft <= 2) saltar(pista.scrollLeft + v);
      const xs = [...pista.children].map((li) => li.offsetLeft - originales[0].offsetLeft);
      const x = pista.scrollLeft;
      const destino = dir > 0 ? xs.find((p) => p > x + 4) : xs.filter((p) => p < x - 4).pop();
      if (destino !== undefined) pista.scrollTo({ left: destino });
    };
    pista.addEventListener('keydown', (e) => {
      const paso = { ArrowRight: 1, ArrowLeft: -1 }[e.key];
      if (!paso) return;
      e.preventDefault();
      mover(paso);
    });

    /* Arrastrar con el mouse. Mientras se arrastra, los enlaces no reciben el mouse (clase "arrastrando"):
       así, al soltar, el navegador no lo cuenta como clic sobre un libro */
    let agarre = null, arrastrado = false;
    pista.addEventListener('dragstart', (e) => e.preventDefault());
    pista.addEventListener('mousedown', (e) => {
      if (e.button !== 0) return;
      arrastrado = false;
      if (pista.scrollLeft <= 2) saltar(pista.scrollLeft + vuelta());
      agarre = { x: e.clientX, desde: pista.scrollLeft };
    });
    const soltar = () => {
      if (!agarre) return;
      agarre = null;
      setTimeout(() => { arrastrado = false; pista.classList.remove('arrastrando'); });
    };
    addEventListener('mousemove', (e) => {
      if (!agarre) return;
      if (!e.buttons) return soltar();
      const d = e.clientX - agarre.x;
      if (!arrastrado && Math.abs(d) < 6) return;
      arrastrado = true;
      pista.classList.add('arrastrando');
      saltar(agarre.desde - d);
    });
    addEventListener('mouseup', soltar);
    addEventListener('click', (e) => {
      if (!arrastrado) return;
      e.preventDefault();
      e.stopImmediatePropagation();
    }, true);

    const quieto = matchMedia('(prefers-reduced-motion: reduce)');
    let visible = false, encima = false, espera = 0;
    new IntersectionObserver(([e]) => { visible = e.isIntersecting; }, { threshold: 0.4 }).observe(pista);
    pista.addEventListener('pointerenter', (e) => { if (e.pointerType === 'mouse') encima = true; });
    pista.addEventListener('pointerleave', () => { encima = false; });
    for (const t of ['touchstart', 'touchmove']) {
      pista.addEventListener(t, () => { espera = Date.now() + 10000; }, { passive: true });
    }
    const conTeclado = () => pista.matches(':focus-visible') || $(':focus-visible', pista);
    setInterval(() => {
      if (quieto.matches || document.hidden || !visible || encima || agarre || Date.now() < espera || conTeclado()) return;
      mover(1);
    }, 4000);
  }

  /* Carrito de muestra: vive solo mientras la página está abierta */
  const carrito = new Map();
  const panel = $('#carrito');
  const pintar = () => {
    const lista = $('#carrito-lista');
    lista.replaceChildren();
    let total = 0, piezas = 0;
    for (const [id, l] of carrito) {
      total += l.precio * l.n;
      piezas += l.n;
      const li = document.createElement('li');
      const img = document.createElement('img');
      img.src = `img/libro-${id.padStart(2, '0')}.jpg`;
      img.alt = '';
      const nombre = document.createElement('b');
      nombre.textContent = l.titulo;
      const linea = document.createElement('div');
      linea.className = 'carrito__linea';
      const precio = document.createElement('span');
      precio.textContent = `${l.n} × ${rd(l.precio)}`;
      const quitar = document.createElement('button');
      quitar.type = 'button';
      quitar.textContent = 'Quitar';
      quitar.setAttribute('aria-label', 'Quitar ' + l.titulo);
      quitar.addEventListener('click', () => { carrito.delete(id); pintar(); $('#cerrar-carrito').focus(); });
      linea.append(precio, quitar);
      li.append(img, nombre, linea);
      lista.append(li);
    }
    if (!carrito.size) {
      const li = document.createElement('li');
      li.className = 'vacio';
      li.textContent = 'Todavía no has añadido libros.';
      lista.append(li);
    }
    $('#carrito-n').textContent = piezas;
    $('#carrito-total').textContent = rd(total);
  };
  document.addEventListener('click', (e) => {
    const b = e.target.closest('.libro__anadir, .libro__anadir--hero');
    if (!b) return;
    const d = b.closest('[data-id]').dataset;
    const l = carrito.get(d.id) || { titulo: d.titulo, precio: Number(d.precio), n: 0 };
    l.n += 1;
    carrito.set(d.id, l);
    pintar();
    const texto = b.querySelector('span') || b;
    const antes = b.dataset.texto || (b.dataset.texto = texto.textContent);
    texto.textContent = 'Añadido';
    b.classList.add('listo');
    clearTimeout(b.reloj);
    b.reloj = setTimeout(() => { texto.textContent = antes; b.classList.remove('listo'); }, 1400);
  });
  $('#abrir-carrito').addEventListener('click', () => panel.showModal());
  $('#cerrar-carrito').addEventListener('click', () => panel.close());
  panel.addEventListener('click', (e) => { if (e.target === panel) panel.close(); });
  pintar();

  /* Búsqueda entre los libros de la página */
  const llano = (s) => s.normalize('NFD').replace(/[\u0300-\u036f]/g, '').toLowerCase();
  const libros = [...$$('main .libro'), ...$$('.libro', $('#mas-libros').content)];
  const zona = $('#resultados');
  const cerrar = () => { zona.hidden = true; $('#q').value = ''; };
  $('#buscador').addEventListener('submit', (e) => {
    e.preventDefault();
    const q = $('#q').value.trim();
    if (!q) return cerrar();
    const palabras = llano(q).split(/\s+/);
    const hallados = libros.filter((l) => {
      const t = llano([l.dataset.titulo, l.dataset.autor, l.dataset.tema].join(' '));
      return palabras.every((p) => t.includes(p));
    });
    $('#resultados-titulo').textContent = hallados.length
      ? `${hallados.length} ${hallados.length === 1 ? 'resultado' : 'resultados'} para “${q}”`
      : `Sin resultados para “${q}”`;
    $('#resultados-lista').replaceChildren(...hallados.map((l) => l.cloneNode(true)));
    zona.hidden = false;
    $('#resultados-titulo').focus({ preventScroll: true });
    zona.scrollIntoView();
  });
  $('#cerrar-busqueda').addEventListener('click', () => { cerrar(); $('#q').focus(); });
}
