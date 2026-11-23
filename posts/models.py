from django.db import models
from django.utils.text import slugify

class Post(models.Model):
    ESTADOS = [
        ("borrador", "Borrador"),
        ("publicado", "Publicado"),
        ("archivado", "Archivado")
    ]

    titulo = models.CharField(max_length=200)
    contenido = models.TextField()
    autor = models.CharField(max_length=100)
    fecha_creacion = models.DateTimeField(auto_now_add=True)
    estado = models.CharField(max_length=10, choices=ESTADOS, default="borrador")
    slug = models.SlugField(max_length=200, unique=True, blank=True, null=True)
    imagen = models.ImageField(upload_to="posts/", blank=True, null=True)

    def save(self, *args, **kwargs):
        if not self.slug:
            self.slug = slugify(self.titulo)
            
        super().save(*args, **kwargs)


    class Meta:
        ordering = ["-fecha_creacion"]
    def __str__(self):
        return self.titulo
