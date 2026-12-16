# Desafio 8
# Leia o preço de um produto e mostre o novo preço com 5% de desconto.

preco = float(input('Qual o valor do produto? R$'))
desconto = preco * 5 / 100
novo_preco = preco - desconto
print('O produto custava R${:.2f} e com 5% de desconto fica R${:.2f}'.format(preco, novo_preco))
