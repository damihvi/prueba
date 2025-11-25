from django.contrib import admin
from .models import Cliente, Categoria, Producto, Pedido, DetallePedido, Proveedor, Empleado


@admin.register(Cliente)
class ClienteAdmin(admin.ModelAdmin):
    list_display = ('id', 'nombre', 'apellido', 'email', 'telefono', 'ciudad', 'activo', 'fecha_registro')
    list_filter = ('activo', 'ciudad', 'pais', 'fecha_registro')
    search_fields = ('nombre', 'apellido', 'email', 'telefono')
    list_editable = ('activo',)
    date_hierarchy = 'fecha_registro'
    ordering = ('-fecha_registro',)


@admin.register(Categoria)
class CategoriaAdmin(admin.ModelAdmin):
    list_display = ('id', 'nombre', 'activo', 'fecha_creacion')
    list_filter = ('activo', 'fecha_creacion')
    search_fields = ('nombre', 'descripcion')
    list_editable = ('activo',)
    prepopulated_fields = {'nombre': ()}


@admin.register(Producto)
class ProductoAdmin(admin.ModelAdmin):
    list_display = ('id', 'nombre', 'categoria', 'precio', 'stock', 'codigo_sku', 'activo', 'fecha_creacion')
    list_filter = ('activo', 'categoria', 'fecha_creacion')
    search_fields = ('nombre', 'descripcion', 'codigo_sku')
    list_editable = ('precio', 'stock', 'activo')
    date_hierarchy = 'fecha_creacion'
    ordering = ('-fecha_creacion',)
    readonly_fields = ('fecha_creacion', 'fecha_actualizacion')


class DetallePedidoInline(admin.TabularInline):
    model = DetallePedido
    extra = 1
    readonly_fields = ('subtotal',)


@admin.register(Pedido)
class PedidoAdmin(admin.ModelAdmin):
    list_display = ('id', 'cliente', 'fecha_pedido', 'estado', 'total')
    list_filter = ('estado', 'fecha_pedido')
    search_fields = ('cliente__nombre', 'cliente__apellido', 'cliente__email')
    date_hierarchy = 'fecha_pedido'
    ordering = ('-fecha_pedido',)
    readonly_fields = ('fecha_pedido', 'fecha_actualizacion')
    inlines = [DetallePedidoInline]

    def save_model(self, request, obj, form, change):
        super().save_model(request, obj, form, change)
        obj.calcular_total()


@admin.register(DetallePedido)
class DetallePedidoAdmin(admin.ModelAdmin):
    list_display = ('id', 'pedido', 'producto', 'cantidad', 'precio_unitario', 'subtotal')
    list_filter = ('pedido__estado',)
    search_fields = ('producto__nombre', 'pedido__id')
    readonly_fields = ('subtotal',)


@admin.register(Proveedor)
class ProveedorAdmin(admin.ModelAdmin):
    list_display = ('id', 'empresa', 'nombre', 'email', 'telefono', 'ciudad', 'activo')
    list_filter = ('activo', 'ciudad', 'pais', 'fecha_registro')
    search_fields = ('nombre', 'empresa', 'email', 'telefono')
    list_editable = ('activo',)
    date_hierarchy = 'fecha_registro'
    filter_horizontal = ('productos',)


@admin.register(Empleado)
class EmpleadoAdmin(admin.ModelAdmin):
    list_display = ('id', 'nombre', 'apellido', 'cargo', 'telefono', 'salario', 'activo')
    list_filter = ('activo', 'cargo', 'fecha_contratacion')
    search_fields = ('nombre', 'apellido', 'usuario__username', 'telefono')
    list_editable = ('activo',)
    date_hierarchy = 'fecha_contratacion'
    readonly_fields = ('usuario',)
    ordering = ('apellido', 'nombre')


# Personalización del admin site
admin.site.site_header = "Administración del Sistema"
admin.site.site_title = "Mi Sistema"
admin.site.index_title = "Panel de Administración"
