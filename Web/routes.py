from flask import Blueprint, render_template, request, session, redirect, url_for
from Infrastructure.repositories import TxtLivroRepository, TxtNotaFiscalRepository
from Core.use_cases import LivrariaUseCases

main_bp = Blueprint('main', __name__)

livro_repo = TxtLivroRepository()
nota_repo = TxtNotaFiscalRepository()
use_cases = LivrariaUseCases(livro_repo, nota_repo)


@main_bp.route('/', methods=['GET'])
def index():
    mensagem = request.args.get('mensagem', '')
    filtros = {
        'titulo': request.args.get('titulo', ''), 'autor': request.args.get('autor', ''),
        'categoria': request.args.get('categoria', ''), 'ano': request.args.get('ano', '')
    }

    livros, titulos, autores, categorias, anos = use_cases.listar_e_filtrar(filtros)

    # Inicia o carrinho na sessão se o usuário acabou de entrar no site
    if 'carrinho' not in session:
        session['carrinho'] = {}

    qtd_itens_carrinho = sum(session['carrinho'].values())

    return render_template('index.html', livros=[l.to_dict() for l in livros],
                           titulos=titulos, autores=autores, categorias=categorias, anos=anos,
                           mensagem=mensagem, qtd_carrinho=qtd_itens_carrinho)


@main_bp.route('/add_carrinho', methods=['POST'])
def add_carrinho():
    titulo = request.form.get('titulo')

    # Adiciona +1 unidade do livro escolhido no dicionário da sessão
    if 'carrinho' not in session:
        session['carrinho'] = {}

    session['carrinho'][titulo] = session['carrinho'].get(titulo, 0) + 1
    session.modified = True  # Avisa o Flask que alteramos a sessão

    return redirect(url_for('main.index', mensagem=f"'{titulo}' adicionado ao carrinho!"))


@main_bp.route('/carrinho', methods=['GET'])
def ver_carrinho():
    if 'carrinho' not in session or not session['carrinho']:
        return redirect(url_for('main.index', mensagem="Seu carrinho está vazio."))

    # Puxa os dados originais dos livros para mostrar preço e calcular o total
    livros, _, _, _, _ = use_cases.listar_e_filtrar({})
    livros_dict = {l.titulo: l for l in livros}

    itens_carrinho = []
    valor_total = 0.0

    for titulo, qtd in session['carrinho'].items():
        if titulo in livros_dict:
            livro = livros_dict[titulo]
            subtotal = livro.preco * qtd
            valor_total += subtotal
            itens_carrinho.append({
                'titulo': titulo, 'preco': livro.preco, 'qtd': qtd, 'subtotal': subtotal
            })

    return render_template('carrinho.html', itens=itens_carrinho, total=valor_total)


@main_bp.route('/limpar_carrinho', methods=['POST'])
def limpar_carrinho():
    session.pop('carrinho', None)
    return redirect(url_for('main.index', mensagem="Seu carrinho foi esvaziado."))


@main_bp.route('/finalizar_compra', methods=['POST'])
def finalizar_compra():
    # Envia o dicionário do carrinho direto para a nossa Regra de Negócio
    sucesso, mensagem = use_cases.finalizar_compra_carrinho(session.get('carrinho', {}))

    if sucesso:
        session.pop('carrinho', None)  # Limpa o carrinho após pagar

    return redirect(url_for('main.index', mensagem=mensagem))