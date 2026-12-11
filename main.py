from admin import cadastrar_sessao, alterar_sessao, excluir_sessao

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
        print("1 - Listar sessões")
        print("2 - Buscar filme")
        print("3 - Realizar venda")
        print("4 - Relatório de vendas")
        print("5 - Voltar")

        opcao = ler_inteiro("Escolha uma opção: ")

        if opcao == 1:
            listar_sessoes()
        elif opcao == 2:
            buscar_sessao()
        elif opcao == 3:
            print("Em construção")  
        elif opcao == 4:
            print("Em construção")  
        elif opcao == 5:
            break
        else:
            print("Opção inválida!")


def menu_admin():
    while True:
        print("\n===== ÁREA DO ADMINISTRADOR =====")
        print("1 - Cadastrar sessão")
        print("2 - Alterar sessão")
        print("3 - Excluir sessão")
        print("4 - Listar sessões")
        print("5 - Cadastrar produtos")
        print("6 - Voltar")

        opcao = ler_inteiro("Escolha uma opção: ")

    
        if opcao == 1:
            cadastrar_sessao()
        elif opcao == 2:
            alterar_sessao()
        elif opcao == 3:
            excluir_sessao()
        elif opcao == 4:
            listar_sessoes()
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