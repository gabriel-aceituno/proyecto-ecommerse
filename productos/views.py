from django.shortcuts import render, get_object_or_404
from .models import Producto, Categoria

def pagina_principal(request):
    productos = Producto.objects.all()

    categorias = Categoria.objects.all() 
    
    context = {'productos': productos, 'categorias': categorias}
    return render(request, 'productos/principal.html', context)

def productos_por_categoria(request, categoria_id):
    categoria = get_object_or_404(Categoria, pk=categoria_id)
    productos = Producto.objects.filter(categoria=categoria)

    categorias = Categoria.objects.all() 
    
    context = {'productos': productos, 'categorias': categorias, 'categoria_actual': categoria}
    return render(request, 'productos/categoria.html', context)

def detalle_producto(request, producto_id):
    producto = get_object_or_404(Producto, pk=producto_id)
    return render(request, 'productos/detalle.html', {'producto': producto})