from rest_framework import viewsets, filters, status
from rest_framework.decorators import action
from rest_framework.response import Response
from django_filters.rest_framework import DjangoFilterBackend
from .models import Cliente, Categoria, Producto, Pedido, DetallePedido, Proveedor, Empleado
from .serializers import (
    ClienteSerializer, CategoriaSerializer, ProductoSerializer,
    PedidoSerializer, PedidoCreateSerializer, DetallePedidoSerializer,
    ProveedorSerializer, EmpleadoSerializer, EmpleadoCreateSerializer
)


class ClienteViewSet(viewsets.ModelViewSet):
    """
    API endpoint para gestionar clientes.
    
    GET /api/clientes/ - Lista todos los clientes
    POST /api/clientes/ - Crea un nuevo cliente
    GET /api/clientes/{id}/ - Detalle de un cliente
    PUT /api/clientes/{id}/ - Actualiza un cliente
    PATCH /api/clientes/{id}/ - Actualiza parcialmente un cliente
    DELETE /api/clientes/{id}/ - Elimina un cliente
    GET /api/clientes/activos/ - Lista solo clientes activos
    """
    queryset = Cliente.objects.all()
    serializer_class = ClienteSerializer
    filter_backends = [DjangoFilterBackend, filters.SearchFilter, filters.OrderingFilter]
    filterset_fields = ['activo', 'ciudad', 'pais']
    search_fields = ['nombre', 'apellido', 'email', 'telefono']
    ordering_fields = ['fecha_registro', 'nombre']
    ordering = ['-fecha_registro']

    @action(detail=False, methods=['get'])
    def activos(self, request):
        """Endpoint personalizado para obtener solo clientes activos"""
        clientes_activos = self.queryset.filter(activo=True)
        serializer = self.get_serializer(clientes_activos, many=True)
        return Response(serializer.data)


class CategoriaViewSet(viewsets.ModelViewSet):
    """
    API endpoint para gestionar categorías.
    
    GET /api/categorias/ - Lista todas las categorías
    POST /api/categorias/ - Crea una nueva categoría
    GET /api/categorias/{id}/ - Detalle de una categoría
    PUT /api/categorias/{id}/ - Actualiza una categoría
    PATCH /api/categorias/{id}/ - Actualiza parcialmente una categoría
    DELETE /api/categorias/{id}/ - Elimina una categoría
    """
    queryset = Categoria.objects.all()
    serializer_class = CategoriaSerializer
    filter_backends = [DjangoFilterBackend, filters.SearchFilter, filters.OrderingFilter]
    filterset_fields = ['activo']
    search_fields = ['nombre', 'descripcion']
    ordering_fields = ['nombre', 'fecha_creacion']
    ordering = ['nombre']


class ProductoViewSet(viewsets.ModelViewSet):
    """
    API endpoint para gestionar productos.
    
    GET /api/productos/ - Lista todos los productos
    POST /api/productos/ - Crea un nuevo producto
    GET /api/productos/{id}/ - Detalle de un producto
    PUT /api/productos/{id}/ - Actualiza un producto
    PATCH /api/productos/{id}/ - Actualiza parcialmente un producto
    DELETE /api/productos/{id}/ - Elimina un producto
    GET /api/productos/disponibles/ - Lista productos disponibles
    GET /api/productos/sin_stock/ - Lista productos sin stock
    """
    queryset = Producto.objects.select_related('categoria').all()
    serializer_class = ProductoSerializer
    filter_backends = [DjangoFilterBackend, filters.SearchFilter, filters.OrderingFilter]
    filterset_fields = ['activo', 'categoria', 'stock']
    search_fields = ['nombre', 'descripcion', 'codigo_sku']
    ordering_fields = ['precio', 'stock', 'fecha_creacion']
    ordering = ['-fecha_creacion']

    @action(detail=False, methods=['get'])
    def disponibles(self, request):
        """Productos con stock y activos"""
        productos = self.queryset.filter(activo=True, stock__gt=0)
        serializer = self.get_serializer(productos, many=True)
        return Response(serializer.data)

    @action(detail=False, methods=['get'])
    def sin_stock(self, request):
        """Productos sin stock"""
        productos = self.queryset.filter(stock=0)
        serializer = self.get_serializer(productos, many=True)
        return Response(serializer.data)


