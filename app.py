from datetime import datetime
from flask import Flask, render_template

app = Flask(__name__)

@app.context_processor
def atualizar_data():
    return {'anoAtual': datetime.now().year}

@app.route('/')
def index():
    return render_template('index.html')
@app.route('/sobre')
def contato():
    return render_template('index.html')
@app.route('/servicos')
def contato():
    return render_template('servicos.html')
@app.route('/contato')
def contato():
    return render_template('index.html')
@app.route('/equipe')
def equipe():
    return render_template('equipe.html')
@app.route('/portfolio')
def portfolio():
    return render_template('portfolio.html')