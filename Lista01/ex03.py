#03 - Crie um programa que receba um valor em metros e exiba o valor convertido em: centímetros e milímetros.

metro = float(input("Digite um valor em Metros: "))

cent = metro *100
mili = metro *1000

print(f"O valor foi convertido para centimetros: {cent:.0f} cm")
print(f"O valor foi convertido para milimetros: {mili:.0f} mm")