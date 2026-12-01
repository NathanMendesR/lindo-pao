from django.contrib import admin
from .models import Pedido, ItemPedido


class ItemPedidoInline(admin.TabularInline):
    model = ItemPedido
    extra = 0


@admin.register(Pedido)
class PedidoAdmin(admin.ModelAdmin):
    list_display = (
        "id",
        "nome_cliente",
        "telefone",
        "tipo_entrega",
        "valor_total",
        "status",
        "data_pedido",
    )

    list_filter = ("status", "tipo_entrega", "data_pedido")
    list_editable = ("status",)
    search_fields = ("nome_cliente", "telefone")

    inlines = [ItemPedidoInline]
# Register your models here.
