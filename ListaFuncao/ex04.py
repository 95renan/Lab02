#04 - Crie uma função chamada verificarMaioridade que recebe um nome e uma idade como parâmetros. A função deve retornar uma string formatada que diga se a pessoa é maior de idade (18 anos ou mais) ou não.

def maior(nomef, idadef):
    if(idadef>=18):
        print(f"{nomef} você tem {idadef} anos, portanto é maior de idade!")
    else:
        print(f"{nomef} você tem {idadef} anos, portanto é menor de idade!")

for x in range(0,3,1):
    nome=input("Informe seu nome: ")
    idade=int(input("Informe sua idade: "))
    maior(nome, idade)
