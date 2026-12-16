# Aula 1 - Atividade 3
# Leia algo pelo teclado e mostre na tela o seu tipo primitivo
# e todas as informações possíveis sobre ele.

algo = input('Digite algo: ')
print('O tipo primitivo é', type(algo))
print('Só tem números?', algo.isnumeric())
print('Só tem letras?', algo.isalpha())
print('Tem letras ou números?', algo.isalnum())
print('Está em maiúsculas?', algo.isupper())
print('Está em minúsculas?', algo.islower())
print('Só tem espaços?', algo.isspace())
