
from django.urls import path
from . import views

urlpatterns = [
    path('', views.inicio, name='inicio'),
    path('registrar/', views.registrar_denuncia, name='registrar_denuncia'),
    path('confirmacao/', views.confirmacao_denuncia, name='confirmacao_denuncia'),
]
