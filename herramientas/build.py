import html
import os
M=os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','')
E=html.escape; T='https://editorial.funglode.org'
# n: título, autor, precio, enlace, tema
B={
0:('La gran Aventura de la bachata urbana','Máximo Jiménez',500,'la-gran-aventura-de-la-bachata-urbana','Cultura'),
1:('Análisis del cristianismo evangélico en la República Dominicana','Christine C. Davidson',300,'analisis-del-cristianismo-evangelico-en-la-republica-dominicana-analysis-of-evangelical-christianity-in-the-dominican-republic','Temas Sociales'),
2:('América Latina: ¿gobernabilidad amenazada?','Alain Touraine, Ernesto Samper y otros',200,'america-latina-gobernabilidad-amenzada','Política'),
3:('Haciendo realidad un sueño: la educación superior de los dominicanos en la CNY','Julián A. Valdés Ramírez',300,'haciendo-realidad-un-sueno-la-educacion-superior-de-los-dominicanos-en-la-cny','Educación'),
4:('Cátedras Funglode de éxito empresarial','José Báez Guerrero, editor',700,'catedras-funglode-de-exito-empresarial-2','Economía'),
5:('La genética del constitucionalismo moderno','H. Itziar Caballero Camino',1000,'la-genetica-del-constitucionalismo-moderno','Derecho'),
6:('Análisis de la programación de la televisión abierta dominicana','Elina María Cruz, coordinadora',600,'analisis-de-la-programacion-de-la-television-abierta-dominicana','Comunicación'),
7:('El votante dominicano: ciudadanos y elecciones en la República Dominicana','Mariano Torcal, Leticia M. Ruiz y Gerardo Maldonado',600,'el-votante-dominicano-ciudadanos-y-elecciones-en-la-republica-dominicana','Política'),
8:('El mito roto: sistema político y movimiento popular, 1961-1990','Laura Faxas',500,'el-mito-roto-sistema-politico-y-movimiento-popular-en-la-republica-dominicana-1961-1990','Política'),
9:('Reelección legislativa en República Dominicana 1966-2016','Flor Batista Polo y Jean David de Jesús Adón',200,'reeleccion-legislativa-en-republica-dominicana-1966-2016','Política'),
10:('50 años de construcción democrática','Julián Valdés, coordinador',500,'50-anos-de-construccion-democratica-republica-dominicana-de-1961-a-2011-copia','Política'),
11:('Manual de Derecho administrativo','Ricardo Rivero Ortega y Francisco Ortega Polanco',1500,'la-union-europea-coleccion-pensamiento-contemporaneo-copia','Derecho'),
12:('Derecho internacional privado de la República Dominicana','José Carlos Fernández Rozas y otros',1000,'feminicidios-en-republica-dominicana-durante-el-ano-2016-copia','Derecho'),
13:('El delito de opinión pública: censura, ideología y libertad de expresión','Leonel Fernández',700,'derecho-del-comercio-internacional-y-politica-comercial-de-la-republica-dominicana-copia','Derecho'),
14:('Derecho del comercio internacional y política comercial','José Carlos Fernández Rozas y Leidylin Contreras',1000,'derecho-del-comercio-internacional-y-politica-comercial-de-la-republica-dominicana','Derecho'),
15:('Diccionario cultural dominicano','Jimmy Sierra',1800,'diccionario-cultural-dominicano-3','Cultura'),
16:('Lo dominicano / All Things Dominican','Natasha Despotovic',2000,'industrias-culturales-retos-para-el-desarrollo-cultural','Cultura'),
17:('El discurso temático en la producción fílmica dominicana','Félix Manuel Lora R.',700,'diccionario-cultural-dominicano-2','Cultura'),
18:('Identidad y proyecto de nación','',400,'identidad-y-proyecto-de-nacion','Cultura'),
19:('La fiesta del rey Acab','Enrique Lafourcade',700,'la-fiesta-del-rey-acab','Literatura'),
20:('Literatura dominicana en los Estados Unidos','Franklin Gutiérrez, Marianela Medrano y otros',300,'literatura-dominicana-en-los-estados-unidos-historia-y-trayectoria','Literatura'),
21:('Juan Bosch y la canonización de la narrativa dominicana','Coronada Pichardo Niño',700,'juan-bosch-y-la-canonizacion-de-la-narrativa-dominicana','Literatura'),
22:('El calié y otros cuentos','Félix Gerónimo y otros',300,'el-calie-y-otros-cuentos','Literatura'),
23:('Diccionario enciclopédico dominicano de medio ambiente','Natasha Despotovic',800,'diccionario-enciclopedico-dominicano-de-medio-ambiente','Medio Ambiente'),
24:('Cambio climático en la República Dominicana: recursos costeros y comunidades','Matt Rosa y Hilary Lohmann',500,'cambio-climatico-en-la-republica-dominicana-impacto-en-los-recursos-costeros-y-las-comunidades','Medio Ambiente'),
25:('Comercio justo en la República Dominicana: café, cacao y banano','Marco Coscione',500,'comercio-justo-en-la-republica-dominicana-cafe-cacao-y-banano','Medio Ambiente'),
26:('RD 2044: Infraestructura para el Desarrollo Sostenible','',1000,'rd-44-infraestructura-para-el-desarrollo-sostenible','Medio Ambiente'),
27:('Juan Bosch en Cuba, tomo I','Luis F. Céspedes Espinosa, compilador',500,'juan-bosch-en-cuba-tomo-i-coleccion-catedra-juan-bosch','Política'),
28:('Ideas en conflicto. Diálogo póstumo entre Juan Bosch y John Bartlow Martin','Leonel Fernández',1000,'ideas-en-conflicto-dialogo-postumo-entre-juan-bosch-y-john-bartlow-martin','Política'),
29:('De América soy hijo','Armando Hart Dávalos',300,'de-america-soy-hijo-coleccion-catedra-juan-bosch','Política'),
}
url=lambda n:f'{T}/product/{B[n][3]}/'
rd=lambda p:f'RD${p:,}'
FL='<svg width="24" height="24" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" aria-hidden="true"><path d="M5 12h14M13 6l6 6-6 6"/></svg>'
FI=FL.replace('M5 12h14M13 6l6 6-6 6','M19 12H5M11 6l-6 6 6 6')
MAS='<svg width="18" height="18" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.4" aria-hidden="true"><path d="M12 5v14M5 12h14"/></svg>'
def libro(n):
    t,a,p,_,tm=B[n]
    return f'''      <article class="libro" data-id="{n}" data-titulo="{E(t)}" data-autor="{E(a)}" data-precio="{p}" data-tema="{tm}">
        <a class="libro__tapa" href="{url(n)}" target="_blank" rel="noopener" tabindex="-1" aria-hidden="true"><img src="img/libro-{n:02d}.jpg" alt=""></a>
        <h3 class="libro__titulo"><a href="{url(n)}" target="_blank" rel="noopener">{E(t)}</a></h3>
        <p class="libro__autor">{E(a)}</p>
        <div class="libro__compra"><span class="libro__precio">{rd(p)}</span><button type="button" class="libro__anadir" aria-label="Añadir al carrito: {E(t)}">{MAS}<span>Añadir</span></button></div>
      </article>'''
