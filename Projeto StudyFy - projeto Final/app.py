from flask import Flask, render_template, request, redirect, url_for
import json

app = Flask(__name__)

def carregar_tarefas():
    try:
        with open('tarefas.json', 'r', encoding='utf-8') as f:
            return json.load(f)
    except (FileNotFoundError, json.JSONDecodeError):
        return []

def salvar_tarefas(tarefas):
    with open('tarefas.json', 'w', encoding='utf-8') as f:
        json.dump(tarefas, f, indent=4, ensure_ascii=False)

def carregar_usuarios():
    try:
        with open('usuarios.json', 'r', encoding='utf-8') as f:
            return json.load(f)
    except (FileNotFoundError, json.JSONDecodeError):
        return []

def salvar_usuarios(usuarios):
    with open('usuarios.json', 'w', encoding='utf-8') as f:
        json.dump(usuarios, f, indent=4, ensure_ascii=False)

# ==========================================
# ROTAS
# ==========================================

@app.route("/")
def index():
    return render_template("index.html")

# LOGIN
@app.route("/login", methods=["GET", "POST"])
def login():
    erro = None
    if request.method == "POST":
        usuario = request.form.get("usuario")
        senha = request.form.get("senha")

        usuarios = carregar_usuarios()
        for user in usuarios:
            if user["usuario"] == usuario and user["senha"] == senha:
                return redirect(url_for("menu"))

        erro = "Usuário ou senha incorretos!"

    return render_template("login.html", erro=erro)

# CRIAR CONTA
@app.route("/criarConta", methods=["GET", "POST"])
def criarConta():
    if request.method == "POST":
        nome = request.form.get("nome")
        email = request.form.get("email")
        cpf = request.form.get("cpf")
        usuario = request.form.get("usuario")
        senha = request.form.get("senha")

        usuarios = carregar_usuarios()
        
        # Verifica se o usuario já existe
        for user in usuarios:
            if user["usuario"] == usuario:
                return render_template("criarConta.html", erro="Nome de usuário já existe!")

        novo_usuario = {
            "nome": nome,
            "email": email,
            "cpf": cpf,
            "usuario": usuario,
            "senha": senha
        }
        usuarios.append(novo_usuario)
        salvar_usuarios(usuarios)

        return redirect(url_for("login"))

    return render_template("criarConta.html")

# MENU
@app.route("/menu")
def menu():
    return render_template("menu.html")

# CADASTRAR TAREFA
@app.route("/nova_tarefa", methods=["GET", "POST"])
def nova_tarefa():
    if request.method == "POST":
        nome = request.form.get("nome")
        urgente = request.form.get("urgente")

        tarefas = carregar_tarefas()

        nova_tarefa = {
            "id": len(tarefas),
            "nome": nome,
            "urgente": urgente == "s",
            "concluida": False
        }
        tarefas.append(nova_tarefa)
        salvar_tarefas(tarefas)

        return redirect(url_for("listar"))

    return render_template("nova_tarefa.html")

# LISTAR TAREFAS
@app.route("/listar")
def listar():
    tarefas = carregar_tarefas()
    return render_template("listar.html", tarefas=tarefas)

# TAREFAS URGENTES
@app.route("/urgentes")
def urgentes():
    todas = carregar_tarefas()
    urgentes_lista = [t for t in todas if t["urgente"]]
    return render_template("urgentes.html", tarefas=urgentes_lista)

# CONCLUIR TAREFA
@app.route("/concluir/<int:id>")
def concluir(id):
    tarefas = carregar_tarefas()
    for t in tarefas:
        if t["id"] == id:
            t["concluida"] = True
            break
    salvar_tarefas(tarefas)
    return redirect(url_for("listar"))

if __name__ == "__main__":
    app.run(debug=True)