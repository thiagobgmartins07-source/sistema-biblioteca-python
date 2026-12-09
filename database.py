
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
        self.conexao.execute(
            "INSERT INTO livros (titulo, autor, ano) VALUES (?, ?, ?)",
            (titulo, autor, ano)
        )
        self.conexao.commit()

    def listar(self):
        cursor = self.conexao.execute("SELECT * FROM livros")
        return cursor.fetchall()

    def buscar(self, termo):
        cursor = self.conexao.execute(
            "SELECT * FROM livros WHERE titulo LIKE ? OR autor LIKE ?",
            (f"%{termo}%", f"%{termo}%")
        )
        return cursor.fetchall()

    def atualizar(self, livro_id, titulo, autor, ano):
        cursor = self.conexao.execute(
            """UPDATE livros
               SET titulo = ?, autor = ?, ano = ?
               WHERE id = ?""",
            (titulo, autor, ano, livro_id)
        )
        self.conexao.commit()
        return cursor.rowcount > 0

    def excluir(self, livro_id):
        cursor = self.conexao.execute(
            "DELETE FROM livros WHERE id = ? AND disponivel = 1",
            (livro_id,)
        )
        self.conexao.commit()
        return cursor.rowcount > 0

    def emprestar(self, livro_id):
        cursor = self.conexao.execute(
            """UPDATE livros SET disponivel = 0
               WHERE id = ? AND disponivel = 1""",
            (livro_id,)
        )
        self.conexao.commit()
        return cursor.rowcount > 0

    def devolver(self, livro_id):
        cursor = self.conexao.execute(
            """UPDATE livros SET disponivel = 1
               WHERE id = ? AND disponivel = 0""",
            (livro_id,)
        )
        self.conexao.commit()
        return cursor.rowcount > 0

    def fechar(self):
        self.conexao.close()