temas=[('Política',48,(10,8,7,9)),('Derecho',30,(12,13,14,11)),('Cultura',7,(15,17,16,18)),('Literatura',9,(19,20,21,22)),('Medio Ambiente',20,(25,23,24,26))]
sl=lambda s:s.lower().replace('í','i').replace(' ','-')
tabs='\n'.join(f'    <button type="button" role="tab" class="pestana" id="tab-{sl(t)}" aria-controls="panel-{sl(t)}" aria-selected="{"true" if i==0 else "false"}" tabindex="{0 if i==0 else -1}">{t} <span class="pestana__n">{c}</span></button>' for i,(t,c,_) in enumerate(temas))
pan='\n'.join(f'  <div role="tabpanel" class="tema__panel" id="panel-{sl(t)}" aria-labelledby="tab-{sl(t)}"{"" if i==0 else " hidden"}>\n    <div class="libros libros--4">\n'+'\n'.join(map(libro,ns))+'\n    </div>\n  </div>' for i,(t,c,ns) in enumerate(temas))
# (título, pie, texto, color, icono, enlace)
cols=[('Cátedra Juan Bosch','','La vida, la obra y el pensamiento del escritor y presidente dominicano.','#c9d8f0','M4 5c3-1 6-1 8 1 2-2 5-2 8-1v14c-3-1-6-1-8 1-2-2-5-2-8-1zM12 6v14',None),
('Diccionario Cultural Dominicano','1,164 entradas','Personajes, instituciones, hechos y conceptos de la cultura dominicana, por Jimmy Sierra.','#f1df9c','M5 4h12a2 2 0 0 1 2 2v14H7a2 2 0 0 1-2-2zM5 18a2 2 0 0 1 2-2h12M9 12l3-6 3 6M10 10h4',T+'/product/diccionario-cultural-dominicano-3/'),
('Anuario Dominicano de Propiedad Intelectual','5 números','Estudios sobre derechos de autor, marcas y patentes en el país.','#8fa8e6','M6 3h9l4 4v14H6zM14 3v5h5M9 13h7M9 17h7',None),
('Cuadernos del OPD','2 títulos','Análisis con datos sobre salud pública y elecciones en la República Dominicana.','#f0c419','M4 20h16M7 20v-7M12 20V5M17 20v-10',None),
('Premios Funglode/GFDD', '31 títulos', 'Cuento, novela, poesía, ensayo y periodismo: las obras ganadoras de cada convocatoria.', '#c9d8f0', 'M7 4h10v4a5 5 0 0 1-10 0zM7 5H4c0 3 1 5 3 5M17 5h3c0 3-1 5-3 5M12 13v4M8 20h8', None),
('Pensamiento Contemporáneo', '', 'Ideas y debates de hoy sobre América Latina, la democracia y el mundo.', '#f1df9c', 'M4 5h16v11H9l-5 4z', None),
('Estudios y Reflexiones', '15 títulos', 'Investigaciones sobre economía, desarrollo sostenible, salud, historia y otros temas del país.', '#8fa8e6', 'M10.5 4a6.5 6.5 0 1 0 0 13 6.5 6.5 0 0 0 0-13zM15.5 15.5L21 21', None),
('Tratados y Acuerdos Internacionales', '6 títulos', 'Los tratados de la República Dominicana entre 1844 y 1998, reunidos por materia.', '#f0c419', 'M12 3a9 9 0 1 0 0 18 9 9 0 0 0 0-18zM3 12h18M12 3c3 3 3 15 0 18M12 3c-3 3-3 15 0 18', None)]
colh='\n'.join(f'''    <a class="orgullo" {f'href="{u}" target="_blank" rel="noopener"' if u else 'href="#catalogo"'} style="--fondo:{c}">
      <span class="orgullo__icono"><svg width="28" height="28" viewBox="0 0 24 24" fill="none" stroke="#fff" stroke-width="1.8" stroke-linejoin="round" aria-hidden="true"><path d="{i}"/></svg></span>
      <h3 class="coleccion__nombre">{t}</h3>
      <p class="coleccion__texto">{d}</p>
      <span class="coleccion__pie">{(n+" ") if n else "Ver colección "}{FL}</span>
    </a>''' for t,n,d,c,i,u in cols)
