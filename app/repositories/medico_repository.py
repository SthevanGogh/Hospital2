from app.database import get_conexao

def listar():
    conn = get_conexao()
    cursor = conn.cursor()
    cursor.execute("SELECT * FROM medicos")
    medicos = cursor.fetchall()
    conn.close()
    return medicos

def criar(nome, especialidade, crm):
    conn = get_conexao()
    cursor = conn.cursor()
    cursor.execute("INSERT INTO medicos (nome, especialidade, crm) VALUES (?, ?, ?)", (nome, especialidade, crm))
    conn.commit()
    conn.close()

def buscar(id):
    conn = get_conexao()
    cursor = conn.cursor()
    cursor.execute("SELECT * FROM medicos WHERE id=?", (id,))
    medico = cursor.fetchone()
    conn.close()
    return medico

def atualizar(id, nome, especialidade, crm):
    conn = get_conexao()
    cursor = conn.cursor()
    cursor.execute("UPDATE medicos SET nome=?, especialidade=?, crm=? WHERE id=?", (nome, especialidade, crm, id))
    conn.commit()
    conn.close()

def excluir(id):
    conn = get_conexao()
    cursor = conn.cursor()
    cursor.execute("DELETE FROM medicos WHERE id=?", (id,))
    conn.commit()
    conn.close()