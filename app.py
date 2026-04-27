from flask import Flask
from Web.routes import main_bp

app = Flask(__name__, template_folder='Web/Views')

# Chave secreta obrigatória para usar o 'session' do carrinho
app.secret_key = 'minha_chave_secreta_super_segura'

app.register_blueprint(main_bp)

if __name__ == '__main__':
    app.run(debug=True)