from Core.entities import NotaFiscal


class LivrariaUseCases:
    def __init__(self, livro_repo, nota_repo):
        self.livro_repo = livro_repo
        self.nota_repo = nota_repo

    def listar_e_filtrar(self, filtros):
        livros = self.livro_repo.obter_todos()

        titulos = sorted(list(set([l.titulo for l in livros])))
        autores = sorted(list(set([l.autor for l in livros])))
        categorias = sorted(list(set([l.catalogo for l in livros])))
        anos = sorted(list(set([l.ano for l in livros])), reverse=True)

        livros_filtrados = []
        for l in livros:
            if filtros.get('titulo') and filtros['titulo'] != l.titulo: continue
            if filtros.get('autor') and filtros['autor'] != l.autor: continue
            if filtros.get('categoria') and filtros['categoria'] != l.catalogo: continue
            if filtros.get('ano') and int(filtros['ano']) != l.ano: continue
            livros_filtrados.append(l)

        return livros_filtrados, titulos, autores, categorias, anos

    def finalizar_compra_carrinho(self, quantidades_solicitadas):
        if not quantidades_solicitadas:
            return False, "O carrinho está vazio. Selecione os itens que deseja."

        livros = self.livro_repo.obter_todos()
        livros_dict = {l.titulo: l for l in livros}

        carrinho_detalhado = {}
        valor_total_compra = 0.0

        # 1. VALIDAÇÃO DE ESTOQUE
        for titulo, quantidade in quantidades_solicitadas.items():
            if titulo not in livros_dict:
                return False, f"Erro: Livro '{titulo}' não encontrado no sistema."
            if livros_dict[titulo].estoque < quantidade:
                return False, f"Erro: Estoque insuficiente para '{titulo}'. Restam apenas {livros_dict[titulo].estoque} unidades."

        # 2. EFETIVAÇÃO E CÁLCULO
        for titulo, quantidade in quantidades_solicitadas.items():
            livro = livros_dict[titulo]
            livro.estoque -= quantidade  # Baixa o estoque

            # Guarda os detalhes para a nota fiscal
            carrinho_detalhado[titulo] = {
                'qtd': quantidade,
                'preco_un': livro.preco
            }
            valor_total_compra += (quantidade * livro.preco)

        # 3. SALVAR ALTERAÇÕES E GERAR NOTA
        self.livro_repo.salvar_todos(livros)
        nota = NotaFiscal(carrinho_detalhado, valor_total_compra)
        self.nota_repo.salvar_nota(nota)

        return True, f"Compra finalizada com sucesso! Total: R$ {valor_total_compra:.2f}. Nota Fiscal #{nota.id_transacao} enviada para faturamento."