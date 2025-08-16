import app.repositories.medico_repository as repo

def listar():
    return repo.listar()

def criar(nome, especialidade, crm):
    repo.criar(nome, especialidade, crm)

def buscar(id):
    return repo.buscar(id)

def atualizar(id, nome, especialidade, crm):
    repo.atualizar(id, nome, especialidade, crm)

def excluir(id):
    repo.excluir(id)