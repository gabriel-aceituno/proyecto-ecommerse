# productos/urls.py

from django.urls import path
from . import views

urlpatterns = [
    path('', views.pagina_principal, name='principal'),

    path('categoria/<int:categoria_id>/', views.productos_por_categoria, name='productos_por_categoria'),

    path('producto/<int:producto_id>/', views.detalle_producto, name='detalle_producto'),
]