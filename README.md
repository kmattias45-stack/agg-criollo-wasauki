# Diario de Agg Criollo Wasauki

Un álbum en español con una ficha de identidad, diez entradas cronológicas y las 18 fotos del documento de Word. Los filtros por mes y tema se aplican a la línea del tiempo y a la galería.

## Abrir en PyCharm

1. Descomprime el ZIP y abre esta carpeta como proyecto en PyCharm.
2. Configura un intérprete de Python 3.12 con un entorno virtual para el proyecto.
3. Abre la terminal de PyCharm con ese entorno activo y ejecuta:

   ```bash
   python -m pip install -r requirements.txt
   python -m streamlit run app.py
   ```

4. Abre en tu navegador la dirección local que indica Streamlit. Para detener la app, vuelve a la terminal y pulsa Ctrl+C.

## Publicar en Streamlit Community Cloud

1. Revisa primero las fotos y los datos personales. La app pública y un repositorio público permiten que otras personas vean o copien las fotos. Pide permiso a quienes aparezcan antes de publicar. Revisa también nombres, caras, lugares reconocibles y metadatos. Para compartir con un grupo reducido, usa un repositorio privado y restringe el acceso a la app.
2. Sube el contenido de esta carpeta a GitHub, incluyendo `fotos/`, `datos/` y `.streamlit/`.
3. En Community Cloud, elige **Create app**, selecciona el repositorio y su rama, e indica `app.py` como archivo principal.
4. En las opciones avanzadas, elige Python 3.12. Tras desplegar, revisa los permisos en **App settings → Sharing**.

[Guía oficial de despliegue](https://docs.streamlit.io/deploy/streamlit-community-cloud/deploy-your-app/deploy) · [Privacidad y acceso](https://docs.streamlit.io/deploy/streamlit-community-cloud/share-your-app)

## Archivos

- `app.py` muestra el diario y gestiona los filtros.
- `datos/diario.json` guarda la ficha, las entradas y sus fotos en orden. Una reflexión con valor `null` se muestra como pendiente.
- `fotos/` conserva los archivos originales incrustados en el Word. Cada nombre indica la fecha y su posición dentro de la entrada.
- `.streamlit/config.toml` define los colores y la tipografía.
- `requirements.txt` fija la versión de Streamlit comprobada con Python 3.12.

Se corrigieron tildes y errores de escritura. El encabezado incompleto del 4 de noviembre se tituló «El sueño de volar» a partir del relato. El pasaje del 12 de noviembre se presenta como humor del diario.
