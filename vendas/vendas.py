

FILAS = 8
COLUNAS = 10

# é o mapa de cadeiras para escolher
def montar_mapa(id_sessao, vendas):
    """Cria o mapa de cadeiras da sessão e marca as já vendidas.

    O mapa é uma lista de listas: mapa[fila][coluna].
    Cada cadeira é "livre" ou "ocupada".
    Como a lista começa no 0, a cadeira da fila 1, coluna 1
    fica em mapa[0][0].
    """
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


if __name__ == "__main__":
    vendas_teste = [
        ["1", "2", "5", "meia"],
        ["1", "2", "6", "inteira"],
        ["1", "8", "10", "inteira"],
        ["2", "1", "1", "meia"],   
    ]
    mapa = montar_mapa(1, vendas_teste)
    mostrar_mapa(mapa)
