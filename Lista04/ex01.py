#01 - Peça ao usuário para digitar uma frase e conte quantas vogais há nela.

frase = input(str("Digite uma frase: "))
cont = 0;
vogais = "aeiou";

for x in frase:
    if x in vogais:
        cont+=1

print(f"Apareceram {cont} vogais.")
        