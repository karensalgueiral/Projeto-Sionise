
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

    def __str__(self):
        return self.nome


class Pedido(models.Model):

    FORMAS_PAGAMENTO = [
        ("pix", "Pix"),
        ("credito", "Cartão de crédito"),
        ("debito", "Cartão de débito"),
        ("dinheiro", "Dinheiro"),
    ]

    nome = models.CharField(max_length=150)
    whatsapp = models.CharField(max_length=20)

    forma_pagamento = models.CharField(
        max_length=20,
        choices=FORMAS_PAGAMENTO
    )

    total = models.DecimalField(
        max_digits=10,
        decimal_places=2
    )

    data_pedido = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"Pedido #{self.id} - {self.nome}"
