def ler_inteiro():
    while True:
        try:
            valor = int(input("Digite um número inteiro: "))
            return valor
        except ValueError:
            print("Digite apenas números inteiros!")

#print(ler_inteiro())

filmes = filmes = ["O Poderoso Chefão", "Titanic", "Vingadores: Ultimato", "Jurassic Park",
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
salas = ["sala 1", "sala 2", "sala 3", "sala 4", "sala 5"]  
horarios = ["10:00", "11:30", "13:00", "14:30", "16:00","17:30", "19:00", "20:30", "22:00", "23:30",
]




def listar_sessoes():
    for i in range(len(filmes)):
        print(f"Sessão: {i + 1} - Filme: {filmes[i]} - Sala: {salas[i % len(salas)]} - Horário: {horarios[i // len(salas)]}")
#print(listar_sessoes())


def buscar_sessao():
    nome = input("Digite o nome do filme que deseja buscar: ").lower()
    encontrado = False
    for i in range(len(filmes)):
        if filmes[i].lower() == nome:
             print(f"Sessão: {i + 1} - Filme: {filmes[i]} - Sala: {salas[i % len(salas)]} - Horário: {horarios[i // len(salas)]}")
             encontrado = True

print(buscar_sessao())