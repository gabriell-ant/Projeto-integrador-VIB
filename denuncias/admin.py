
from django.contrib import admin
from .models import Denuncia, IdentificacaoDenunciante


@admin.register(Denuncia)
class DenunciaAdmin(admin.ModelAdmin):
    list_display = ('id', 'empresa', 'categoria', 'status', 'anonima', 'data_criacao')
    list_filter = ('status', 'categoria', 'anonima')
    search_fields = ('empresa', 'descricao')
    ordering = ('-data_criacao',)


@admin.register(IdentificacaoDenunciante)
class IdentificacaoDenuncianteAdmin(admin.ModelAdmin):
    list_display = ('id', 'denuncia', 'nome', 'email')
    search_fields = ('nome', 'email')
