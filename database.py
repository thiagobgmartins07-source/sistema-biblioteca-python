

import sqlite3


class Database:
    def __init__(self):
        self.conexao = sqlite3.connect("biblioteca.db")
        self.criar_tabela()

    def criar_tabela(self):
        self.conexao.execute("""
            CREATE TABLE IF NOT EXISTS livros (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                titulo TEXT NOT NULL,
                autor TEXT NOT NULL,
                ano TEXT,
                disponivel INTEGER DEFAULT 1
            )
        """)
        self.conexao.commit()

    def adicionar(self, titulo, autor, ano):
        try:
            self.conexao.execute(
                "INSERT INTO livros (titulo, autor, ano) VALUES (?, ?, ?)",
                (titulo, autor, ano)
            )
            self.conexao.commit()
            return True

        except sqlite3.Error as erro:
            print(f"Erro ao cadastrar livro: {erro}")
            return False

    def listar(self):
        try:
            cursor = self.conexao.execute(
                "SELECT * FROM livros"
            )
            return cursor.fetchall()

        except sqlite3.Error as erro:
            print(f"Erro ao listar livros: {erro}")
            return []

    def buscar(self, termo):
        try:
            cursor = self.conexao.execute(
                "SELECT * FROM livros WHERE titulo LIKE ? OR autor LIKE ?",
                (f"%{termo}%", f"%{termo}%")
            )
            return cursor.fetchall()

        except sqlite3.Error as erro:
            print(f"Erro ao buscar livros: {erro}")
            return []

    def atualizar(self, livro_id, titulo, autor, ano):
        try:
            cursor = self.conexao.execute(
                """UPDATE livros
                   SET titulo = ?, autor = ?, ano = ?
                   WHERE id = ?""",
                (titulo, autor, ano, livro_id)
            )
            self.conexao.commit()
            return cursor.rowcount > 0

        except sqlite3.Error as erro:
            print(f"Erro ao atualizar livro: {erro}")
            return False

    def excluir(self, livro_id):
        try:
            cursor = self.conexao.execute(
                "DELETE FROM livros WHERE id = ?",
                (livro_id,)
            )
            self.conexao.commit()
            return cursor.rowcount > 0

        except sqlite3.Error as erro:
            print(f"Erro ao excluir livro: {erro}")
            return False

    def emprestar(self, livro_id):
        try:
            cursor = self.conexao.execute(
                """UPDATE livros
                   SET disponivel = 0
                   WHERE id = ? AND disponivel = 1""",
                (livro_id,)
            )
            self.conexao.commit()
            return cursor.rowcount > 0

        except sqlite3.Error as erro:
            print(f"Erro ao emprestar livro: {erro}")
            return False

    def devolver(self, livro_id):
        try:
            cursor = self.conexao.execute(
                """UPDATE livros
                   SET disponivel = 1
                   WHERE id = ? AND disponivel = 0""",
                (livro_id,)
            )
            self.conexao.commit()
            return cursor.rowcount > 0

        except sqlite3.Error as erro:
            print(f"Erro ao devolver livro: {erro}")
            return False

    def fechar(self):
        self.conexao.close()
