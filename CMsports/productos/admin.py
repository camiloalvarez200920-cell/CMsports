from django.contrib import admin
from .models import Categoria, Producto

@admin.register(Producto)
class ProductoAdmin(admin.ModelAdmin):  # Agregar las marcas
    list_display = ('nombre', 'categoria', 'precio', 'disponible')
    list_filter = ('categoria', 'disponible')

@admin.register(Categoria)
class CategoriaAdmin(admin.ModelAdmin): 
    pass
