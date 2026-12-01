from django.db import models


class Pedido(models.Model):
    nome_cliente = models.CharField(max_length=150)
    telefone = models.CharField(max_length=20)

    tipo_entrega = models.CharField(max_length=20)

    endereco = models.CharField(max_length=200, blank=True)
    bairro = models.CharField(max_length=100, blank=True)
    complemento = models.CharField(max_length=200, blank=True)

    forma_pagamento = models.CharField(max_length=30)

    precisa_troco = models.CharField(max_length=5, blank=True)
    troco_para = models.DecimalField(
        max_digits=10,
        decimal_places=2,
        null=True,
        blank=True
    )

    valor_total = models.DecimalField(
        max_digits=10,
        decimal_places=2
    )

    STATUS_PEDIDO = [
        ("Recebido", "Recebido"),
        ("Em preparo", "Em preparo"),
        ("Pronto", "Pronto"),
        ("Saiu para entrega", "Saiu para entrega"),
        ("Entregue", "Entregue"),
        ("Cancelado", "Cancelado"),
    ]

    status = models.CharField(
        max_length=30,
        choices=STATUS_PEDIDO,
        default="Recebido"
    )

    data_pedido = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"Pedido #{self.id} - {self.nome_cliente}"


class ItemPedido(models.Model):
    pedido = models.ForeignKey(
        Pedido,
        on_delete=models.CASCADE,
        related_name="itens"
    )

    produto = models.CharField(max_length=150)
    quantidade = models.PositiveIntegerField()
    preco_unitario = models.DecimalField(
        max_digits=10,
        decimal_places=2
    )

    def __str__(self):
        return self.produto