# Desafio 3
# Leia duas notas de um aluno, calcule e mostre a sua média.

nota1 = float(input('Qual foi sua primeira nota? '))
nota2 = float(input('Qual foi sua segunda nota? '))
media = (nota1 + nota2) / 2
print('Suas notas foram {} e {} e a média é {:.1f}'.format(nota1, nota2, media))
