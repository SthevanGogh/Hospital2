import app.repositories.paciente_repository as repo

def listar():
    return repo.listar()

def criar(nome, idade, sexo, medico_id):
    repo.criar(nome, idade, sexo, medico_id)

def buscar(id):
    return repo.buscar(id)

def atualizar(id, nome, idade, sexo, medico_id):
    repo.atualizar(id, nome, idade, sexo, medico_id)

def excluir(id):
    repo.excluir(id)