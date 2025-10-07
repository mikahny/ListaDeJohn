estoque = [('macarrão', 10), ('farofa', 5)]
estoque.append(('oléo', 7))
estoque.append(('café', 15))
i = 0
while i < len(estoque):
 produto, quantidade = estoque[i]
 print(f'{produto}: {quantidade}')
 i += 1