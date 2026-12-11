import csv
from admin import carregar_sessoes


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

def mostrar_sessao(s):
    print(f"Sessão: {s[0]} - Filme: {s[1]} - Sala: {s[2]} - Horário: {s[3]} - Preço: R$ {s[4]}")

def listar_sessoes():
    sessoes = carregar_sessoes()
    if len(sessoes) == 0:
        print("Nenhuma sessão cadastrada.")
        return
    for s in sessoes:
        mostrar_sessao(s)

def buscar_sessao():
    nome = input("Digite o nome do filme que deseja buscar: ").strip().lower()
    encontrado = False
    sessoes = carregar_sessoes()
    for s in sessoes:
        if s[1].lower() == nome:
            mostrar_sessao(s)
            encontrado = True

    if not encontrado:
        print("Filme não encontrado.")