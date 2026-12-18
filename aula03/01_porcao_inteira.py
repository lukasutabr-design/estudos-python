# Aula 3 - Atividade 1
# Leia um número real qualquer e mostre a sua porção inteira.

import math

n = float(input('Digite um número: '))
inteiro = math.trunc(n)
print('A porção inteira de {} é {}'.format(n, inteiro))