class PedidoViewSet(viewsets.ModelViewSet):
    """
    API endpoint para gestionar pedidos.
    
    GET /api/pedidos/ - Lista todos los pedidos
    POST /api/pedidos/ - Crea un nuevo pedido con items
    GET /api/pedidos/{id}/ - Detalle de un pedido
    PUT /api/pedidos/{id}/ - Actualiza un pedido
    PATCH /api/pedidos/{id}/ - Actualiza parcialmente un pedido
    DELETE /api/pedidos/{id}/ - Elimina un pedido
    GET /api/pedidos/por_estado/?estado=pendiente - Filtra por estado
    POST /api/pedidos/{id}/cambiar_estado/ - Cambia el estado del pedido
    """
    queryset = Pedido.objects.select_related('cliente').prefetch_related('items').all()
    serializer_class = PedidoSerializer
    filter_backends = [DjangoFilterBackend, filters.SearchFilter, filters.OrderingFilter]
    filterset_fields = ['estado', 'cliente']
    search_fields = ['cliente__nombre', 'cliente__apellido']
    ordering_fields = ['fecha_pedido', 'total']
    ordering = ['-fecha_pedido']

    def get_serializer_class(self):
        if self.action == 'create':
            return PedidoCreateSerializer
        return PedidoSerializer

    @action(detail=False, methods=['get'])
    def por_estado(self, request):
        """Filtra pedidos por estado específico"""
        estado = request.query_params.get('estado', 'pendiente')
        pedidos = self.queryset.filter(estado=estado)
        serializer = self.get_serializer(pedidos, many=True)
        return Response(serializer.data)

    @action(detail=True, methods=['post'])
    def cambiar_estado(self, request, pk=None):
        """Cambia el estado de un pedido"""
        pedido = self.get_object()
        nuevo_estado = request.data.get('estado')
        
        if nuevo_estado not in dict(Pedido.ESTADO_CHOICES):
            return Response(
                {'error': 'Estado inválido'},
                status=status.HTTP_400_BAD_REQUEST
            )
        
        pedido.estado = nuevo_estado
        pedido.save()
        serializer = self.get_serializer(pedido)
        return Response(serializer.data)


class DetallePedidoViewSet(viewsets.ModelViewSet):
    """
    API endpoint para gestionar detalles de pedidos.
    
    GET /api/detalles-pedido/ - Lista todos los detalles
    POST /api/detalles-pedido/ - Crea un nuevo detalle
    GET /api/detalles-pedido/{id}/ - Detalle específico
    PUT /api/detalles-pedido/{id}/ - Actualiza un detalle
    PATCH /api/detalles-pedido/{id}/ - Actualiza parcialmente
    DELETE /api/detalles-pedido/{id}/ - Elimina un detalle
    """
    queryset = DetallePedido.objects.select_related('pedido', 'producto').all()
    serializer_class = DetallePedidoSerializer
    filter_backends = [DjangoFilterBackend]
    filterset_fields = ['pedido', 'producto']


class ProveedorViewSet(viewsets.ModelViewSet):
    """
    API endpoint para gestionar proveedores.
    
    GET /api/proveedores/ - Lista todos los proveedores
    POST /api/proveedores/ - Crea un nuevo proveedor
    GET /api/proveedores/{id}/ - Detalle de un proveedor
    PUT /api/proveedores/{id}/ - Actualiza un proveedor
    PATCH /api/proveedores/{id}/ - Actualiza parcialmente
    DELETE /api/proveedores/{id}/ - Elimina un proveedor
    """
    queryset = Proveedor.objects.prefetch_related('productos').all()
    serializer_class = ProveedorSerializer
    filter_backends = [DjangoFilterBackend, filters.SearchFilter, filters.OrderingFilter]
    filterset_fields = ['activo', 'ciudad', 'pais']
    search_fields = ['nombre', 'empresa', 'email']
    ordering_fields = ['empresa', 'fecha_registro']
    ordering = ['empresa']


class EmpleadoViewSet(viewsets.ModelViewSet):
    """
    API endpoint para gestionar empleados.
    
    GET /api/empleados/ - Lista todos los empleados
    POST /api/empleados/ - Crea un nuevo empleado
    GET /api/empleados/{id}/ - Detalle de un empleado
    PUT /api/empleados/{id}/ - Actualiza un empleado
    PATCH /api/empleados/{id}/ - Actualiza parcialmente
    DELETE /api/empleados/{id}/ - Elimina un empleado
    GET /api/empleados/por_cargo/?cargo=vendedor - Filtra por cargo
    """
    queryset = Empleado.objects.select_related('usuario').all()
    serializer_class = EmpleadoSerializer
    filter_backends = [DjangoFilterBackend, filters.SearchFilter, filters.OrderingFilter]
    filterset_fields = ['activo', 'cargo']
    search_fields = ['nombre', 'apellido', 'usuario__username']
    ordering_fields = ['apellido', 'fecha_contratacion', 'salario']
    ordering = ['apellido']

    @action(detail=False, methods=['get'])
    def por_cargo(self, request):
        """Filtra empleados por cargo específico"""
        cargo = request.query_params.get('cargo')
        if cargo:
            empleados = self.queryset.filter(cargo=cargo)
            serializer = self.get_serializer(empleados, many=True)
            return Response(serializer.data)
        return Response({'error': 'Debe especificar un cargo'}, status=400)

