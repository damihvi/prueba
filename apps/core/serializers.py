from rest_framework import serializers
from .models import Cliente, Categoria, Producto, Pedido, DetallePedido, Proveedor, Empleado


class ClienteSerializer(serializers.ModelSerializer):
    class Meta:
        model = Cliente
        fields = '__all__'
        read_only_fields = ('fecha_registro',)


class CategoriaSerializer(serializers.ModelSerializer):
    total_productos = serializers.SerializerMethodField()

    class Meta:
        model = Categoria
        fields = '__all__'
        read_only_fields = ('fecha_creacion',)

    def get_total_productos(self, obj):
        return obj.productos.count()


class ProductoSerializer(serializers.ModelSerializer):
    categoria_nombre = serializers.CharField(source='categoria.nombre', read_only=True)
    disponible = serializers.BooleanField(read_only=True)

    class Meta:
        model = Producto
        fields = '__all__'
        read_only_fields = ('fecha_creacion', 'fecha_actualizacion')


class DetallePedidoSerializer(serializers.ModelSerializer):
    producto_nombre = serializers.CharField(source='producto.nombre', read_only=True)

    class Meta:
        model = DetallePedido
        fields = '__all__'
        read_only_fields = ('subtotal',)

    def validate(self, data):
        # Calcular subtotal automáticamente
        if 'cantidad' in data and 'precio_unitario' in data:
            data['subtotal'] = data['cantidad'] * data['precio_unitario']
        return data


class PedidoSerializer(serializers.ModelSerializer):
    cliente_nombre = serializers.CharField(source='cliente.__str__', read_only=True)
    items = DetallePedidoSerializer(many=True, read_only=True)

    class Meta:
        model = Pedido
        fields = '__all__'
        read_only_fields = ('fecha_pedido', 'fecha_actualizacion', 'total')


class PedidoCreateSerializer(serializers.ModelSerializer):
    """Serializer para crear pedidos con sus items"""
    items = DetallePedidoSerializer(many=True)

    class Meta:
        model = Pedido
        fields = '__all__'
        read_only_fields = ('fecha_pedido', 'fecha_actualizacion', 'total')

    def create(self, validated_data):
        items_data = validated_data.pop('items')
        pedido = Pedido.objects.create(**validated_data)
        
        for item_data in items_data:
            DetallePedido.objects.create(pedido=pedido, **item_data)
        
        pedido.calcular_total()
        return pedido


class ProveedorSerializer(serializers.ModelSerializer):
    productos_count = serializers.SerializerMethodField()
    productos_nombres = serializers.SerializerMethodField()

    class Meta:
        model = Proveedor
        fields = '__all__'
        read_only_fields = ('fecha_registro',)

    def get_productos_count(self, obj):
        return obj.productos.count()

    def get_productos_nombres(self, obj):
        return [p.nombre for p in obj.productos.all()[:5]]


class EmpleadoSerializer(serializers.ModelSerializer):
    usuario_username = serializers.CharField(source='usuario.username', read_only=True)
    cargo_display = serializers.CharField(source='get_cargo_display', read_only=True)

    class Meta:
        model = Empleado
        fields = '__all__'


class EmpleadoCreateSerializer(serializers.ModelSerializer):
    """Serializer para crear empleados (requiere menos datos)"""
    class Meta:
        model = Empleado
        exclude = ('usuario',)
