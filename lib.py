import csv
from admin import carregar_sessoes


def ler_inteiro(mensagem):
    while True:
        try:
            return int(input(mensagem))
        except ValueError:
            print("Digite apenas números inteiros!")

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