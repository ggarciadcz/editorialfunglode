# Portada de Editorial Funglode (maqueta)

Propuesta de diseño para la portada de la tienda de Editorial Funglode, en la misma línea que Revista GLOBAL. Es HTML, CSS y JavaScript, sin dependencias. No es la tienda real: el carrito es de muestra.

## Verla

En la web: https://ggarciadcz.github.io/editorialfunglode/

Sin conexión: descarga el repositorio (Code > Download ZIP), descomprímelo y abre `index.html` en el navegador.

## Contenido

- `index.html`: la página. La genera `herramientas/build.py`, así que los cambios de contenido van en ese archivo.
- `css/global.css`: estilos de Revista GLOBAL. `css/editorial.css`: lo que se suma para la Editorial. `css/cine.css`: el banner oscuro y la cabecera sobre él. `css/crema.css`: la versión crema del banner y el botón para cambiar entre las dos.
- `js/editorial.js`: banner, mega menús, carruseles, buscador y carrito de muestra.
- `img/`: portadas, fotos y logos.

## Pendiente antes de ponerla en línea

- **Fotos de fondo del banner:** son provisionales, de Wikimedia Commons, y hay que cambiarlas por fotos propias. Están recortadas.
  - `fondo-guitarra.jpg`: [Pisethinfo](https://commons.wikimedia.org/wiki/File:Close-up_Acoustic_Guitar.jpg), [CC BY-SA 3.0](https://creativecommons.org/licenses/by-sa/3.0/)
  - `fondo-iglesia.jpg`: [Dr. Thomas Liptak](https://commons.wikimedia.org/wiki/File:Saman%C3%A1_San_Pedro_Evangelical_Church_(La_Churcha).jpg), [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/)
  - `fondo-congreso.jpg`: [Cacen Gymraeg](https://commons.wikimedia.org/wiki/File:Antiguo_Congreso_Nacional,_CABA_04.jpg), [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/)
  - `fondo-city-college.jpg`: [King of Hearts](https://commons.wikimedia.org/wiki/File:City_College_of_New_York_November_2016.jpg), [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/)
- **Fotos de autores:** falta la de Elina María Cruz. Las demás se pueden cambiar si los autores mandan otras.
- **Tipografías:** las definitivas son de Adobe Fonts y solo cargan en dominios autorizados. Mientras tanto se ven Libre Caslon Text y Figtree.
- **Páginas internas:** todavía no existen las de temas, colecciones, autores y noticias, así que esos enlaces llevan a secciones de la portada o a la tienda actual.
