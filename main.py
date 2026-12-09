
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
    titulo = input("Título: ").strip()
    autor = input("Autor: ").strip()
    ano = input("Ano: ").strip()

    if not titulo or not autor or not ano:
        print("Erro: todos os campos são obrigatórios.")
        return

    if not ano.isdigit():
        print("Erro: informe um ano válido.")
        return

    if db.adicionar(titulo, autor, ano):
        print("Livro cadastrado com sucesso!")
    else:
        print("Não foi possível cadastrar o livro.")


def listar():
    livros = db.listar()

    if not livros:
        print("Nenhum livro cadastrado.")
        return

    for livro in livros:
        status = "Disponível" if livro[4] else "Emprestado"
        print(
            f"ID: {livro[0]} | {livro[1]} | "
            f"{livro[2]} | {livro[3]} | {status}"
        )


def buscar():
    termo = input("Digite o título ou autor: ").strip()

    if not termo:
        print("Digite algo para pesquisar.")
        return

    resultados = db.buscar(termo)

    if not resultados:
        print("Nenhum livro encontrado.")
        return

    for livro in resultados:
        status = "Disponível" if livro[4] else "Emprestado"
        print(
            f"ID: {livro[0]} | {livro[1]} | "
            f"{livro[2]} | {status}"
        )


def atualizar():
    livro_id = input("ID do livro: ").strip()

    if not livro_id.isdigit():
        print("Erro: informe um ID válido.")
        return

    titulo = input("Novo título: ").strip()
    autor = input("Novo autor: ").strip()
    ano = input("Novo ano: ").strip()

    if not titulo or not autor or not ano:
        print("Erro: todos os campos são obrigatórios.")
        return

    if not ano.isdigit():
        print("Erro: informe um ano válido.")
        return

    if db.atualizar(livro_id, titulo, autor, ano):
        print("Livro atualizado com sucesso!")
    else:
        print("Livro não encontrado ou não foi possível atualizar.")


def excluir():
    livro_id = input("ID do livro: ").strip()

    if not livro_id.isdigit():
        print("Erro: informe um ID válido.")
        return

    if db.excluir(livro_id):
        print("Livro excluído com sucesso!")
    else:
        print("Livro não encontrado ou não foi possível excluir.")


def emprestar():
    livro_id = input("ID do livro: ").strip()

    if not livro_id.isdigit():
        print("Erro: informe um ID válido.")
        return

    if db.emprestar(livro_id):
        print("Livro emprestado com sucesso!")
    else:
        print("Livro não encontrado ou já está emprestado.")


def devolver():
    livro_id = input("ID do livro: ").strip()

    if not livro_id.isdigit():
        print("Erro: informe um ID válido.")
        return

    if db.devolver(livro_id):
        print("Livro devolvido com sucesso!")
    else:
        print("Livro não encontrado ou já está disponível.")


def main():
    global db
    db = Database()

    try:
        while True:
            menu()
            opcao = input("Escolha: ").strip()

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
