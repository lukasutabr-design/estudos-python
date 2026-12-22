# Aula 4 - Atividade 3
# Leia um número de 0 a 9999 e mostre cada um dos seus dígitos separados (unidade, dezena, centena e milhar).

N=int(input('Digite um número: '))
U=N%10
D=N//10%10
C=N//100%10
M=N//1000%10
print('A unidade desse número é {}, a dezena é {}, a centena é {} e o milhar é {}'.format(U,D,C,M))
