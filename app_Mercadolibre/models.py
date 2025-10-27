from django.db import models

# Modelo para la tabla Categoria
class Categoria(models.Model):
    nombre = models.CharField(max_length=100, unique=True)
    descripcion = models.TextField(blank=True, null=True)
    
    ESTADO_CHOICES = [
        ('ACTIVO', 'Activo'),
        ('INACTIVO', 'Inactivo'),
    ]
    estado = models.CharField(
        max_length=8, 
        choices=ESTADO_CHOICES, 
        default='ACTIVO'
    )
    
    fecha_creacion = models.DateField(auto_now_add=True)

    # Campo de Imagen para Categoría
    icono = models.ImageField(
        upload_to='categorias_iconos/', 
        blank=True, 
        null=True,
        verbose_name="Ícono/Imagen de Categoría"
    )

    def __str__(self):
        return self.nombre

    class Meta:
        verbose_name = "Categoría"
        verbose_name_plural = "Categorías"
        ordering = ['nombre']

# Modelo para la tabla Productos
class Producto(models.Model):
    nombre = models.CharField(max_length=200)
    descripcion = models.TextField(blank=True, null=True)
    precio = models.DecimalField(max_digits=10, decimal_places=2)
    stock = models.IntegerField(default=0)
    
    categoria = models.ForeignKey(
        Categoria, 
        on_delete=models.CASCADE, 
        related_name='productos',
        verbose_name="Categoría"
    )
    
    vendedor_id = models.IntegerField(verbose_name="ID del Vendedor", help_text="ID del usuario/vendedor que publica el producto")

    # Campo de Imagen para Producto
    imagen = models.ImageField(
        upload_to='productos_imagenes/',
        blank=True, 
        null=True,
        verbose_name="Imagen del Producto"
    )

    def __str__(self):
        return f"{self.nombre} ({self.categoria.nombre})"

    class Meta:
        verbose_name = "Producto"
        verbose_name_plural = "Productos"
        ordering = ['nombre']