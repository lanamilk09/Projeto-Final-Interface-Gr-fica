import customtkinter as ctk 
from tkinter import messagebox
import sqlite3

ctk.set_appearance_mode("light")
ctk.set_default_color_theme("green")

DB_NAME = "biblioteca_crud.db" # Define o nome do banco de dados 

class Database: 
    def __init__(self, db_name = DB_NAME): 
        self.conn = sqlite3.connect(db_name)
        self.conn.execute("PRAGMA foreign_keys = ON") # ativa as chaves estrangeiras 
        self.create_tables()
        self.seed_data()

    def create_tables(self): 
        cursor = self.conn.cursor()

        cursor.execute("""
                        CREATE TABLE IF NOT EXISTS livros (
                       id INTEGER PRIMARY KEY AUTOINCREMENT,
                       nome TEXT NOT NULL, 
                       autor TEXT NOT NULL, 
                       descricao TEXT NOT NULL, 
                       data_publicacao TEXT NOT NULL
                            )
                        """)
        cursor.execute("""
                        CREATE TABLE IF NOT EXISTS emprestimos(
                       id INTEGER PRIMARY KEY AUTOINCREMENT,
                       livro_id INTEGER NOT NULL, 
                       nome_leitor TEXT NOT NULL,
                       data_retirada TEXT NOT NULL, 
                       data_devolucao TEXT, 
                       FOREIGN KEY (livro_id) REFERENCES livros(id)
                       )
                        """)
        
    def seed_data(self): 
        livros = [
            (1, "Dom Casmurro", "Machado de Assis", "Romance sobre amor, ciúmes e memória.", "1899-01-01"),
            (2, "O Pequeno Príncipe", "Antoine de Saint-Exupéry", "Uma história sobre amizade e descobertas.", "1943-04-06"),
            (3, "1984", "George Orwell", "Romance distópico sobre vigilância e controle social.", "1949-06-08"),
            (4, "Orgulho e Preconceito", "Jane Austen", "Romance sobre relacionamentos e diferenças sociais.", "1813-01-28"),
            (5, "A Metamorfose", "Franz Kafka", "Narrativa sobre transformação e isolamento.", "1915-01-01"),
            (6, "Harry Potter e a Pedra Filosofal", "J.K. Rowling", "A história de um jovem que descobre ser bruxo.", "1997-06-26"),
            (7, "O Hobbit", "J.R.R. Tolkien", "Uma aventura fantástica pela Terra-média.", "1937-09-21"),
            (8, "A Revolução dos Bichos", "George Orwell", "Uma sátira política sobre poder e sociedade.", "1945-08-17"),
            (9, "Capitães da Areia", "Jorge Amado", "História de um grupo de crianças abandonadas.", "1937-01-01"),
            (10, "A Biblioteca da Meia-Noite", "Matt Haig", "Uma narrativa sobre escolhas e possibilidades.", "2020-08-13"),
        ]

        emprestimos = [
            (1, 1, "Ana Souza", "2026-11-01", "2026-11-10"),
            (2, 2, "Bruno Lima", "2026-11-03", "2026-11-12"),
            (3, 3, "Carla Mendes", "2026-11-05", None),
            (4, 4, "Daniel Rocha", "2026-11-08", "2026-11-18"),
            (5, 5, "Eduarda Alves", "2026-11-10", None),
            (6, 6, "Felipe Costa", "2026-11-12", "2026-11-22"),
            (7, 7, "Gabriela Martins", "2026-11-15", None),
            (8, 8, "Henrique Silva", "2026-11-18", "2026-11-28"),
            (9, 9, "Isabela Freitas", "2026-11-20", None),
            (10, 10, "João Pereira", "2026-11-22", "2026-12-02"),
            (11, 1, "Mariana Oliveira", "2026-12-03", None),
            (12, 2, "Pedro Santos", "2026-12-05", None),
        ]
        cursor = self.conn.cursor()
        cursor.execute("SELECT COUNT(*) FROM livros")

        if cursor.fetchone()[0] ==0: 
            cursor.executemany(
                "INSERT INTO livros (id,nome, autor, descricao, data_publicacao) VALUES (?,?,?,?,?)",
                livros
            )
        cursor.execute("SELECT COUNT (*) FROM emprestimos")
        if cursor.fetchone()[0] == 0: 
            cursor.executemany(
                "INSERT INTO emprestimos (id,livro_id, nome_leitor, data_retirada, data_devolucao) VALUES (?,?,?,?,?)", 
                emprestimos 
            )
        self.conn.commit()

    def listar_livros(self): 
        return self.conn.execute(
            "SELECT nome, autor, descricao, data_publicacao FROM livros ORDER BY id ", 
            
        ).fetchall()
    
    def buscar_livro(self, livro_id): 
        return self.conn.execute(
            "SELECT nome, autor, descricao, data_publicacao FROM livros WHERE id =?", 
            (livro_id, )
        ).fetchone()
    def inserir_livro(self, nome, autor, descricao, data_publicacao): 
        self.conn.execute(
            "INSERT INTO livros (nome, autor, descricao, data_publicacao) VALUES (?,?,?,?)", 
            (nome, autor, descricao, data_publicacao)
        )
        self.conn.commit()
    def atualizar_livro(self, livro_id, nome, autor, descricao, data_publicacao): 
        self.conn.execute(
            "UPDATE livros SET nome = ?, autor = ?, descricao =?, data_publicacao = ? WHERE id =?", 
            (nome, autor, descricao, data_publicacao,livro_id)
        )
        self.conn.commit()

    def deletar_livro(self, livro_id): 
        self.conn.execute("DELETE FROM livros WHERE id = ?", (livro_id,))
        self.conn.commit()
            #----------------- Emprestimo ----------------------------

                       
    def listar_emprestimos_devolvidos(self): 
        return self.conn.execute(
            """SELECT emprestimos.id, livros.nome,emprestimos.livro_id, emprestimos.nome_leitor, emprestimos.data_retirada, data_devolucao
              FROM emprestimos
              INNER JOIN livros ON emprestimos.livro_id = livros.id  
              WHERE emprestimos.data_devolucao IS NOT NULL 
              ORDER BY livros.nome""", 

        ).fetchall()
    def listar_emprestimos_abertos(self): 
        return self.conn.execute(
            """
                SELECT emprestimos.livro_id,livros.nome, emprestimos.nome_leitor, emprestimos.data_retirada, emprestimos.data_devolucao
                FROM emprestimos 
                INNER JOIN livros ON emprestimos.livro_id = livros.id
                WHERE emprestimos.data_devolucao IS NULL 
                ORDER BY livros.nome"""
        ).fetchall()
    def buscar_emprestimos_devolvidos(self,emprestimo_id): 
        return self.conn.execute(
            """SELECT id, livro_id, nome_leitor, data_retirada,data_devolucao
              FROM emprestimos 
              WHERE data_devolucao IS NOT NULL
              AND id = ?""", 
              (emprestimo_id, )
        ).fetchone()
    def buscar_emprestimos_abertos(self,emprestimo_id): 
        return self.conn.execute(
            """SELECT id, livro_id, nome_leitor, data_retirada, data_devolucao 
            FROM emprestimos 
            WHERE data_devolucao IS NULL
            AND id =?""",
            (emprestimo_id,)
        ).fetchone()
    def adicionar_emprestimo(self, livro_id, nome_leitor, data_retirada): 
        self.conn.execute(
            "INSERT INTO emprestimos ( livro_id,nome_leitor, data_retirada ) VALUES (?,?,?)",
         (livro_id, nome_leitor, data_retirada)
        )
        self.conn.commit()
    def atualizar_emprestimo(self, emprestimo_id, data_devolucao): 
        self.conn.execute(
            """ UPDATE emprestimos 
            SET data_devolucao = ? 
            WHERE id = ? 
            """,
            (data_devolucao, emprestimo_id)
        )
        self.conn.commit

    def verificar_disponibilidade(self, livro_id):
        resultado = self.conn.execute(
            """SELECT id FROM emprestimos
            WHERE livro_id = ?
            AND data_devolucao IS NULL""",
            (livro_id,)
        ).fetchone()

        return resultado is None


    def deletar_emprestimo(self, emprestimo_id): 
        self.conn.execute("DELETE FROM emprestimos WHERE id=? ", (emprestimo_id))
        self.conn.commit()


    def fechar(self): 
        self.conn.close()


