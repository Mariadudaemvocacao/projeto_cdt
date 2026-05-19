from flask import Flask, render_template, redirect, url_for

app = Flask(__name__)

@app.route('/')
def index():
    return render_template('index.html')

@app.route('/menu')
def menu():
    # Aqui podes adicionar a lógica para carregar os itens do menu de uma base de dados ou ficheiro
    menu_items = [
        {'name': 'Hambúrguer Clássico', 'description': 'Pão, carne, queijo, alface, tomate', 'price': 'R$ 25,00'},
        {'name': 'Hambúrguer Duplo', 'description': 'Pão, 2 carnes, 2 queijos, bacon', 'price': 'R$ 35,00'},
        {'name': 'Batata Frita', 'description': 'Porção individual de batatas fritas', 'price': 'R$ 10,00'},
        {'name': 'Refrigerante', 'description': 'Lata de 350ml', 'price': 'R$ 7,00'},
    ]
    return render_template('menu.html', menu_items=menu_items)

@app.route('/login')
def login():
    # Placeholder para a página de login/autenticação
    return 'Página de Login (em construção)'

@app.route('/fazer_pedido')
def fazer_pedido():
    # Redireciona para o menu para simular o início de um pedido
    return redirect(url_for('menu'))

if __name__ == '__main__':
    app.run(debug=True)