auts=[('Leonel Fernández',10,'Ideas en conflicto','#c9d8f0'),('Natasha Despotovic',5,'Lo dominicano / All Things Dominican','#f1df9c'),('Ana Carolina Blanco Haché',5,'Anuario Dominicano de Propiedad Intelectual','#8fa8e6'),('Laura Faxas',3,'El mito roto','#f0c419'),('José Carlos Fernández Rozas',3,'Derecho internacional privado de la República Dominicana','#c9d8f0'),('Elina María Cruz',4,'Análisis de la programación de la televisión abierta dominicana','#f1df9c')]
# Mega menús. Al pasar por un tema cambian las portadas del centro
CHV='<svg class="menu__chevron" width="12" height="12" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="3" aria-hidden="true"><path d="M5 9l7 7 7-7"/></svg>'
MGRUPOS=[('Novedades','',(1,2,3,4),'novedades'),('Política',48,(10,8,7,9),'catalogo'),('Derecho',30,(12,13,14,11),'catalogo'),('Medio Ambiente',20,(25,23,24,26),'catalogo'),('Literatura',9,(19,20,21,22),'catalogo'),('Cultura',7,(0,15,17,18),'catalogo')]
MDEST=16
def mlibro(n):
    t,a,p,_,_=B[n]
    return f'<a class="mega__libro" href="{url(n)}" target="_blank" rel="noopener"><span class="mega__tapa"><img src="img/{"banner-1" if n==1 else f"libro-{n:02d}"}.jpg" alt=""></span><span class="mega__titulo">{E(t)}</span><span class="mega__precio">{rd(p)}</span></a>'
def mboton(i,n): return f'      <button type="button" class="menu__boton" aria-expanded="false" aria-controls="mega-{i}">{n}{CHV}</button>'
mtem='\n'.join(f'            <li><a class="mega__tema{" activo" if k==0 else ""}" href="#{h}" data-grupo="{k}"{f""" data-tab="tab-{sl(t)}" """.rstrip() if c else ""}><span>{t}</span>{f"""<span class="mega__n">{c}<span class="solo-lectores"> títulos</span></span>""" if c else ""}</a></li>' for k,(t,c,_,h) in enumerate(MGRUPOS))
mgru='\n'.join(f'            <div class="mega__grupo{" activo" if k==0 else ""}">{"".join(map(mlibro,ns))}</div>' for k,(t,c,ns,h) in enumerate(MGRUPOS))
md=B[MDEST]
megaL=mboton('libros','Libros')+f"""
      <div class="mega" id="mega-libros" inert>
        <div class="contenedor mega__interior mega__interior--libros">
          <div class="mega__lado">
            <ul class="mega__temas">
{mtem}
            </ul>
            <a class="mega__todo" href="#catalogo">Ver todo el catálogo{FL}</a>
          </div>
          <div class="mega__vitrina">
{mgru}
          </div>
          <a class="mega__destacado" href="{url(MDEST)}" target="_blank" rel="noopener">
            <span class="mega__destacado-texto"><span class="mega__etiqueta">Libro destacado</span><span class="mega__destacado-titulo">{E(md[0])}</span><span class="mega__destacado-autor">{E(md[1])}</span><span class="mega__destacado-pie">Ver el libro{FL}</span></span>
            <img src="img/libro-{MDEST:02d}.jpg" alt="">
          </a>
        </div>
      </div>"""
