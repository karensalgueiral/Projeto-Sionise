
from django.contrib import admin
from .models import Produto, Pedido


admin.site.register(Produto)


@admin.register(Pedido)
class PedidoAdmin(admin.ModelAdmin):
    list_display = (
        "id",
        "nome",
        "whatsapp",
        "forma_pagamento",
        "total",
        "data_pedido",
    )

    list_filter = (
        "forma_pagamento",
        "data_pedido",
    )

    search_fields = (
        "nome",
        "whatsapp",
    )

    ordering = ("-data_pedido",)

    readonly_fields = ("data_pedido",)
