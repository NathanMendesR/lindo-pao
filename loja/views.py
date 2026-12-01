
from django.shortcuts import render
from django.http import JsonResponse
from django.views.decorators.http import require_POST
from django.views.decorators.csrf import csrf_protect
from django.db import transaction
from decimal import Decimal, InvalidOperation
import json

from .models import Pedido, ItemPedido


def inicio(request):
    return render(request, "loja/inicio.html")

@require_POST
@csrf_protect
def salvar_pedido(request):
    try:
        dados = json.loads(request.body)

        nome = dados.get("nome", "").strip()
        telefone = dados.get("telefone", "").strip()
        tipo_entrega = dados.get("tipoEntrega", "")
        forma_pagamento = dados.get("formaPagamento", "")
        itens = dados.get("itens", [])

        if not nome or not telefone or not itens:
            return JsonResponse(
                {"erro": "Preencha os dados obrigatórios."},
                status=400
            )

        if tipo_entrega not in ["retirada", "entrega"]:
            return JsonResponse(
                {"erro": "Tipo de recebimento inválido."},
                status=400
            )

        if tipo_entrega == "entrega":
            if not dados.get("endereco") or not dados.get("bairro"):
                return JsonResponse(
                    {"erro": "Endereço e bairro são obrigatórios."},
                    status=400
                )

        total = Decimal("0.00")
        produtos_validados = []

        for item in itens:
            produto = str(item.get("nome", "")).strip()
            quantidade = int(item.get("quantidade", 0))
            preco = Decimal(str(item.get("preco", "0")))

            if not produto or quantidade <= 0 or preco < 0:
                return JsonResponse(
                    {"erro": "Produto ou quantidade inválida."},
                    status=400
                )

            total += preco * quantidade
            produtos_validados.append((produto, quantidade, preco))

        with transaction.atomic():
            pedido = Pedido.objects.create(
                nome_cliente=nome,
                telefone=telefone,
                tipo_entrega=tipo_entrega,
                endereco=dados.get("endereco", ""),
                bairro=dados.get("bairro", ""),
                complemento=dados.get("complemento", ""),
                forma_pagamento=(
                    "Antecipado pelo site"
                    if tipo_entrega == "retirada"
                    else forma_pagamento
                ),
                precisa_troco=dados.get("precisaTroco", ""),
                troco_para=dados.get("trocoPara") or None,
                valor_total=total
            )

            for produto, quantidade, preco in produtos_validados:
                ItemPedido.objects.create(
                    pedido=pedido,
                    produto=produto,
                    quantidade=quantidade,
                    preco_unitario=preco
                )

        return JsonResponse({
            "mensagem": "Pedido salvo com sucesso!",
            "pedido_id": pedido.id
        })

    except (ValueError, InvalidOperation, TypeError):
        return JsonResponse(
            {"erro": "Os dados enviados são inválidos."},
            status=400
        )
    except Exception:
        return JsonResponse(
            {"erro": "Não foi possível salvar o pedido."},
            status=500
        )
def csrf_failure(request, reason=""):
    return JsonResponse({
        "erro": "Falha na validação CSRF",
        "motivo": reason
    }, status=403)
