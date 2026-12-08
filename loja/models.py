from django.db import models

# Create your models here.
from django.db import models


class Produto(models.Model):
    nome = models.CharField(max_length=100)
    descricao = models.TextField()
    cor = models.CharField(max_length=50)
    marca = models.CharField(max_length=50)
    tamanho = models.CharField(max_length=30)
    quantidade = models.PositiveIntegerField()
    preco_venda = models.DecimalField(max_digits=8, decimal_places=2)
    imagem = models.CharField(max_length=200, blank=True, default="")
    imagem_opcoes = models.CharField(max_length=200, blank=True, default="")