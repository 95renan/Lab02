#Peça dois numeros inteiros, apresente o resultado da some e depois faça uma funçao para saber a média:

def soma(num1f, num2f):
    resultado = num1f + num2f
    return resultado

num1 = input("Informe um numero inteiro: ")
num2 = input("Informe um numero inteiro: ")
somatotal = soma(num1, num2)
print(f"O resultado da soma é {somatotal}")
media = somatotal/2
print(f"A média das notas é {media:.2f}")