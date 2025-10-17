from django.contrib import admin
from .models import Producto, Categoria

class ProductoAdmin(admin.ModelAdmin):
    list_display = ('nombre', 'precio', 'stock', 'categoria')
    search_fields = ('nombre',)
    list_filter = ('categoria', 'stock')

class CategoriaAdmin(admin.ModelAdmin):
    list_display = ('nombre',) 

admin.site.register(Producto, ProductoAdmin)
admin.site.register(Categoria, CategoriaAdmin)