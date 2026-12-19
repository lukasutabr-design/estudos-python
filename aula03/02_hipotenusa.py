# Aula 3 - Atividade 2
# Leia o comprimento dos dois catetos de um triângulo retângulo e mostre o comprimento da hipotenusa.

import math
C1=float(input('Qual e o comprimeito do cateto'))
C2=float(input('Qual e o segundo compriemnto'))
R=(C1*C1)+(C2*C2)
I=math.sqrt(R)
print('A impotenusa e {}'.format(I))
