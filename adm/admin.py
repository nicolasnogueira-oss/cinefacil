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

def horario_valido(texto):
    if len(texto) != 5 or texto[2] != ":":
        return False
    hora, minuto = texto[:2], texto[3:]
    if not (hora.isdigit() and minuto.isdigit()):
        return False
    return int(hora) <= 23 and int(minuto) <= 59


def preco_valido(texto):
    if "," in texto:
        return False
    try:
        return float(texto) > 0
    except ValueError:
        return False


def ler_horario(mensagem):
    while True:
        texto = input(mensagem).strip()
        if horario_valido(texto):
            return texto
        print("Horário inválido. Use o formato 18:00.")

def ler_preco(mensagem):
    while True:
        texto = input(mensagem).strip()
        if preco_valido(texto):
            return f"{float(texto):.2f}"  
        print("Preço inválido. Use número maior que zero com ponto (25.00).")


def ler_texto(mensagem):
    while True:
        texto = input(mensagem).strip()
        if texto != "" and "," not in texto:
            return texto
        print("Não pode ficar vazio nem ter vírgula.")
