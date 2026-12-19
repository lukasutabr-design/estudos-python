# Aula 3 - Atividade 2
# Leia o comprimento dos dois catetos de um triângulo retângulo e mostre o comprimento da hipotenusa.

import math
C1=float(input('Qual é o comprimento do primeiro cateto? '))
C2=float(input('Qual é o comprimento do segundo cateto? '))
R=(C1*C1)+(C2*C2)
I=math.sqrt(R)
print('A hipotenusa é {}'.format(I))
