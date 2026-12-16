# Desafio 7
# Leia a largura e a altura de uma parede em metros, calcule a sua área
# e a quantidade de tinta necessária, sabendo que cada litro pinta 2 m².

largura = float(input('Qual a largura da parede? '))
altura = float(input('Qual a altura da parede? '))
area = largura * altura
tinta = area / 2
print('Sua parede tem {:.2f} m² e você vai precisar de {:.2f} litros de tinta'.format(area, tinta))
