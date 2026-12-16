# Desafio 2
# Leia um número e mostre o seu dobro, o seu triplo e a sua raiz quadrada.

numero = int(input('Digite um número: '))
dobro = numero * 2
triplo = numero * 3
raiz = numero ** (1/2)
print('O número que você escolheu é {}, o dobro é {}, o triplo é {} e a raiz quadrada é {:.2f}'.format(numero, dobro, triplo, raiz))
