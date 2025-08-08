numeros = [10, 20, 30, 40, 50, 60, 70, 80, 90, 100]

posicao = 0

while posicao < len(numeros):

    posicao += 1

    if posicao == 3:

        break

print(numeros[posicao-1]) 
print("Terminou")