CORTO=['Su vida, su obra y su pensamiento','De la A a la Z, por Jimmy Sierra','Derechos de autor, marcas y patentes','Salud pública y elecciones, con datos','Las obras ganadoras de cada año','Ideas y debates de hoy','Investigaciones sobre el país','Los tratados del país, 1844-1998']
mcol='\n'.join(f"""            <li><a class="mega__coleccion" style="--fondo:{c}" {f'href="{u}" target="_blank" rel="noopener"' if u else 'href="#colecciones"'}><span class="mega__icono"><svg width="24" height="24" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linejoin="round" aria-hidden="true"><path d="{i}"/></svg></span><span class="mega__nombre">{t}</span><span class="mega__linea">{k}</span></a></li>""" for (t,n,d,c,i,u),k in zip(cols,CORTO))
megaC=mboton('colecciones','Colecciones')+f"""
      <div class="mega" id="mega-colecciones" inert>
        <div class="contenedor mega__interior mega__interior--colecciones">
          <ul class="mega__colecciones">
{mcol}
          </ul>
          <a class="mega__todo" href="{T}/shop/" target="_blank" rel="noopener">Ver todas las colecciones{FL}</a>
        </div>
      </div>"""
FOTOS={'Leonel Fernández':'leonel-fernandez','Natasha Despotovic':'natasha-despotovic','Ana Carolina Blanco Haché':'ana-carolina-blanco','Laura Faxas':'laura-faxas','José Carlos Fernández Rozas':'fernandez-rozas'}
def retrato(a):
    if a in FOTOS: return f'<img class="autor__foto" src="img/autor-{FOTOS[a]}.jpg" alt="" width="112" height="112">'
    return '<span class="autor__foto autor__foto--iniciales" aria-hidden="true">'+"".join(w[0] for w in a.split()[:2])+'</span>'
auth='\n'.join(f'''    <a href="{T}/shop/" target="_blank" rel="noopener" class="autor" style="--fondo:{c}">
      {retrato(a)}
      <span class="autor__nombre">{a}</span>
      <span class="autor__obra">{o}</span>
      <span class="autor__pagina">{n} títulos</span>
    </a>''' for a,n,o,c in auts)
nots=[('Editorial Funglode organizó el Coloquio Global “México: ¿El retorno del Estado neodesarrollista?”','26 de septiembre de 2023','editorial-funglode-organizo-el-coloquio-global-mexico-el-retorno-del-estado-neodesarrollista'),
('“Hace falta una investigación sobre la historia de la bachata dominicana”','26 de septiembre de 2023','hace-falta-una-investigacion-sobre-la-historia-de-la-bachata-dominicana'),
('Editorial Funglode presentó el libro “Falsificaciones y plagios médicos y otros temas periodísticos”','8 de junio de 2021','editorial-funglode-presento-el-libro-falsificaciones-y-plagios-medicos-y-otros-temas-periodisticos'),
('Editorial Funglode presentó la novela “El Cristo de los Milagros”','12 de mayo de 2021','editorial-funglode-presento-la-novela-el-cristo-de-los-milagros')]
noth='\n'.join(f'''    <a class="tema-tarjeta" href="{T}/{l}/" target="_blank" rel="noopener">
      <img class="tema-tarjeta__img" src="img/noticia-{i+1}.jpg" alt="">
      <span class="tema-tarjeta__titulo">{t}</span>
      <span class="tema-tarjeta__fecha">{d}</span>
    </a>''' for i,(t,d,l) in enumerate(nots))
