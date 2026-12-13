from datetime import date


def processar_pedidos(lotes, pedidos, referencia):
    data_ref = date.fromisoformat(referencia)
    retiradas = []
    recusados = []

    for pedido in pedidos:
        produto = pedido["produto"]
        quantidade = pedido["quantidade"]

        if not isinstance(quantidade, int) or isinstance(quantidade, bool) or quantidade <= 0:
            recusados.append((pedido, "Quantidade inválida"))
            continue

        candidatos = [
            lote for lote in lotes
            if lote["produto"] == produto
            and date.fromisoformat(lote["validade"]) >= data_ref
        ]

        candidatos.sort(key=lambda lote: (lote["validade"], lote["codigo"]))

        disponivel = sum(lote["saldo"] for lote in candidatos)

        if not candidatos:
            recusados.append((pedido, "Produto inexistente ou sem lotes válidos"))
            continue

        if disponivel < quantidade:
            recusados.append((pedido, "Saldo insuficiente"))
            continue

    
        plano = []
        restante = quantidade

        for lote in candidatos:
            retirar = min(restante, lote["saldo"])
            if retirar > 0:
                plano.append((lote, retirar))
                restante -= retirar
            if restante == 0:
                break

        for lote, retirar in plano:
            lote["saldo"] -= retirar
            retiradas.append({
                "pedido": pedido,
                "lote": lote["codigo"],
                "quantidade": retirar
            })

    vencidos = [
        lote for lote in lotes
        if date.fromisoformat(lote["validade"]) < data_ref
    ]

    return retiradas, recusados, vencidos


lotes = [
    {"codigo": "L02", "produto": "P1", "validade": "2026-11-10", "saldo": 4},
    {"codigo": "L01", "produto": "P1", "validade": "2026-10-25", "saldo": 3},
    {"codigo": "L03", "produto": "P2", "validade": "2026-10-01", "saldo": 5}
]

pedidos = [
    {"produto": "P1", "quantidade": 5},
    {"produto": "P1", "quantidade": 10},
    {"produto": "P9", "quantidade": 1}
]

retiradas, recusados, vencidos = processar_pedidos(
    lotes, pedidos, "2026-10-19"
)

print("Retiradas:")
for item in retiradas:
    print(item)

print("\nRecusados:")
for item in recusados:
    print(item)

print("\nSaldos finais:")
for lote in lotes:
    print(lote)

print("\nLotes vencidos:")
for lote in vencidos:
    print(lote)