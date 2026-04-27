import uuid
from datetime import datetime

class Livro:
    def __init__(self, titulo, autor, ano, catalogo, estoque, preco):
        self.titulo = titulo
        self.autor = autor
        self.ano = int(ano)
        self.catalogo = catalogo
        self.estoque = int(estoque)
        self.preco = float(preco)
        # Regra de negócio: Se o estoque é menor ou igual a 2, consideramos crítico
        self.estoque_critico = self.estoque <= 2 and self.estoque > 0

    def to_dict(self):
        return vars(self)

class NotaFiscal:
    def __init__(self, carrinho_de_compras, valor_total):
        self.id_transacao = str(uuid.uuid4())[:8].upper()
        self.data_compra = datetime.now().strftime("%d/%m/%Y %H:%M:%S")
        self.itens = carrinho_de_compras # Ex: {'1984': {'qtd': 2, 'preco_un': 49.9}}
        self.total_itens = sum(item['qtd'] for item in carrinho_de_compras.values())
        self.valor_total = valor_total