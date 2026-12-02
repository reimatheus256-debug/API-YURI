# Script de teste simples. Rode com a API desligada: ele usa o cliente de teste do Flask.
from app import app

cliente = app.test_client()
total = 0
falhas = 0


def conferir(nome, resposta, status_esperado):
    global total, falhas
    total += 1
    ok = resposta.status_code == status_esperado
    if not ok:
        falhas += 1
    print(("OK    " if ok else "FALHOU"), nome, "->", resposta.status_code, resposta.get_json())


conferir("GET lista vazia", cliente.get("/tarefas"), 200)
conferir("POST cria tarefa", cliente.post("/tarefas", json={"titulo": "Estudar Flask"}), 201)
conferir("POST sem titulo", cliente.post("/tarefas", json={}), 400)
conferir("POST sem corpo JSON", cliente.post("/tarefas"), 400)
conferir("POST titulo vazio", cliente.post("/tarefas", json={"titulo": "  "}), 400)
conferir("GET tarefa 1", cliente.get("/tarefas/1"), 200)
conferir("GET tarefa 99", cliente.get("/tarefas/99"), 404)
conferir("PUT marca concluida", cliente.put("/tarefas/1", json={"concluida": True}), 200)
conferir("PUT muda titulo", cliente.put("/tarefas/1", json={"titulo": "Estudar HTTP"}), 200)
conferir("PUT concluida invalida", cliente.put("/tarefas/1", json={"concluida": "sim"}), 400)
conferir("PUT sem corpo", cliente.put("/tarefas/1"), 400)
conferir("PUT tarefa 99", cliente.put("/tarefas/99", json={"concluida": True}), 404)
conferir("DELETE tarefa 1", cliente.delete("/tarefas/1"), 200)
conferir("DELETE tarefa 1 de novo", cliente.delete("/tarefas/1"), 404)
conferir("GET lista vazia de novo", cliente.get("/tarefas"), 200)

print()
print(total, "testes,", falhas, "falhas")
