compras = [('produto1', 6, 10), ('produto2', 3, 10)]
total = 0
i = 0
while i < len(compras):
    produto, quantidade, preco = compras[i]
    total += quantidade * preco
    i += 1
print(f'Total da compra: {total}')