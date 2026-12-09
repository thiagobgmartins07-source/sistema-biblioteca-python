# 📚 Sistema de Biblioteca em Python

Aplicação de terminal desenvolvida em Python para gerenciar o acervo de uma biblioteca. Os dados são armazenados em um banco SQLite, permitindo cadastrar, consultar e atualizar livros, além de controlar empréstimos e devoluções.

## 🖥️ Demonstração visual

A imagem abaixo é uma **representação ilustrativa** da interface de terminal e das funcionalidades do projeto; não é uma captura real de uma execução.

![Demonstração ilustrativa](assets/demo-biblioteca.svg)

## ✨ Funcionalidades

- Cadastrar livros com título, autor e ano de publicação.
- Listar os livros cadastrados e visualizar a disponibilidade.
- Buscar livros por título ou autor.
- Atualizar os dados de um livro.
- Excluir livros do acervo.
- Registrar empréstimos e devoluções.
- Impedir novo empréstimo de um livro que já está emprestado.
- Validar campos e identificadores informados.
- Criar o banco de dados e a tabela automaticamente na inicialização.

## 🧰 Tecnologias e conceitos

- **Python 3** — lógica da aplicação e interação pelo terminal.
- **SQLite** — armazenamento local dos dados.
- **SQL** — comandos de consulta e manipulação de registros.
- **Programação Orientada a Objetos** — organização do acesso ao banco em uma classe.
- **CRUD** — operações de criação, leitura, atualização e exclusão.

## 📁 Estrutura do projeto

```text
sistema-biblioteca-python/
├── main.py       # Menu e funcionalidades da aplicação
├── database.py   # Conexão e operações com o SQLite
├── readme.md     # Documentação do projeto
└── .gitignore    # Arquivos ignorados pelo Git
```

## ▶️ Como executar

1. Instale o [Python 3](https://www.python.org/downloads/).
2. Clone o repositório:

```bash
git clone https://github.com/thiagobgmartins07-source/sistema-biblioteca-python.git
```

3. Entre na pasta do projeto:

```bash
cd sistema-biblioteca-python
```

4. Execute a aplicação:

```bash
python main.py
```

No Windows, se necessário, utilize `py main.py`.

**Dependências:** o projeto utiliza apenas recursos da biblioteca padrão do Python, incluindo `sqlite3`. Não é necessário instalar pacotes externos.

Na primeira execução, o arquivo `biblioteca.db` e a tabela `livros` são criados automaticamente.

## 🗃️ Dados armazenados

A tabela `livros` possui os seguintes campos:

| Campo | Finalidade |
|---|---|
| `id` | Identificador único do livro |
| `titulo` | Título da obra |
| `autor` | Autor da obra |
| `ano` | Ano de publicação |
| `disponivel` | Indica se o livro está disponível para empréstimo |

## 🎯 Objetivo de aprendizagem

Projeto criado para praticar Python, organização do código em módulos e classes, operações CRUD, consultas SQL, tratamento de erros do SQLite e controle de estado dos registros.

## 👨‍💻 Autor

**Thiago Borges**

- [GitHub](https://github.com/thiagobgmartins07-source)
- [LinkedIn](https://www.linkedin.com/in/thiago-bg-mts/)