BAN=[(0,'libro-00.jpg',(512,770),'Cultura','Máximo Jiménez cuenta la historia del grupo Aventura a partir de una investigación propia. Con prólogo de José Rafael Lantigua.'),
(1,'banner-1.jpg',(680, 1002),'Serie Estudios y Reflexiones','Christine C. Davidson examina la presencia histórica del cristianismo evangélico en el país a través de dos iglesias.'),
(2,'banner-2.jpg',(680, 1018),'Grupo Biarritz','Reflexiones del I Encuentro del Grupo Biarritz sobre los desafíos políticos, económicos y sociales de la región ante la globalización.'),
(3,'banner-3.jpg',(680, 968),'Educación superior','Julián A. Valdés Ramírez analiza la población dominicana en Estados Unidos y su relación con la educación superior.')]
# DATO: detalles de la ficha de cada libro en la tienda, leídos el 2026-12-22: (icono, línea destacada, precio anterior, etiqueta)
IC={'oferta':'M4 12V5a1 1 0 0 1 1-1h7l8 8-8 8zM8.5 8.5h.01','idioma':'M12 3a9 9 0 1 0 0 18 9 9 0 0 0 0-18zM3 12h18M12 3c3 3 3 15 0 18M12 3c-3 3-3 15 0 18','prologo':'M4 20l1-5L16 4l4 4L9 19zM14 6l4 4'}
DATO={0:('oferta','En oferta',800,'184 páginas'),1:('idioma','Edición bilingüe, español e inglés',0,'2018'),2:('prologo','Con prólogo de Didier Borotra',0,'281 páginas · 2005'),3:('prologo','Con prólogo de Pablo Ulloa',0,'82 páginas · 2022')}
trazo=lambda d,w=22: f'<svg width="{w}" height="{w}" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="{d}"/></svg>'
def botones(n):
    t,a,p,_,tm=B[n]; ic,li,antes,et=DATO[n]
    return f"""          <div class="banner__compra">
            <button type="button" class="banner__anadir libro__anadir--hero" aria-label="Añadir al carrito: {E(t)}">{trazo("M3 4h2.5l2 11h10l2-8H6.5M9 20h.01M17 20h.01",24)}Añadir al carrito</button>
            <a class="banner__ver" href="{url(n)}" target="_blank" rel="noopener">{trazo("M12 6.5C10 4.8 6.5 4.2 2.5 4.5v13.5c4-.3 7.5.3 9.5 2 2-1.7 5.5-2.3 9.5-2V4.5c-4-.3-7.5.3-9.5 2zM12 6.5V20",34).replace('stroke-width="2"','stroke-width="1.6"')}<span>Ver el libro<span class="solo-lectores">: {E(t)} (se abre en otra pestaña)</span></span></a>
          </div>
          <p class="banner__precio">{trazo("M12 3a9 9 0 1 0 0 18 9 9 0 0 0 0-18zM8 12l3 3 5-6",20)}<strong>{rd(p)}</strong>{f'<s><span class="solo-lectores">Antes </span>{rd(antes)}</s>' if antes else ''}<span>Disponible</span></p>
"""
# OJO: estas cuatro fotos son provisionales y su licencia (CC BY-SA) exige crédito. Gabo pidió quitar el crédito porque
# pondrá fotos propias: hay que cambiarlas ANTES de compartir la página o ponerla en línea.
# FOTO: foto de fondo opcional de cada lámina, {número de libro: (archivo, crédito, página de origen)}. Con foto, el texto pasa a blanco sobre un velo azul
FOTO={0:('fondo-guitarra.jpg','Pisethinfo, CC BY-SA 3.0','https://commons.wikimedia.org/wiki/File:Close-up_Acoustic_Guitar.jpg'),
1:('fondo-iglesia.jpg','Dr. Thomas Liptak, CC BY-SA 4.0','https://commons.wikimedia.org/wiki/File:Saman%C3%A1_San_Pedro_Evangelical_Church_(La_Churcha).jpg'),
2:('fondo-congreso.jpg','Cacen Gymraeg, CC BY-SA 4.0','https://commons.wikimedia.org/wiki/File:Antiguo_Congreso_Nacional,_CABA_04.jpg'),
3:('fondo-city-college.jpg','King of Hearts, CC BY-SA 4.0','https://commons.wikimedia.org/wiki/File:City_College_of_New_York_November_2016.jpg')}
# La licencia de estas fotos exige crédito, enlace y aviso de cambios: va en letra pequeña al pie de la página. Con fotos propias se deja FOTO sin crédito y desaparece
def _cred(c,u):
    lic=c.split(', CC ')[1]; tipo,ver=lic.rsplit(' ',1)
    return f'<a href="{u}" target="_blank" rel="noopener">{c.split(", CC ")[0]}</a> (<a href="https://creativecommons.org/licenses/{tipo.lower()}/{ver}/" target="_blank" rel="license noopener">CC {lic}</a>)'
_cs=[_cred(c,u) for _,c,u in FOTO.values() if c]
creditos='<br>Fotos provisionales del banner, recortadas, de Wikimedia Commons: '+', '.join(_cs)+'.' if _cs else ''
def lamina(k,n,img,wh,eti,txt):
    t,a,p,_,tm=B[n]; h='h1' if k==0 else 'h2'; f=FOTO.get(n)
    return f"""    <div class="banner__lamina{' activa' if k==0 else ''}{' banner__lamina--foto' if f else ''}" role="group" aria-label="{k+1} de {len(BAN)}"{'' if k==0 else ' inert'}>
{f'      <img class="banner__fondo" src="img/{f[0]}" alt="">' + chr(10) if f else ''}      <div class="contenedor banner__interior">
        <div class="numero__texto" data-id="{n}" data-titulo="{E(t)}" data-autor="{E(a)}" data-precio="{p}" data-tema="{tm}">
          <div class="numero__etiqueta">{eti}</div>
          <{h} class="numero__titulo"><a href="{url(n)}" target="_blank" rel="noopener">{E(t)}</a></{h}>
          <p class="banner__dato">{trazo(IC[DATO[n][0]])}{DATO[n][1]}</p>
          <p class="numero__resumen">{txt}</p>
{botones(n)}        </div>
        <a class="banner__portada" href="{url(n)}" target="_blank" rel="noopener" tabindex="-1" aria-hidden="true"><img class="numero__portada" src="img/{img}" alt="" width="{wh[0]}" height="{wh[1]}"></a>
      </div>
    </div>"""
