from django.urls import path, include
from rest_framework.routers import DefaultRouter
from rest_framework_simplejwt.views import TokenRefreshView
from . import views
from . import auth_views

# Router para las API REST
router = DefaultRouter()
router.register(r'clientes', views.ClienteViewSet, basename='cliente')
router.register(r'categorias', views.CategoriaViewSet, basename='categoria')
router.register(r'productos', views.ProductoViewSet, basename='producto')
router.register(r'pedidos', views.PedidoViewSet, basename='pedido')
router.register(r'detalles-pedido', views.DetallePedidoViewSet, basename='detallepedido')
router.register(r'proveedores', views.ProveedorViewSet, basename='proveedor')
router.register(r'empleados', views.EmpleadoViewSet, basename='empleado')

urlpatterns = [
    # Autenticación JWT
    path('api/auth/register/', auth_views.RegisterView.as_view(), name='auth_register'),
    path('api/auth/login/', auth_views.login_view, name='auth_login'),
    path('api/auth/logout/', auth_views.logout_view, name='auth_logout'),
    path('api/auth/token/refresh/', TokenRefreshView.as_view(), name='token_refresh'),
    path('api/auth/profile/', auth_views.user_profile_view, name='auth_profile'),
    path('api/auth/change-password/', auth_views.change_password_view, name='auth_change_password'),
    
    # API REST
    path('api/', include(router.urls)),
]

