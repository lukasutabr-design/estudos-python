# Desafio 4
# Leia um valor em metros e mostre convertido para centímetros e milímetros.

metros = float(input('Quantos metros? '))
centimetros = metros * 100
milimetros = metros * 1000
print('{} metros equivalem a {:.0f} centímetros e {:.0f} milímetros'.format(metros, centimetros, milimetros))
