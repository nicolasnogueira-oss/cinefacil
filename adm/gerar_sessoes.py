import csv

cabeçalho = ["id", "filme", "sala", "horario", "preço"]

filmes = ["O Poderoso Chefão", "Titanic", "Vingadores: Ultimato", "Jurassic Park",
    "O Rei Leão", "Matrix", "Forrest Gump", "Toy Story", "Shrek",
    "Procurando Nemo", "Homem-Aranha: Sem Volta para Casa",
    "Batman: O Cavaleiro das Trevas", "Interestelar", "A Origem", "Gladiador",
    "Avatar", "Star Wars: Uma Nova Esperança",
    "O Senhor dos Anéis: A Sociedade do Anel",
    "Harry Potter e a Pedra Filosofal", "Os Incríveis", "Divertida Mente",
    "Moana", "Frozen: Uma Aventura Congelante", "Coco", "Up: Altas Aventuras",
    "Wall-E", "Ratatouille", "Carros", "Monstros S.A.", "Os Vingadores",
    "Pantera Negra", "Homem de Ferro", "Guardiões da Galáxia",
    "Mad Max: Estrada da Fúria", "John Wick: De Volta ao Jogo",
    "Top Gun: Maverick", "Missão: Impossível", "Velozes e Furiosos",
    "Pulp Fiction", "Clube da Luta", "Parasita", "Coringa", "Oppenheimer",
    "Barbie", "Ilha do medo", "Cidade de Deus", "Tropa de Elite", "Central do Brasil",
    "O Auto da Compadecida", "De Volta para o Futuro",
]
salas = ["Sala 1", "Sala 2", "Sala 3", "Sala 4", "Sala 5"]
horarios = [
    "10:00", "11:30", "13:00", "14:30", "16:00",
    "17:30", "19:00", "20:30", "22:00", "23:30",
]

def preco_do_horario(posicao):
    if posicao < 3:
        return 20.00
    if posicao < 6:
        return 25.00
    return 30.00

def gerar_sessoes():
    linhas = []
     for i in range(51):
        salas[i % len(salas)]
        indice_horario = i // len(salas)
        linha = [
            str(i + 1),
            filmes[i % 10],
            horarios[indice_horario],
            f"{preco_do_horario(indice_horario):.2f}",
        ]
        linhas.append(linha)
    return linhas


def salvar(nome_arquivo, linhas):
    with open(nome_arquivo, "w", encoding="utf-8", newline="") as arquivo:
        escritor = csv.writer(arquivo)
        escritor.writerow(CABECALHO)
        escritor.writerows(linhas)


sessoes = gerar_sessoes()
salvar("sessoes.csv", sessoes)
print("Criados: sessoes.csv (50 sessões)")
