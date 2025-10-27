from django import forms
from .models import Categoria, Producto

# Formulario para el modelo Categoria
class CategoriaForm(forms.ModelForm):
    class Meta:
        model = Categoria
        fields = ['nombre', 'descripcion', 'estado', 'icono'] 
        widgets = {
            'descripcion': forms.Textarea(attrs={'rows': 3, 'placeholder': 'Descripción de la categoría'}),
            'estado': forms.Select(choices=Categoria.ESTADO_CHOICES),
        }

# Formulario para el modelo Producto
class ProductoForm(forms.ModelForm):
    class Meta:
        model = Producto
        fields = ['nombre', 'descripcion', 'precio', 'stock', 'categoria', 'vendedor_id', 'imagen'] 
        widgets = {
            'descripcion': forms.Textarea(attrs={'rows': 4, 'placeholder': 'Descripción detallada del producto'}),
            'precio': forms.NumberInput(attrs={'step': '0.01'}), 
            'stock': forms.NumberInput(attrs={'min': '0'}),
        }