# Aula 1 - Atividade 6
# Pergunte duas notas, mostre a média e o tipo da média.

n1 = float(input('Primeira nota: '))
n2 = float(input('Segunda nota: '))
media = (n1 + n2) / 2
print('A média entre {} e {} é {}'.format(n1, n2, media))
print('O tipo da média é', type(media))
