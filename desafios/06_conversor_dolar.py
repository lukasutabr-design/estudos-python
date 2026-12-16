# Desafio 6
# Leia quanto dinheiro a pessoa tem e mostre quantos dólares ela pode comprar.

reais = float(input('Quanto dinheiro você tem? R$'))
cotacao = 5.50
dolares = reais / cotacao
print('Com R${:.2f} você pode comprar US${:.2f}'.format(reais, dolares))
