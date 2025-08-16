from flask import render_template, request, redirect, url_for
from app import app
import app.services.medico_service as service

@app.route("/medicos")
def listar_medicos():
    medicos = service.listar()
    return render_template("medicos/listar.html", medicos=medicos)

@app.route("/medicos/novo", methods=["GET", "POST"])
def novo_medico():
    if request.method == "POST":
        service.criar(request.form["nome"], request.form["especialidade"], request.form["crm"])
        return redirect(url_for("listar_medicos"))
    return render_template("medicos/form.html")

@app.route("/medicos/editar/<int:id>", methods=["GET", "POST"])
def editar_medico(id):
    medico = service.buscar(id)
    if request.method == "POST":
        service.atualizar(id, request.form["nome"], request.form["especialidade"], request.form["crm"])
        return redirect(url_for("listar_medicos"))
    return render_template("medicos/form.html", medico=medico)

@app.route("/medicos/excluir/<int:id>")
def excluir_medico(id):
    service.excluir(id)
    return redirect(url_for("listar_medicos"))