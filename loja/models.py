
from django.db import models
from django.conf import settings
from decimal import Decimal
import uuid


# PRODUTOS

class Produto(models.Model):

    nome = models.CharField(max_length=200)
    descricao = models.TextField(blank=True)
    cor = models.CharField(max_length=100, blank=True)
    marca = models.CharField(max_length=100, blank=True)
    tamanho = models.CharField(max_length=100, blank=True)
    quantidade = models.PositiveIntegerField(default=0)

    preco_venda = models.DecimalField(
        max_digits=10,
        decimal_places=2
    )

    imagem = models.ImageField(
        upload_to="produtos/",
        blank=True,
        null=True
    )

    imagem_opcoes = models.ImageField(
        upload_to="produtos/",
        blank=True,
        null=True
    )

    def __str__(self):
        return self.nome


# PEDIDOS

class Pedido(models.Model):

    FORMAS_PAGAMENTO = [
        ("pix", "Pix"),
        ("credito", "Cartão de crédito"),
        ("debito", "Cartão de débito"),
        ("dinheiro", "Dinheiro"),
    ]

    STATUS_PAGAMENTO = [
        ("pendente", "Aguardando pagamento"),
        ("aprovado", "Pagamento simulado aprovado"),
        ("cancelado", "Cancelado"),
    ]

    cliente = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        on_delete=models.SET_NULL,
        null=True,
        blank=True,
        related_name="pedidos"
    )

    nome = models.CharField(max_length=150)

    whatsapp = models.CharField(max_length=20)

    forma_pagamento = models.CharField(
        max_length=20,
        choices=FORMAS_PAGAMENTO
    )

    status_pagamento = models.CharField(
        max_length=20,
        choices=STATUS_PAGAMENTO,
        default="pendente"
    )

    total = models.DecimalField(
        max_digits=10,
        decimal_places=2
    )

    parcelas = models.PositiveSmallIntegerField(
        default=1,
        choices=[
            (1, "1x à vista"),
            (2, "2x sem juros"),
            (3, "3x sem juros"),
        ]
    )

    valor_recebido = models.DecimalField(
        max_digits=10,
        decimal_places=2,
        null=True,
        blank=True
    )

    troco = models.DecimalField(
        max_digits=10,
        decimal_places=2,
        default=Decimal("0.00")
    )

    codigo_pix = models.CharField(
        max_length=200,
        blank=True,
        default=""
    )

    referencia = models.UUIDField(
        default=uuid.uuid4,
        editable=False
    )

    pagamento_simulado = models.BooleanField(
        default=True
    )

    data_pedido = models.DateTimeField(
        auto_now_add=True
    )

    class Meta:
        ordering = ["-data_pedido"]
        verbose_name = "Pedido"
        verbose_name_plural = "Pedidos"

    @property
    def valor_parcela(self):
        if self.parcelas > 0:
            return (
                self.total / self.parcelas
            ).quantize(Decimal("0.01"))

        return self.total

    def gerar_codigo_pix(self):
        return (
            f"MANAS-MAKER-DEMO-"
            f"{self.referencia.hex.upper()}-"
            f"{self.total:.2f}-SEM-VALOR"
        )

    def __str__(self):
        return f"Pedido #{self.pk} - {self.nome}"


# ITENS DO PEDIDO

class ItemPedido(models.Model):

    pedido = models.ForeignKey(
        Pedido,
        on_delete=models.CASCADE,
        related_name="itens"
    )

    produto = models.ForeignKey(
        Produto,
        on_delete=models.SET_NULL,
        null=True,
        blank=True
    )

    nome_produto = models.CharField(
        max_length=200
    )

    quantidade = models.PositiveIntegerField()

    preco_unitario = models.DecimalField(
        max_digits=10,
        decimal_places=2
    )

    @property
    def subtotal(self):
        return self.preco_unitario * self.quantidade

    class Meta:
        verbose_name = "Item do pedido"
        verbose_name_plural = "Itens do pedido"

    def __str__(self):
        return (
            f"{self.quantidade}x "
            f"{self.nome_produto}"
        )
