#03 - Peça ao usuário uma frase e uma letra. Conte quantas vezes a letra
#aparece.

frase = input(str("Digite uma frase: ")) 
letra = input(str("Digite uma letra: "))
quant = frase.count(letra);

print(f"A letra {letra} aoarece {quant} vez(es) na frase.") 
