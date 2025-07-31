#02 - Crie um programa que solicite dois números ao usuário. Calcule e exiba: a soma, a subtração, a multiplicação e a divisão.

n1 = int(input("Digite um número: "))
n2 = int(input("Digite um número: "))

soma = n1+n2
sub = n1-n2
mult = n1*n2
div = n1/n2

print("\nResultados: ")
print(f"Soma: {soma}")
print(f"Subtração: {sub}")
print(f"Multiplicação: {mult}")
print(f"Divisão: {div}")
