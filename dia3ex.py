lista_produtos=[]
produto=""
sair=0

def printLista(lista):
    for item in lista:
        print(item)

while True:
    if sair==1:
        break
    produto=str(input("Nome do produto: "))
    lista_produtos.append(produto)
    sair=int(input("Para sair escreva 1, para continuar escreva 0: "))

printLista(lista_produtos)
print("O número total de itens é "+str(len(lista_produtos)))

converttuple=tuple(lista_produtos)
print("Lista convertida para tuplo com sucesso",converttuple)