banner='\n'.join(lamina(k,*x) for k,x in enumerate(BAN))
JB=[(1,'Ideas en conflicto',28),(2,'Juan Bosch y la canonización de la narrativa dominicana',21),(3,'De América soy hijo',29),(4,'Anuario Cátedra Juan Bosch',None),(5,'Juan Bosch en Cuba, tomo I',27)]
def jb(i,t,n):
    u=url(n) if n else T+'/product/anuario-catedra-juan-bosch/'
    return f"""        <li><a href="{u}" target="_blank" rel="noopener">
          <img src="img/bosch-{i}.jpg" alt="{t}">
        </a></li>"""
bosch='\n'.join(jb(*x) for x in JB)
EXT='<svg class="externo" width="11" height="11" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="3" aria-hidden="true"><path d="M6 18L18 6M8 6h10v10"/></svg><span class="solo-lectores"> (se abre en otra pestaña)</span>'
port=[('Funglode','https://funglode.org'),('Revista Global','https://ggarciadcz.github.io/revista-global/'),('Biblioteca','https://bibliotecajuanbosch.org/'),('Diccionario','https://diccionario.funglode.org/'),('GFDD','https://www.globalfoundationdd.org/')]
ac=lambda cls,href,ic,n:f'''    <a href="{href}" class="acceso acceso--{cls}">
      <span class="acceso__icono"><svg viewBox="0 0 24 24" fill="none" stroke="#fff" stroke-width="2" aria-hidden="true"><path d="{ic}"/></svg></span>
      <span class="acceso__nombre">{n}</span>
      <span class="acceso__flecha">{FL.replace("currentColor","#fff")}</span>
    </a>'''
