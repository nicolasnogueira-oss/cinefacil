def ler_inteiro():
    while True:
        try:
            valor = int(input("Digite um número inteiro: "))
            return valor
        except ValueError:
            print("Digite apenas números inteiros!")

print(ler_inteiro())