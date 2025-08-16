from flask import render_template, request, redirect, url_for
from app import app
import app.services.paciente_service as service
import app.services.medico_service as medico_service

@app.route("/pacientes")
def listar_pacientes():
    pacientes = service.listar()
    return render_template("pacientes/listar.html", pacientes=pacientes)

@app.route("/pacientes/novo", methods=["GET", "POST"])
def novo_paciente():
    medicos = medico_service.listar()
    if request.method == "POST":
        service.criar(
            request.form["nome"],
            request.form["idade"],
            request.form["sexo"],
            request.form["medico_id"]
        )
        return redirect(url_for("listar_pacientes"))
    return render_template("pacientes/form.html", medicos=medicos)

@app.route("/pacientes/editar/<int:id>", methods=["GET", "POST"])
def editar_paciente(id):
    paciente = service.buscar(id)
    medicos = medico_service.listar()
    if request.method == "POST":
        service.atualizar(
            id,
            request.form["nome"],
            request.form["idade"],
            request.form["sexo"],
            request.form["medico_id"]
        )
        return redirect(url_for("listar_pacientes"))
    return render_template("pacientes/form.html", paciente=paciente, medicos=medicos)

@app.route("/pacientes/excluir/<int:id>")
def excluir_paciente(id):
    service.excluir(id)
    return redirect(url_for("listar_pacientes"))