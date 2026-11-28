# Blog Django

Proyecto base de un blog web desarrollado con Django.

## Descripción

Este repositorio contiene un blog construido con Django. Incluye la configuración base del proyecto (`blog_project`) y una aplicación llamada `posts`, que define el modelo, formularios, vistas, rutas, plantillas y archivos estáticos del sitio.

Los posts se guardan en la base de datos (SQLite) mediante el modelo `Post` y se pueden crear, ver, editar y eliminar desde el sitio (CRUD) o desde el panel de administración. Cada post puede tener una imagen destacada.

## Requisitos

- Python 3.12 o superior (Django 6.1.2 no se instala en versiones anteriores).

## Instalación

Clonar el repositorio:

```bash
git clone https://github.com/diegoalvarezmeza/blog_django
```

Entrar a la carpeta del proyecto:

```bash
cd blog_django
```

Crear entorno virtual:

```bash
python -m venv venv
```

Activar entorno virtual:

En Windows PowerShell:

```powershell
.\venv\Scripts\Activate.ps1
```

En Linux o macOS:

```bash
source venv/bin/activate
```

Instalar dependencias (incluye `pillow`, necesario para el campo de imagen):

```bash
pip install -r requirements.txt
```

Aplicar las migraciones:

```bash
python manage.py migrate
```

(Opcional) Crear un superusuario para acceder al admin:

```bash
python manage.py createsuperuser
```

Ejecutar el servidor:

```bash
python manage.py runserver
```

Abrir en el navegador: http://127.0.0.1:8000/

## Modelo `Post`

Definido en `posts/models.py`:

| Campo            | Tipo              | Detalle                                                        |
|------------------|-------------------|----------------------------------------------------------------|
| `titulo`         | `CharField(200)`  | Título del post.                                               |
| `contenido`      | `TextField`       | Cuerpo del post.                                               |
| `autor`          | `CharField(100)`  | Nombre del autor.                                              |
| `fecha_creacion` | `DateTimeField`   | Se completa automáticamente al crear (`auto_now_add`).         |
| `estado`         | `CharField(10)`   | `borrador` (por defecto), `publicado` o `archivado`.           |
| `slug`           | `SlugField(200)`  | Único. Si queda vacío se genera a partir del título al guardar.|
| `imagen`         | `ImageField`      | Opcional. Se sube a `media/posts/`.                            |

Los posts se ordenan por fecha de creación descendente.

### Admin

`posts/admin.py` registra `Post` con:

- Columnas: título, fecha de creación, autor y estado (el estado se puede editar desde el listado).
- Búsqueda por título, contenido y autor.
- Filtros por estado y fecha de creación.
- El `slug` se autocompleta a partir del título.

## Formulario

Definido en `posts/forms.py`:

- **`PostForm`** (`ModelForm`): campos `titulo`, `contenido`, `autor`, `estado` e `imagen`, con etiquetas en español y placeholders.

## Rutas disponibles

Las rutas de la app `posts` se incluyen en la raíz del proyecto desde `blog_project/urls.py`.

| URL                  | Vista           | Nombre (`name`)  | Plantilla                        | Descripción                                   |
|----------------------|-----------------|------------------|----------------------------------|-----------------------------------------------|
| `/`                  | `inicio`        | `inicio`         | `posts/inicio.html`              | Página de inicio del blog.                    |
| `/posts/`            | `lista_posts`   | `lista_posts`    | `posts/lista_posts.html`         | Listado de posts publicados.                  |
| `/acerca/`           | `acerca`        | `acerca`         | `posts/acerca.html`              | Información sobre el blog.                    |
| `/crear/`            | `crear_post`    | `crear_post`     | `posts/post_form.html`           | Formulario para crear un post.                |
| `/<slug>/`           | `detalle_post`  | `detalle_post`   | `posts/detalle_post.html`        | Detalle de un post.                           |
| `/<slug>/editar/`    | `editar_post`   | `editar_post`    | `posts/post_form.html`           | Formulario para editar un post.               |
| `/<slug>/eliminar/`  | `eliminar_post` | `eliminar_post`  | `posts/post_confirm_delete.html` | Confirmación para eliminar un post.           |
| `/admin/`            | —               | —                | —                                | Panel de administración de Django.            |
| `/media/...`         | —               | —                | —                                | Archivos subidos (solo con `DEBUG = True`).   |

## Vistas

Definidas en `posts/views.py`:

- **`inicio`**: renderiza la página de inicio.
- **`lista_posts`**: obtiene los posts con estado `publicado`, ordenados del más reciente al más antiguo.
- **`acerca`**: renderiza la página "Acerca de".
- **`crear_post`**: muestra `PostForm` y, al enviarlo con datos válidos (incluida la imagen), guarda el post y redirige al listado.
- **`detalle_post`**: busca el post por `slug` (404 si no existe) y muestra su información, imagen y enlaces para editar, eliminar o volver.
- **`editar_post`**: carga el post en `PostForm`, muestra la imagen actual y al guardar redirige al detalle.
- **`eliminar_post`**: pide confirmación; al confirmar (POST) elimina el post y redirige al listado.

> Nota: los posts nuevos se crean como `borrador` por defecto, y el listado solo muestra los `publicado`, así que para verlos en `/posts/` hay que elegir el estado "Publicado" en el formulario.

## Archivos subidos (media)

En `blog_project/settings.py` se configuran:

```python
MEDIA_URL = "/media/"
MEDIA_ROOT = BASE_DIR / "media"
```

En desarrollo (`DEBUG = True`), `blog_project/urls.py` sirve estos archivos con `static()`.

## Estructura de la app `posts`

```
posts/
├── models.py                 # Modelo Post
├── admin.py                  # Configuración del admin
├── forms.py                  # PostForm
├── views.py                  # Vistas del blog y CRUD de posts
├── urls.py                   # Rutas de la app
├── migrations/
├── templates/posts/
│   ├── base.html             # Plantilla base (header, navegación y footer)
│   ├── inicio.html
│   ├── lista_posts.html      # Listado con imagen, resumen, autor, estado y fecha
│   ├── acerca.html
│   ├── detalle_post.html     # Detalle del post con enlaces a editar/eliminar
│   ├── post_form.html        # Formulario de creación y edición
│   └── post_confirm_delete.html
└── static/posts/
    ├── css/style.css
    └── js/main.js
```

Todas las páginas extienden `base.html`, que carga los estilos y muestra el menú de navegación con enlaces a Inicio, Posts y Acerca de usando `{% url %}`.
