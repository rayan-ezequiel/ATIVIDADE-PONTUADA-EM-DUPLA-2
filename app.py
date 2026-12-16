from datetime import datetime
from flask import Flask, render_template

app = Flask(__name__)

@app.context_processor
def atualizar_data():
    return {'anoAtual': datetime.now().year}

@app.route('/')
def index():
    return render_template('index.html')