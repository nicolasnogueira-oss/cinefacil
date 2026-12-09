import csv

arquivo = "sessoes.csv"
cabecalho = ["id", "filme", "sala", "horario", "preco"]

def carregar_sessoes():
    sessoes = []
    try:
        with open(arquivo, "r", encoding="utf-8", newline="") as arquivo:
            leitor = csv.reader(arquivo)
            next(leitor, None)  
            for linha in leitor:
                if len(linha) == 5:  
                    sessoes.append(linha)
    except FileNotFoundError:
        pass 
    return sessoes

def salvar_sessoes(sessoes):
    with open(arquivo, "w", encoding="utf-8", newline="") as arquivo:
        escritor = csv.writer(arquivo)
        escritor.writerow(cabecalho)
        escritor.writerows(sessoes)
