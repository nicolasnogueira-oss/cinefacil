def ler_inteiro(mensagem="Digite um número: ", minimo=None, maximo=None):
    while True:
        texto = input(mensagem).strip()

        if not texto.isdecimal():
            print("Digite apenas números inteiros.")
            continue

        numero = int(texto)

        if minimo is not None and numero < minimo:
            print(f"O número deve ser no mínimo {minimo}.")
        elif maximo is not None and numero > maximo:
            print(f"O número deve ser no máximo {maximo}.")
        else:
            return numero




FILAS = 8
COLUNAS = 10

# é o mapa de cadeiras para escolher
def montar_mapa(id_sessao, vendas):
    
    mapa = []
    for i in range(FILAS):
        fila = ["livre"] * COLUNAS
        mapa.append(fila)

    for venda in vendas:
        if len(venda) < 4:
            continue  
        if venda[0] == str(id_sessao):
            fila = int(venda[1]) - 1    
            coluna = int(venda[2]) - 1
            mapa[fila][coluna] = "ocupada"

    return mapa


def mostrar_mapa(mapa):
    print()
    print("               TELA")

    print("    ", end="")
    for coluna in range(1, COLUNAS + 1):
        print(str(coluna).rjust(3), end="")
    print()

    for i in range(len(mapa)):
        print(str(i + 1).rjust(3), end=" ")
        for cadeira in mapa[i]:
            if cadeira == "livre":
                print("  L", end="")
            else:
                print("  X", end="")
        print()  

    print()
    print("L = livre   X = ocupada")


def escolher_cadeira(mapa):
    lugar_vazio = False
    while not lugar_vazio:
        fila_escolhida = ler_inteiro("Fila (1 a 8): ", 1, 8)
        coluna_escolhida = ler_inteiro("Coluna( 1 a 10) : ", 1, 10)
        if mapa [fila_escolhida-1] [coluna_escolhida-1] == "livre":
            lugar_vazio = True
            print(f"Você escolheu a cadeira {fila_escolhida},{coluna_escolhida}")
        else:
                print(" Essa cadeira está ocupada, escolha outra")
        return fila_escolhida, coluna_escolhida


def calcular_preco(preco, tipo):
    preco = float(preco)

    if tipo == "meia":
        return round(preco / 2, 2)

    return round(preco, 2)




if __name__ == "__main__":
    vendas_teste = [
        ["1", "2", "5", "meia"],
        ["1", "2", "6", "inteira"],
        ["1", "8", "10", "inteira"],
        ["2", "1", "1", "meia"],   
    ]
    mapa = montar_mapa(1, vendas_teste)
    mostrar_mapa(mapa)
    print(escolher_cadeira(mapa))





