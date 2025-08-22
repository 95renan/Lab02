#04 - Some todos os números de uma lista.

numeros = []
soma=0

for x in range(5):
    x = input("Digite um número: ")
    numeros.append(x)
    soma=soma+int(x)

for x in numeros:
    print(x)

print(f"A soma é {soma}")