from django.shortcuts import render, get_object_or_404, redirect
from .models import Categoria, Producto
from .forms import CategoriaForm, ProductoForm

# --- Vistas para PRODUCTOS ---
def listar_productos(request):
    productos = Producto.objects.all().select_related('categoria')
    return render(request, 'listar_productos.html', {'productos': productos})

def detalle_producto(request, producto_id):
    producto = get_object_or_404(Producto.objects.select_related('categoria'), id=producto_id)
    return render(request, 'detalle_producto.html', {'producto': producto})

def crear_producto(request):
    if request.method == 'POST':
        # Pasando request.FILES para la imagen
        form = ProductoForm(request.POST, request.FILES) 
        if form.is_valid():
            form.save()
            return redirect('app_Mercadolibre:listar_productos')
    else:
        form = ProductoForm()
    return render(request, 'formulario_producto.html', {'form': form, 'titulo': 'Publicar Nuevo Producto'})

def editar_producto(request, producto_id):
    producto = get_object_or_404(Producto, id=producto_id)
    if request.method == 'POST':
        # Pasando request.FILES para la imagen
        form = ProductoForm(request.POST, request.FILES, instance=producto)
        if form.is_valid():
            form.save()
            return redirect('app_Mercadolibre:detalle_producto', producto_id=producto.id)
    else:
        form = ProductoForm(instance=producto)
    return render(request, 'formulario_producto.html', {'form': form, 'titulo': f'Editar "{producto.nombre}"'})

def borrar_producto(request, producto_id):
    producto = get_object_or_404(Producto, id=producto_id)
    if request.method == 'POST':
        producto.delete()
        return redirect('app_Mercadolibre:listar_productos')
    return render(request, 'confirmar_borrar_producto.html', {'producto': producto})

# --- Vistas para CATEGORIAS ---
def listar_categorias(request):
    categorias = Categoria.objects.all()
    return render(request, 'listar_categorias.html', {'categorias': categorias})

def detalle_categoria(request, categoria_id):
    categoria = get_object_or_404(Categoria, id=categoria_id)
    productos = categoria.productos.all()
    return render(request, 'detalle_categoria.html', {'categoria': categoria, 'productos': productos})

def crear_categoria(request):
    if request.method == 'POST':
        # Pasando request.FILES para el ícono
        form = CategoriaForm(request.POST, request.FILES)
        if form.is_valid():
            form.save()
            return redirect('app_Mercadolibre:listar_categorias')
    else:
        form = CategoriaForm()
    return render(request, 'formulario_categoria.html', {'form': form, 'titulo': 'Crear Nueva Categoría'})

def editar_categoria(request, categoria_id):
    categoria = get_object_or_404(Categoria, id=categoria_id)
    if request.method == 'POST':
        # Pasando request.FILES para el ícono
        form = CategoriaForm(request.POST, request.FILES, instance=categoria)
        if form.is_valid():
            form.save()
            return redirect('app_Mercadolibre:detalle_categoria', categoria_id=categoria.id)
    else:
        form = CategoriaForm(instance=categoria)
    return render(request, 'formulario_categoria.html', {'form': form, 'titulo': f'Editar "{categoria.nombre}"'})

def borrar_categoria(request, categoria_id):
    categoria = get_object_or_404(Categoria, id=categoria_id)
    if request.method == 'POST':
        categoria.delete()
        return redirect('app_Mercadolibre:listar_categorias')
    return render(request, 'confirmar_borrar_categoria.html', {'categoria': categoria})