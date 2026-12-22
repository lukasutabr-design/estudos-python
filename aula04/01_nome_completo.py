# Aula 4 - Atividade 1
# Leia o nome completo de uma pessoa e mostre o nome em maiúsculas, em minúsculas e quantas letras ele tem (sem contar os espaços).

Nome=input('Qual é o seu nome completo? ')
N1=(Nome.upper())
N2=(Nome.lower())
print(N1)
print(N2)
print(len(''.join(Nome.split())))
