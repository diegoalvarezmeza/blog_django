# Blog Django

Blog web desarrollado con Django, con publicación de posts, registro de usuarios y perfiles.

## Descripción

El proyecto (`blog_project`) tiene dos aplicaciones:

- **`posts`**: los posts del blog. Se guardan en la base de datos (SQLite) con el modelo `Post` y se pueden crear, ver, editar y eliminar desde el sitio (CRUD) o desde el panel de administración. Cada post puede tener una imagen destacada.
- **`accounts`**: registro, inicio y cierre de sesión, cambio de contraseña y perfil de usuario (biografía, sitio web y avatar).

El diseño usa el tema [Clean Blog](https://startbootstrap.com/theme/clean-blog) de Start Bootstrap (Bootstrap 5).

## Requisitos

- Python 3.12 o superior (Django 6.1.2 no se instala en versiones anteriores).

## Instalación

Clonar el repositorio y entrar a la carpeta:

```bash
git clone https://github.com/diegoalvarezmeza/blog_django
cd blog_django
```

Crear y activar el entorno virtual:

```bash
python -m venv venv
```

En Windows PowerShell:

```powershell
.\venv\Scripts\Activate.ps1
```

En Linux o macOS:

```bash
source venv/bin/activate
```

Instalar dependencias (incluye `pillow` para las imágenes y `python-decouple` para las variables de entorno):

```bash
pip install -r requirements.txt
```

Crear el archivo `.env` a partir del ejemplo y completar una clave secreta:

```bash
cp .env.example .env
```

```env
SECRET_KEY=colocar-una-clave-secreta
DEBUG=True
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

## Migraciones

Cada vez que se modifica un modelo (`models.py`) hay que generar y aplicar las migraciones:

```bash
python manage.py makemigrations   # crea los archivos en <app>/migrations/
python manage.py migrate          # aplica los cambios a la base de datos
python manage.py showmigrations   # muestra cuáles están aplicadas
```

## Modelos

### `Post` (`posts/models.py`)

| Campo            | Tipo              | Detalle                                                         |
|------------------|-------------------|-----------------------------------------------------------------|
| `titulo`         | `CharField(200)`  | Título del post.                                                |
| `contenido`      | `TextField`       | Cuerpo del post.                                                |
| `autor`          | `CharField(100)`  | Nombre del autor. Al crear un post se completa con el usuario logueado. |
| `fecha_creacion` | `DateTimeField`   | Se completa automáticamente al crear (`auto_now_add`).          |
| `estado`         | `CharField(10)`   | `borrador` (por defecto), `publicado` o `archivado`.            |
| `slug`           | `SlugField(200)`  | Único. Si queda vacío se genera a partir del título al guardar. |
| `imagen`         | `ImageField`      | Opcional. Se sube a `media/posts/`.                             |

Los posts se ordenan por fecha de creación descendente.

### `Perfil` (`accounts/models.py`)

| Campo        | Tipo                  | Detalle                                                  |
|--------------|-----------------------|----------------------------------------------------------|
| `user`       | `OneToOneField(User)` | Usuario dueño del perfil (`user.perfil`).                |
| `biografia`  | `TextField(500)`      | Opcional.                                                |
| `link_web`   | `URLField(200)`       | Opcional.                                                |
| `avatar`     | `ImageField`          | Opcional. Se sube a `media/avatares/`. Si no hay, se muestra una imagen por defecto. |

El perfil se crea al registrarse. Si un usuario no tiene perfil (por ejemplo, un superusuario creado por consola), se crea automáticamente al entrar a "Ver perfil" o "Editar perfil".

### Admin

- **`Post`**: columnas de título, fecha, autor y estado (editable desde el listado), búsqueda por título, contenido y autor, filtros por estado y fecha, y `slug` autocompletado a partir del título.
- **`Perfil`**: registrado con la configuración por defecto.

## Formularios

- **`PostForm`** (`posts/forms.py`): `ModelForm` con `titulo`, `contenido`, `autor`, `estado` e `imagen`, con etiquetas en español y placeholders.
- **`RegistroUsuarioForm`** (`accounts/forms.py`): extiende `UserCreationForm` y agrega `email` obligatorio.
- **`PerfilForm`** (`accounts/forms.py`): `ModelForm` con `biografia`, `link_web` y `avatar`.

## Rutas disponibles

### App `posts` (incluida en la raíz)

| URL                  | Vista           | Nombre (`name`)  | Plantilla                        | Requiere login |
|----------------------|-----------------|------------------|----------------------------------|:--------------:|
| `/`                  | `inicio`        | `inicio`         | `posts/inicio.html`              |                |
| `/posts/`            | `lista_posts`   | `lista_posts`    | `posts/lista_posts.html`         |                |
| `/acerca/`           | `acerca`        | `acerca`         | `posts/acerca.html`              |                |
| `/crear/`            | `crear_post`    | `crear_post`     | `posts/post_form.html`           | ✅             |
| `/<slug>/`           | `detalle_post`  | `detalle_post`   | `posts/detalle_post.html`        |                |
| `/<slug>/editar/`    | `editar_post`   | `editar_post`    | `posts/post_form.html`           | ✅             |
| `/<slug>/eliminar/`  | `eliminar_post` | `eliminar_post`  | `posts/post_confirm_delete.html` | ✅             |

### App `accounts` (incluida en `/accounts/`)

| URL                            | Vista                    | Nombre (`name`)        | Plantilla                            | Requiere login |
|--------------------------------|--------------------------|------------------------|--------------------------------------|:--------------:|
| `/accounts/registro/`          | `registro`               | `registro`             | `accounts/registro.html`             |                |
| `/accounts/login/`             | `LoginView`              | `login`                | `accounts/login.html`                |                |
| `/accounts/logout/`            | `LogoutView` (POST)      | `logout`               | —                                    | ✅             |
| `/accounts/perfil/`            | `perfil`                 | `perfil`               | `accounts/perfil.html`               | ✅             |
| `/accounts/perfil/editar/`     | `editar_perfil`          | `editar_perfil`        | `accounts/editar_perfil.html`        | ✅             |
| `/accounts/password/cambiar/`  | `PasswordChangeView`     | `password_change`      | `accounts/password_change.html`      | ✅             |
| `/accounts/password/cambiada/` | `PasswordChangeDoneView` | `password_change_done` | `accounts/password_change_done.html` | ✅             |

### Otras

| URL          | Descripción                                  |
|--------------|----------------------------------------------|
| `/admin/`    | Panel de administración de Django.           |
| `/media/...` | Archivos subidos (solo con `DEBUG = True`).  |

## Autenticación y permisos

- Crear, editar y eliminar posts, ver y editar el perfil y cambiar la contraseña requieren tener la sesión iniciada.
- La protección está en las **vistas**, con `@login_required` (o las vistas de Django que ya lo exigen). Ocultar un botón en la plantilla no alcanza: sin sesión, entrar directamente a la URL redirige al login (`LOGIN_URL = "login"`) y, después de iniciar sesión, vuelve a la página pedida (`?next=`).
- Después de iniciar sesión se redirige al listado de posts (`LOGIN_REDIRECT_URL = "lista_posts"`).
- El cierre de sesión se hace con un formulario `POST`, como exige Django desde la versión 5.

## Vistas

### `posts/views.py`

- **`inicio`**: página de inicio.
- **`lista_posts`**: posts con estado `publicado`, del más reciente al más antiguo.
- **`acerca`**: página "Acerca de".
- **`crear_post`**: muestra `PostForm`; al guardar asigna como autor al usuario logueado y redirige al listado.
- **`detalle_post`**: busca el post por `slug` (404 si no existe) y muestra su información, imagen y enlaces para editar, eliminar o volver.
- **`editar_post`**: carga el post en `PostForm`, muestra la imagen actual y al guardar redirige al detalle.
- **`eliminar_post`**: pide confirmación; al confirmar (POST) elimina el post y redirige al listado.

> Nota: los posts nuevos se crean como `borrador` por defecto y el listado solo muestra los `publicado`, así que para verlos en `/posts/` hay que elegir el estado "Publicado" en el formulario.

### `accounts/views.py`

- **`registro`**: muestra `RegistroUsuarioForm`; al registrarse crea el usuario y su `Perfil` y redirige al login.
- **`perfil`**: muestra avatar, usuario, email, biografía y sitio web del usuario logueado.
- **`editar_perfil`**: muestra `PerfilForm` (incluida la subida del avatar) y al guardar redirige al listado de posts.

## Plantillas y diseño

Todas las páginas extienden **`posts/post.html`**, la plantilla base adaptada del tema Clean Blog. Incluye:

- Barra de navegación con Inicio, Ver posts, Crear post (solo con sesión iniciada) y Acerca de. Con sesión iniciada muestra el avatar y el nombre del usuario (enlace al perfil), Editar perfil y Salir; sin sesión muestra Iniciar sesión y Crear cuenta.
- Encabezado con imagen de fondo y footer.

Cada página puede rellenar estos bloques:

| Bloque             | Uso                                                        |
|--------------------|------------------------------------------------------------|
| `title`            | Texto de la pestaña del navegador.                         |
| `header_titulo`    | Título grande del encabezado (por defecto, el del blog).   |
| `header_subtitulo` | Subtítulo del encabezado.                                  |
| `header_meta`      | Línea pequeña del encabezado (por ejemplo, autor y fecha). |
| `header_imagen`    | URL de la imagen de fondo del encabezado.                  |
| `content`          | Contenido principal de la página.                          |

Ejemplo (`detalle_post.html`):

```django
{% extends "posts/post.html" %}

{% block title %}{{ post.titulo }} | Mi Blog{% endblock %}
{% block header_titulo %}{{ post.titulo }}{% endblock %}
{% block header_meta %}Publicado por {{ post.autor }} el {{ post.fecha_creacion|date:"d/m/Y" }}{% endblock %}

{% block content %}
    ...
{% endblock %}
```

## Archivos subidos (media)

En `blog_project/settings.py`:

```python
MEDIA_URL = "/media/"
MEDIA_ROOT = BASE_DIR / "media"
```

En desarrollo (`DEBUG = True`), `blog_project/urls.py` sirve estos archivos con `static()`. Las imágenes de los posts se guardan en `media/posts/` y los avatares en `media/avatares/`.

## Estructura del proyecto

```
blog_django/
├── blog_project/                 # Configuración (settings, urls)
├── posts/
│   ├── models.py                 # Post
│   ├── admin.py
│   ├── forms.py                  # PostForm
│   ├── views.py                  # Vistas del blog y CRUD de posts
│   ├── urls.py
│   ├── migrations/
│   ├── templates/posts/
│   │   ├── post.html             # Plantilla base (tema Clean Blog)
│   │   ├── inicio.html
│   │   ├── lista_posts.html
│   │   ├── acerca.html
│   │   ├── detalle_post.html
│   │   ├── post_form.html        # Creación y edición
│   │   └── post_confirm_delete.html
│   └── static/posts/
│       ├── css/styles.css        # CSS del tema (incluye Bootstrap)
│       ├── css/style.css         # Estilos propios (avatar, botón Salir)
│       ├── js/scripts.js         # JS del tema (menú al hacer scroll)
│       └── assets/               # Favicon e imágenes de fondo del tema
├── accounts/
│   ├── models.py                 # Perfil
│   ├── admin.py
│   ├── forms.py                  # RegistroUsuarioForm, PerfilForm
│   ├── views.py                  # registro, perfil, editar_perfil
│   ├── urls.py
│   ├── migrations/
│   └── templates/accounts/
│       ├── registro.html
│       ├── login.html
│       ├── perfil.html
│       ├── editar_perfil.html
│       ├── password_change.html
│       └── password_change_done.html
├── .env.example
├── manage.py
└── requirements.txt
```
