notas = [10, 9, 7, 6, 8]
total = 0
i = 0
while i < len(notas):
 total += notas[i]
 i += 1
media = total / len(notas)
if media >= 7:
 print('Você foi aprovado')
else:
 print('Você foi reprovado')
