
from django.urls import path
from .views import (
    RegistroUsuarioView,
    LoginUsuarioView,
    LogoutUsuarioView,
    PerfilDetalleView,
    PerfilUsuarioView,
    ElminarUsuarioView,
)

app_name ='usuario'

urlpatterns = [
    path('registro/', RegistroUsuarioView.as_view(), name='registro'),
    path('login/',LoginUsuarioView.as_view(),name='login'),
    path('logout/',LogoutUsuarioView.as_view(),name='logout'),
    path('perfil/',PerfilDetalleView.as_virw(),name='perfil'),
    path('perfil/editar/',PerfilUsuarioView.as_view(),name='perfil_editar'),
    path('perfil/elininar/',ElminarUsuarioView.as_view(), name='perfil_eliminar'),
    
]