# TecnarWeb (Django) - Conversión parcial 2

Proyecto Django preparado para usar **Supabase (Postgres)** como base de datos y desplegar en **Render**.

## Pasos locales
1. Crear entorno virtual: `python -m venv venv && source venv/bin/activate`
2. Instalar dependencias: `pip install -r requirements.txt`
3. Copiar `.env.example` a `.env` y configurar `DATABASE_URL` (la URL de Supabase).
4. Ejecutar migraciones:
   ```bash
   python manage.py migrate
   python manage.py createsuperuser
   python manage.py runserver
   ```

## Deploy en Render (resumen)
1. Subir repo a GitHub.
2. Crear Web Service en Render, conectar repo.
3. Build command: `pip install -r requirements.txt && python manage.py collectstatic --noinput`
   Start command: `gunicorn tecnarweb.wsgi --log-file -`
4. Configurar variables de entorno en Render: `DATABASE_URL`, `SECRET_KEY`, `ALLOWED_HOSTS`.
5. Ejecutar migraciones desde la consola de Render: `python manage.py migrate --noinput`

## Notas
- Este proyecto usa el modelo `Cliente` como ejemplo. Usuarios usan el auth de Django.
- Para usar MongoDB o Firebase, hay una sección en el README para alternativas.
