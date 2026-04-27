import os
from Core.interfaces import ILivroRepository, INotaFiscalRepository
from Core.entities import Livro

class TxtLivroRepository(ILivroRepository):
    def __init__(self, arquivo='banco_livros.txt'):
        self.arquivo = arquivo
        self._inicializar_arquivo()

    def _inicializar_arquivo(self):
        if not os.path.exists(self.arquivo):
            livros_iniciais = [
                Livro("1984", "George Orwell", 1949, "Distopia", 5, 49.90),
                Livro("O Hobbit", "Tolkien", 1937, "Fantasia", 2, 55.00), # Coloquei 2 para acionar o alerta crítico
                Livro("Clean Code", "Robert C. Martin", 2008, "Tecnologia", 10, 120.50),
                Livro("Sapiens", "Yuval Noah Harari", 2011, "História", 1, 65.90)
            ]
            self.salvar_todos(livros_iniciais)

    def obter_todos(self):
        livros = []
        with open(self.arquivo, 'r', encoding='utf-8') as f:
            for linha in f:
                linha = linha.strip()
                if linha:
                    # Agora o TXT tem 6 itens, incluindo o preço
                    titulo, autor, ano, catalogo, estoque, preco = linha.split(';')
                    livros.append(Livro(titulo, autor, ano, catalogo, estoque, preco))
        return livros

    def salvar_todos(self, livros):
        with open(self.arquivo, 'w', encoding='utf-8') as f:
            for l in livros:
                f.write(f"{l.titulo};{l.autor};{l.ano};{l.catalogo};{l.estoque};{l.preco}\n")

class TxtNotaFiscalRepository(INotaFiscalRepository):
    def __init__(self, arquivo='registro_notas_fiscais.txt'):
        self.arquivo = arquivo

    def salvar_nota(self, nota):
        with open(self.arquivo, 'a', encoding='utf-8') as f:
            f.write(f"=== CUPOM FISCAL #{nota.id_transacao} ===\n")
            f.write(f"Data da Operação: {nota.data_compra}\n")
            f.write("-" * 40 + "\n")
            for titulo, info in nota.itens.items():
                f.write(f"{info['qtd']}x {titulo} (R$ {info['preco_un']:.2f})\n")
            f.write("-" * 40 + "\n")
            f.write(f"Qtd Total de Itens: {nota.total_itens}\n")
            f.write(f"VALOR TOTAL: R$ {nota.valor_total:.2f}\n")
            f.write("=" * 40 + "\n\n")