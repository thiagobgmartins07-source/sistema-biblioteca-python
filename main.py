

from database import Database

db = None


def menu():
    print("\n===== SISTEMA DE BIBLIOTECA =====")
    print("1 - Cadastrar livro")
    print("2 - Listar livros")
    print("3 - Buscar livro")
    print("4 - Atualizar livro")
    print("5 - Excluir livro")
    print("6 - Emprestar livro")
    print("7 - Devolver livro")
    print("0 - Sair")


def cadastrar():
    titulo = input("Título: ")
    autor = input("Autor: ")
    ano = input("Ano: ")

    db.adicionar(titulo, autor, ano)
    print("Livro cadastrado!")


def listar():
    livros = db.listar()

    if not livros:
        print("Nenhum livro cadastrado.")
        return

    for livro in livros:
        status = "Disponível" if livro[4] else "Emprestado"
        print(f"ID: {livro[0]} | {livro[1]} | {livro[2]} | {livro[3]} | {status}")


def buscar():
    termo = input("Digite o título ou autor: ")
    resultados = db.buscar(termo)

    if not resultados:
        print("Nenhum livro encontrado.")
        return

    for livro in resultados:
        print(f"ID: {livro[0]} | {livro[1]} | {livro[2]}")


def atualizar():
    livro_id = input("ID do livro: ")
    titulo = input("Novo título: ")
    autor = input("Novo autor: ")
    ano = input("Novo ano: ")

    if db.atualizar(livro_id, titulo, autor, ano):
        print("Livro atualizado!")
    else:
        print("Livro não encontrado.")


def excluir():
    livro_id = input("ID do livro: ")

    if db.excluir(livro_id):
        print("Livro excluído!")
    else:
        print("Não foi possível excluir.")


def emprestar():
    livro_id = input("ID do livro: ")

    if db.emprestar(livro_id):
        print("Empréstimo registrado!")
    else:
        print("Livro indisponível ou não encontrado.")


def devolver():
    livro_id = input("ID do livro: ")

    if db.devolver(livro_id):
        print("Devolução registrada!")
    else:
        print("Livro não encontrado ou já disponível.")


def main():
    global db
    db = Database()

    try:
        while True:
            menu()
            opcao = input("Escolha: ")

            if opcao == "1":
                cadastrar()
            elif opcao == "2":
                listar()
            elif opcao == "3":
                buscar()
            elif opcao == "4":
                atualizar()
            elif opcao == "5":
                excluir()
            elif opcao == "6":
                emprestar()
            elif opcao == "7":
                devolver()
            elif opcao == "0":
                print("Sistema encerrado.")
                break
            else:
                print("Opção inválida.")

    finally:
        db.fechar()


if __name__ == "__main__":
    main()
