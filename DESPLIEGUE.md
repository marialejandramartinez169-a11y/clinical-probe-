# Publicar en línea (Streamlit Community Cloud)

> ⚠️ Streamlit Community Cloud es un servicio gratuito de terceros. Los datos quedan en sus servidores,
> el disco **no es permanente** (se pierde todo si la app se reinicia o se duerme por inactividad) y no
> tiene acuerdos de protección de datos de salud. **No es apto para datos reales de pacientes sin
> autorización institucional.** Exporte sus notas (Word/PDF) después de cada uso.

1. El código debe estar en un repositorio **privado** de GitHub (nunca suba la carpeta de datos ni `secrets.toml`).
2. Entre a https://share.streamlit.io con su cuenta de GitHub → **Create app** → elija el repositorio,
   rama `main`, archivo `app.py`.
3. En **Advanced settings**: Python **3.13** y en **Secrets** pegue:
   `APP_PASSWORD = "una-contraseña-larga-que-solo-usted-conozca"`
4. **Deploy**. Sin esa contraseña la app se niega a abrir.
5. En **Share** de la app, déjela visible solo para las personas que usted invite por correo.

Diferencias con la versión local: no hay IA local (Ollama) — funciona en modo manual; los datos pueden
perderse al reiniciar; cualquier persona con el enlace ve la pantalla de contraseña.
