from django.urls import path
from . import views

urlpatterns = [
    path('', views.clientes_list, name='clientes_list'),
    path('clientes/new/', views.clientes_create, name='clientes_create'),
    path('clientes/<int:pk>/edit/', views.clientes_update, name='clientes_update'),
    path('clientes/<int:pk>/delete/', views.clientes_delete, name='clientes_delete'),
    path('login/', views.login_view, name='login'),
    path('logout/', views.logout_view, name='logout'),
    path('registro/', views.registro_usuario, name='registro'),
]
