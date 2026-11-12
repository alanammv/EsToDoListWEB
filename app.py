from flask import Flask, render_template, request, session, redirect
from database import consultar_tarefas

app = Flask(__name__)
app.secret_key = "alanamaria"

# DADOS DE ACESSO DO ADM
ADMIN_EMAIL = "lanammv@gmail.com"
ADMIN_SENHA = "15022012"

# ---------------------------------------------------
@app.route("/") # HomePage - Página Inicial
def home():
    if not "login" in session:
        return redirect("/login")

    # Usuário logado
    tarefas = consultar_tarefas()
    return render_template("index.html", tarefas=tarefas)

# ----------------------------------------
# Rota de Login
@app.route("/login", methods=["GET","POST"])
def login ():
    if "login" in session:
        return redirect("/")
    
    if request.method == "GET":
        return render_template("login.html") 

    # POST
    email = request.form.get("email") # Pegando o email que estava no form HTML
    senha = request.form.get("senha") # Essa informação está no atributo name

    if email == ADMIN_EMAIL and senha == ADMIN_SENHA:
        session["login"] = True
        return redirect("/") # Redireciona para a rota
    else:
        return render_template("login.html", msgerro = "E-mail ou senha incorretos!")

# -----------------------------
# Rota logout
@app.route("/logout")
def logout():
    session.clear() # Apaga a lista sessão
    return redirect("/login")

# ---------------------------------------------------
# Tratamento de erro - Código 404
@app.errorhandler(404)
def not_found(erro):
    return render_template("erro404.html")





# ------------------------------------------------
if __name__ == "__main__": # Toda vez que executarmos uma função no python, ele perguntará se essa é a aplicação principal
    app.run(debug=True, port=5000, ) # Debug é uma função que me ajuda a encontrar erros, se eu deixar ela desligada, o servidor não exibirá o erro. Ele contará onde está o erro
# host='0.0.0.0' -> habilita o IP público