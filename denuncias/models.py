
from django.db import models


class Denuncia(models.Model):
    CATEGORIAS = [
        ('vazamento', 'Vazamento de dados'),
        ('armazenamento', 'Armazenamento inadequado'),
        ('compartilhamento', 'Compartilhamento não autorizado'),
        ('falha', 'Falhas de segurança'),
        ('suspeita', 'Atividade suspeita'),
        ('outro', 'Outro'),
    ]

    STATUS = [
        ('pendente', 'Pendente'),
        ('analise', 'Em análise'),
        ('procedente', 'Procedente'),
        ('improcedente', 'Improcedente'),
    ]

    empresa = models.CharField(max_length=150)
    categoria = models.CharField(max_length=30, choices=CATEGORIAS)
    descricao = models.TextField()
    anonima = models.BooleanField(default=True)
    status = models.CharField(max_length=20, choices=STATUS, default='pendente')
    data_criacao = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f'Denúncia {self.id} - {self.empresa}'


class IdentificacaoDenunciante(models.Model):
    denuncia = models.OneToOneField(
        Denuncia,
        on_delete=models.CASCADE,
        related_name='identificacao'
    )
    nome = models.CharField(max_length=150)
    email = models.EmailField()

    def __str__(self):
        return self.nome
