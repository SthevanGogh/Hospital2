from app.database import get_conexao

def listar():
    conn = get_conexao()
    cursor = conn.cursor()
    cursor.execute("""
        SELECT p.*, m.nome as medico_nome 
        FROM pacientes p 
        LEFT JOIN medicos m ON p.medico_id = m.id
    """)
    pacientes = cursor.fetchall()
    conn.close()
    return pacientes

def criar(nome, idade, sexo, medico_id):
    conn = get_conexao()
    cursor = conn.cursor()
    cursor.execute(
        "INSERT INTO pacientes (nome, idade, sexo, medico_id) VALUES (?, ?, ?, ?)",
        (nome, idade, sexo, medico_id)
    )
    conn.commit()
    conn.close()

def buscar(id):
    conn = get_conexao()
    cursor = conn.cursor()
    cursor.execute("SELECT * FROM pacientes WHERE id=?", (id,))
    paciente = cursor.fetchone()
    conn.close()
    return paciente

def atualizar(id, nome, idade, sexo, medico_id):
    conn = get_conexao()
    cursor = conn.cursor()
    cursor.execute(
        "UPDATE pacientes SET nome=?, idade=?, sexo=?, medico_id=? WHERE id=?",
        (nome, idade, sexo, medico_id, id)
    )
    conn.commit()
    conn.close()

def excluir(id):
    conn = get_conexao()
    cursor = conn.cursor()
    cursor.execute("DELETE FROM pacientes WHERE id=?", (id,))
    conn.commit()
    conn.close()