out=f'''<!DOCTYPE html>
<html lang="es">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<meta name="robots" content="noindex">
<title>Portada Editorial Funglode</title>
<meta name="claude:search" content="Maqueta de la portada de una librería y editorial en línea. Muestra un libro destacado, novedades, libros por tema en pestañas, colecciones, autores y noticias. Se puede buscar entre los libros y probar un carrito de muestra. Fondo blanco y crema, títulos con serifa en azul y acentos dorados.">
<!-- Adobe Fonts, kit de Revista Global: solo carga en los dominios autorizados -->
<link rel="stylesheet" href="https://use.typekit.net/tcf6llg.css">
<!-- Respaldo mientras el kit no carga -->
<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Figtree:wght@400;500;600;700&family=Libre+Caslon+Text:wght@400;700&display=swap">
<link rel="stylesheet" href="css/global.css">
<link rel="stylesheet" href="css/editorial.css">
<link rel="stylesheet" href="css/cine.css">
<link rel="stylesheet" href="css/crema.css">
</head>
<body class="cine">
<script src="js/version.js"></script>

<!-- Portales Funglode -->
<nav class="portales" aria-label="Portales Funglode">
  <div class="contenedor portales__interior">
    <div class="portales__grupo">
{chr(10).join(f'      <a href="{u}" target="_blank" rel="noopener">{n}{EXT}</a>' for n,u in port)}
    </div>
    <div class="portales__acciones">
      <a class="idiomas__boton cuenta" href="{T}/my-account/" target="_blank" rel="noopener"><svg width="18" height="18" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" aria-hidden="true"><circle cx="12" cy="8" r="4"/><path d="M4 21c0-4.4 3.6-7 8-7s8 2.6 8 7"/></svg><span>Mi cuenta</span></a>
      <button type="button" class="idiomas__boton" id="abrir-carrito" aria-haspopup="dialog"><svg width="18" height="18" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" aria-hidden="true"><path d="M3 4h2l2.4 11h10.2L20 7H6"/><circle cx="9" cy="19.5" r="1.5"/><circle cx="16" cy="19.5" r="1.5"/></svg><span>Carrito</span><span class="carrito-n" id="carrito-n" aria-live="polite">0</span></button>
    </div>
  </div>
</nav>

<!-- Cabecera -->
<header class="cabecera">
  <div class="contenedor cabecera__interior">
    <a href="#inicio" class="cabecera__logo" aria-label="Editorial Funglode, inicio"><img src="img/logo-editorial.png" alt="Editorial Funglode" width="193" height="52"></a>
    <nav class="menu" aria-label="Principal">
{megaL}
{megaC}
      <a href="#autores">Autores</a>
      <a href="#noticias">Noticias</a>
      <a href="#contacto">Contacto</a>
    </nav>
    <form class="buscador" role="search" id="buscador">
      <label for="q" class="solo-lectores">Buscar en Editorial Funglode</label>
      <input id="q" type="search" placeholder="Buscar libros, autores, temas" autocomplete="off">
      <button type="submit" aria-label="Buscar"><svg width="18" height="18" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.2" aria-hidden="true"><circle cx="11" cy="11" r="7"/><path d="m20 20-4-4"/></svg></button>
    </form>
  </div>
</header>

<main id="inicio">

<!-- Resultados de búsqueda (oculto hasta que se busca) -->
<section class="contenedor resultados-busqueda" id="resultados" hidden aria-labelledby="resultados-titulo">
  <div class="destacado__cabecera">
    <h2 class="titulo-seccion destacado__encabezado" id="resultados-titulo" tabindex="-1"></h2>
    <button type="button" class="enlace" id="cerrar-busqueda">Cerrar búsqueda</button>
  </div>
  <p class="resultados-nota">La maqueta busca solo entre los libros que aparecen en esta página.</p>
  <div class="libros" id="resultados-lista"></div>
</section>

<!-- Banner principal: con un solo libro queda fijo, con varios pasa solo -->
<section class="numero" id="banner" aria-label="Libros destacados">
  <div class="banner__pila">
{banner}
  </div>
</section>

<!-- Empieza aquí -->
<section class="contenedor que-leer">
  <h2 class="que-leer__titulo">Empieza aquí</h2>
  <div class="accesos">
{ac('azul','#catalogo','M3 3h7v7H3zM14 3h7v7h-7zM3 14h7v7H3zM14 14h7v7h-7z','Libros por tema')}
{ac('dorado','#colecciones','M5 4h4v16H5zM9 4h4v16H9zM14 5l4-1 3 15-4 1z','Colecciones')}
{ac('azul-2','#descargas','M12 4v11M7 10l5 5 5-5M5 20h14','Catálogo completo')}
  </div>
</section>

<!-- Novedades -->
<section id="novedades" class="contenedor numeros-bloque">
  <h2 class="titulo-seccion titulo-seccion--etiqueta">Novedades</h2>
  <div class="libros">
{chr(10).join(map(libro,(1,2,3,4,5,6)))}
  </div>
  <a href="{T}/shop/" target="_blank" rel="noopener" class="boton-negro">Ver todos los libros {FL}</a>
</section>

<!-- Juan Bosch -->
<section class="archivo-hero bosch" aria-labelledby="bosch-titulo">
  <div class="contenedor bosch__interior">
    <div class="archivo-hero__texto">
      <div class="archivo-hero__etiqueta">Lecturas</div>
      <h2 class="archivo-hero__titulo" id="bosch-titulo">Juan Bosch: el escritor, el político y su tiempo</h2>
      <a href="{T}/?s=juan+bosch&amp;post_type=product" target="_blank" rel="noopener" class="archivo-hero__boton">Ver los libros {FL}</a>
    </div>
    <div class="bosch__carrusel">
      <ul class="bosch__pista" id="pista-bosch" tabindex="0" aria-label="Libros sobre Juan Bosch">
{bosch}
      </ul>
    </div>
  </div>
</section>

<!-- Explora por tema -->
<section class="contenedor tema" id="catalogo" data-pestanas>
  <h2 class="titulo-seccion destacado__encabezado">Explora por tema</h2>
  <div class="pestanas" role="tablist" aria-label="Temas del catálogo">
{tabs}
  </div>
{pan}
</section>

<!-- Colecciones -->
<section class="orgullos-banda" id="colecciones">
  <div class="contenedor orgullos">
    <div class="colecciones__cabecera">
      <h2 class="titulo-seccion destacado__encabezado">Colecciones</h2>
      <div class="videos__flechas">
        <button type="button" class="videos__flecha" data-pista="pista-colecciones" data-dir="-1" aria-label="Colecciones anteriores">{FI}</button>
        <button type="button" class="videos__flecha" data-pista="pista-colecciones" data-dir="1" aria-label="Colecciones siguientes">{FL}</button>
      </div>
    </div>
    <div class="colecciones__pista" id="pista-colecciones" tabindex="0" role="group" aria-label="Carrusel de colecciones">
{colh}
    </div>
    <p class="ver-todos"><a class="bloque__enlace" href="{T}/shop/" target="_blank" rel="noopener">Ver todas las colecciones <span class="flecha" aria-hidden="true">→</span></a></p>
  </div>
</section>

<!-- Autores -->
<section class="autores-banda" id="autores" aria-labelledby="autores-titulo">
  <div class="contenedor autores">
  <div class="autores__cabecera">
    <h2 class="titulo-seccion titulo-seccion--etiqueta" id="autores-titulo">Autores</h2>
    <div class="videos__flechas">
      <button type="button" class="videos__flecha" data-pista="pista-autores" data-dir="-1" aria-label="Anteriores">{FI}</button>
      <button type="button" class="videos__flecha" data-pista="pista-autores" data-dir="1" aria-label="Siguientes">{FL}</button>
    </div>
  </div>
  <div class="autores__pista" id="pista-autores" tabindex="0" role="group" aria-label="Carrusel de autores">
{auth}
  </div>
  <p class="ver-todos"><a class="bloque__enlace" href="{T}/shop/" target="_blank" rel="noopener">Ver todos los autores <span class="flecha" aria-hidden="true">→</span></a></p>
  </div>
</section>

<!-- Noticias -->
<section class="contenedor tema" id="noticias">
  <div class="destacado__cabecera">
    <h2 class="titulo-seccion destacado__encabezado">Noticias</h2>
    <a class="bloque__enlace" href="{T}/noticias/" target="_blank" rel="noopener">Ver todas las noticias <span class="flecha" aria-hidden="true">→</span></a>
  </div>
  <div class="tema__tarjetas noticias">
{noth}
  </div>
</section>

<!-- Catálogo y Revista GLOBAL -->
<section class="publica" id="descargas" aria-labelledby="publica-titulo">
  <div class="contenedor publica__interior">
    <div class="publica__intro">
      <h2 class="publica__titulo" id="publica-titulo">Más de Funglode</h2>
      <p>Además de libros, publicamos una revista y un anuario.</p>
      <a class="publica__enlace" href="{T}/shop/" target="_blank" rel="noopener">Ver todos los libros <svg width="20" height="20" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.4" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M4 12h16M13 5l7 7-7 7"/></svg></a>
    </div>
    <div class="publica__tarjetas">
      <a class="publica__tarjeta publica__tarjeta--sangrada" href="{T}/catalogo-2023/" target="_blank" rel="noopener">
        <span class="publica__nombre">Catálogo</span>
        <span class="publica__texto">Edición 2026-2027, con los libros editados desde el año 2000.</span>
        <span class="publica__tapa"><img src="img/catalogo.jpg" alt=""></span>
      </a>
      <a class="publica__tarjeta publica__tarjeta--sangrada" href="https://ggarciadcz.github.io/revista-global/" target="_blank" rel="noopener">
        <span class="publica__nombre">Revista GLOBAL</span>
        <span class="publica__texto">Ensayo, historia, política y cultura.</span>
        <span class="publica__tapa"><img src="img/global-106.jpg" alt=""></span>
      </a>
      <a class="publica__tarjeta publica__tarjeta--sangrada" href="https://anudopi.funglode.org/" target="_blank" rel="noopener">
        <span class="publica__nombre">ANUDOPI</span>
        <span class="publica__texto">Anuario Dominicano de Propiedad Intelectual.</span>
        <span class="publica__tapa"><img src="img/tapa-anudopi.jpg" alt=""></span>
      </a>
    </div>
  </div>
</section>
</main>

<!-- Libros que solo salen en la búsqueda -->
<template id="mas-libros">
{chr(10).join(map(libro,(27,28,29)))}
</template>

<!-- Pie -->
<footer class="pie" id="contacto">
  <div class="contenedor pie__interior">
    <div class="pie__marca"><img src="img/logo-editorial.png" alt="Editorial Funglode"></div>
    <div class="pie__col pie__contacto">
      <p>C/ César Nicolás Penson #141, La Esperilla.<br>Santo Domingo, República Dominicana.</p>
      <p>Lunes a viernes, de 9:00 a. m. a 5:00 p. m.</p>
    </div>
    <div class="pie__col pie__col--linea pie__enlaces">
      <a href="{T}/quienes-somos/" target="_blank" rel="noopener">Sobre nosotros</a>
      <a href="{T}/contact/" target="_blank" rel="noopener">Contacto</a>
      <a href="{T}/shop/" target="_blank" rel="noopener">Tienda</a>
    </div>
    <div class="pie__col pie__col--linea pie__sociales">
      <div class="pie__titulo">Síguenos</div>
      <div class="pie__redes"><a href="https://www.instagram.com/editorialfunglode/" target="_blank" rel="noopener">Instagram</a><a href="https://www.youtube.com/user/FUNGLODE" target="_blank" rel="noopener">YouTube</a></div>
    </div>
  </div>
  <div class="contenedor pie__legal">Editorial Funglode, una iniciativa de Funglode. Maqueta de diseño: el carrito es de muestra y no procesa compras.{creditos}</div>
</footer>

<!-- Carrito de muestra -->
<dialog class="carrito" id="carrito" aria-labelledby="carrito-titulo">
  <div class="carrito__cab"><h2 id="carrito-titulo">Tu carrito</h2><button type="button" class="carrito__cerrar" id="cerrar-carrito" aria-label="Cerrar"><svg width="22" height="22" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.2" aria-hidden="true"><path d="M6 6l12 12M18 6 6 18"/></svg></button></div>
  <ul class="carrito__lista" id="carrito-lista"></ul>
  <div class="carrito__pie"><div class="carrito__total"><span>Total</span><strong id="carrito-total"></strong></div><p>Carrito de muestra. Las compras se hacen en la tienda actual.</p></div>
</dialog>

<!-- Cambiar entre la versión oscura y la crema. Solo para la maqueta -->
<div class="version" role="group" aria-label="Versión del banner">
  <button type="button" data-version="oscura" aria-pressed="true"><i aria-hidden="true"></i>Oscura</button>
  <button type="button" data-version="crema" aria-pressed="false"><i aria-hidden="true"></i>Crema</button>
</div>

<script src="js/editorial.js"></script>
</body>
</html>
'''
open(M+'index.html','w').write(out)
