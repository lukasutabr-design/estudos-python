# Aula 2 - Atividade 2
# Peça um número, mostre o resto da divisão por 2 e se ele é par.

numero = int(input('Digite um número: '))
resto = numero % 2
print('O resto da divisão por 2 é {}'.format(resto))
print('É par? {}'.format(resto == 0))
