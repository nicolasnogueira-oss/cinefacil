from admin import carregar_sessoes, cadastrar_sessao, alterar_sessao, excluir_sessao
from vendas import registrar_venda, carregar_vendas
from lib import ler_inteiro, listar_sessoes, buscar_sessao


def menu_principal():
    while True:
        print("\n===== MENU PRINCIPAL =====")
        print("1 - Área do atendente")
        print("2 - Área do administrador")
        print("3 - Sair")

        opcao = ler_inteiro("Escolha uma opção: ")

        if opcao == 1:
            menu_atendente()
        elif opcao == 2:
            menu_admin()
        elif opcao == 3:
            print("Programa encerrado!")
            break
        else:
            print("Opção inválida!")


def menu_atendente():
    while True:
        print("\n===== ÁREA DO ATENDENTE =====")
        print("1 - Consultar filmes")
        print("2 - Realizar venda")
        print("3 - Relatório de vendas")
        print("4 - Voltar")

        opcao = ler_inteiro("Escolha uma opção: ")

        if opcao == 1:
            print("Em construção")
        elif opcao == 2:
            print("Em construção")
        elif opcao == 3:
            print("Em construção")
        elif opcao == 4:
            break
        else:
            print("Opção inválida!")


def menu_admin():
    while True:
        print("\n===== ÁREA DO ADMINISTRADOR =====")
        print("1 - Cadastrar filmes")
        print("2 - Alterar filmes")
        print("3 - Excluir filmes")
        print("4 - Cadastrar seções")
        print("5 - Cadastrar produtos")
        print("6 - Voltar")

        opcao = ler_inteiro("Escolha uma opção: ")

        if opcao == 1:
            print("Em construção")
        elif opcao == 2:
            print("Em construção")
        elif opcao == 3:
            print("Em construção")
        elif opcao == 4:
            print("Em construção")
        elif opcao == 5:
            print("Em construção")
        elif opcao == 6:
            break
        else:
            print("Opção inválida!")


def main():
    menu_principal()


if __name__ == "__main__":
    main()
