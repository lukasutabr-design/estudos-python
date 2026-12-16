# Aula 1 - Atividade 5
# Pergunte o ano em que a pessoa nasceu e mostre quantos anos ela faz em 2026.

ano_nascimento = int(input('Qual ano você nasceu? '))
ano_atual = 2026
idade = ano_atual - ano_nascimento
print('Em 2026 você faz {} anos'.format(idade))
