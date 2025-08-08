#02 - Crie uma lista com 5 nomes e use um for para imprimir cada nome.

nomes = []

for x in range (5):
    pessoa = input (str("Informe um nome: \n"))
    nomes.append(pessoa)

print ("\nExibição de nomes: \n")
for x in nomes:
    print(x)