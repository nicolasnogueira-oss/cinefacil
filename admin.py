import csv
from lib import listar_sessoes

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

def proximo_id(sessoes):
    maior = 0
    for sessao in sessoes:
        if int(sessao[0]) > maior:
            maior = int(sessao[0])
    return str(maior + 1)


def achar_posicao(sessoes, id_digitado):
    for posicao in range(len(sessoes)):
        if sessoes[posicao][0] == id_digitado:
            return posicao
    return -1


def perguntar_sim_nao(mensagem):
    while True:
        resposta = input(mensagem).strip().lower()
        if resposta in ("sim", "não"):
            return resposta == "sim"
        print("Responda sim ou não.")

def cadastrar_sessao():
    continuar = True
    while continuar:
        sessoes = carregar_sessoes()
        filme = ler_texto("Filme: ")
        sala = ler_texto("Sala: ")
        horario = ler_horario("Horário (18:00): ")
        preco = ler_preco("Preço (25.00): ")
        novo_id = proximo_id(sessoes)
        sessoes.append([novo_id, filme, sala, horario, preco])
        salvar_sessoes(sessoes)
        print(f"Sessão {novo_id} cadastrada.")
        continuar = perguntar_sim_nao("Cadastrar outra? (s/n): ")


def alterar_sessao():
    sessoes = carregar_sessoes()
    id_digitado = input("Id da sessão a alterar: ").strip()
    posicao = achar_posicao(sessoes, id_digitado)
    if posicao == -1:
        print("Id não encontrado.")
        return
    atual = sessoes[posicao]
    print("Enter mantém o valor atual.")

    novo = input(f"Filme [{atual[1]}]: ").strip()
    if novo != "":
        if "," in novo:
            print("Vírgula não é permitida. Filme mantido.")
        else:
            atual[1] = novo

    novo = input(f"Sala [{atual[2]}]: ").strip()
    if novo != "":
        if "," in novo:
            print("Vírgula não é permitida. Sala mantida.")
        else:
            atual[2] = novo

    novo = input(f"Horário [{atual[3]}]: ").strip()
    if novo != "":
        if horario_valido(novo):
            atual[3] = novo
        else:
            print("Horário inválido. Valor mantido.")

    novo = input(f"Preço [{atual[4]}]: ").strip()
    if novo != "":
        if preco_valido(novo):
            atual[4] = f"{float(novo):.2f}"
        else:
            print("Preço inválido. Valor mantido.")

    salvar_sessoes(sessoes)
    print("Sessão alterada.")

def excluir_sessao():
    sessoes = carregar_sessoes()
    id_digitado = input("Id da sessão a excluir: ").strip()
    posicao = achar_posicao(sessoes, id_digitado)
    if posicao == -1:
        print("Id não encontrado.")
        return
    s = sessoes[posicao]
    print(f"{s[0]} | {s[1]} | {s[2]} | {s[3]} | R$ {s[4]}")
    if perguntar_sim_nao("Excluir? (s/n): "):
        sessoes.pop(posicao)
        salvar_sessoes(sessoes)
        print("Sessão excluída.")
    else:
        print("Nada foi excluído.")