# Fondo ASCII latino

Cara de pantalla completa para Omalauncher, escrita en español para la
comunidad latina. Nació con ayuda de OpenCode. Las imágenes son originales, generadas con duck.ai.

Muestra arte en ASCII con tres efectos: giro 3D de 360°, lluvia Matrix y
enjambre que arma la imagen siguiente. Trae cinco paletas, reloj centrado
y titulares de videojuegos. El botón «+ foto» abre una galería editable:
añade hasta 30 fotos tuyas, cambia cualquier fondo, quita imágenes de la
rotación o restaura los siete fondos originales. El borde amarillo marca
la imagen actual.


## Haz tu versión con tu agente

Puedes cambiar las imágenes y el nicho de noticias con el agente que uses:
OpenCode, Claude Code, Codex u otro. Pega este prompt en tu agente, dentro
de la carpeta de widgets de Omalauncher:

```text
Edita face.owl y crea mi versión del fondo ASCII latino.
Cambia el nicho de noticias a <TU TEMA> en la línea source news:
actualiza q=, el encabezado NOTICIAS y el título de screen.
Reemplaza las imágenes asset b1 a b7 por <TUS IMÁGENES>, a 300x669.
Conserva los textos en español y el meta en inglés.
No agregues tokens, rutas personales ni ubicación fija.
Al final corre owl-check face.owl y muéstrame la vista previa.
```

### Cambiar el nicho RSS

La línea `source news` lee Google Noticias en español latinoamericano
(`hl=es-419`). Cambia el tema en `q=` y, si quieres otro país, cambia
`gl=` y `ceid=` por el tuyo. Después cambia los textos
`NOTICIAS · VIDEOJUEGOS` y `Videojuegos · noticias` por tu nicho.

### Cambiar las imágenes

Las siete imágenes viven como `asset b1` a `asset b7`, en base64, a
300x669. Tu agente puede reemplazarlas por imágenes tuyas del mismo tamaño.
Usa imágenes propias o con permiso de uso.

## Licencia

El código y las imágenes originales usan licencia MIT. Si cambias las
imágenes, usa imágenes propias o con permiso antes de publicar tu
versión en la tienda.
