from flask import Flask, render_template, request

from dados import faixas
from radio import minutos_restantes, registrar

app = Flask(__name__)


@app.route("/", methods=["GET", "POST"])
def painel():
    aviso = None

    if request.method == "POST":
        texto = request.form.get("codigo",  "")
        aviso =  registrar( faixas, texto )

    minutos =  minutos_restantes(faixas)
    return render_template("painel.html", faixas=faixas, minutos=minutos, aviso=aviso)


if __name__ == "__main__":
    app.run()
