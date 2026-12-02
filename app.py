from flask import Flask, jsonify, request

app = Flask(__name__)

tarefas = []      # aqui ficam as tarefas (somem quando o servidor desliga)
proximo_id = 1    # controla o número de cada tarefa nova


def buscar_tarefa(id):
    # percorre a lista procurando a tarefa com a id pedida
    for tarefa in tarefas:
        if tarefa["id"] == id:
            return tarefa
    return None


# ---------- MÓDULO CONSULTA ----------

@app.route("/tarefas", methods=["GET"])
def listar_tarefas():
    return jsonify(tarefas), 200


@app.route("/tarefas/<int:id>", methods=["GET"])
def ver_tarefa(id):
    tarefa = buscar_tarefa(id)
    if tarefa is None:
        return jsonify({"erro": "Tarefa não encontrada"}), 404
    return jsonify(tarefa), 200


# ---------- MÓDULO CADASTRO ----------

@app.route("/tarefas", methods=["POST"])
def criar_tarefa():
    global proximo_id
    dados = request.get_json(silent=True)
    if not dados or not isinstance(dados.get("titulo"), str) or dados["titulo"].strip() == "":
        return jsonify({"erro": "Envie o campo titulo com um texto"}), 400

    tarefa = {"id": proximo_id, "titulo": dados["titulo"].strip(), "concluida": False}
    tarefas.append(tarefa)
    proximo_id = proximo_id + 1
    return jsonify(tarefa), 201


# ---------- MÓDULO ALTERAÇÃO ----------

@app.route("/tarefas/<int:id>", methods=["PUT"])
def alterar_tarefa(id):
    tarefa = buscar_tarefa(id)
    if tarefa is None:
        return jsonify({"erro": "Tarefa não encontrada"}), 404

    dados = request.get_json(silent=True)
    if not dados:
        return jsonify({"erro": "Envie titulo e/ou concluida"}), 400

    if "titulo" in dados:
        if not isinstance(dados["titulo"], str) or dados["titulo"].strip() == "":
            return jsonify({"erro": "titulo precisa ser um texto"}), 400
        tarefa["titulo"] = dados["titulo"].strip()

    if "concluida" in dados:
        if not isinstance(dados["concluida"], bool):
            return jsonify({"erro": "concluida precisa ser true ou false"}), 400
        tarefa["concluida"] = dados["concluida"]

    return jsonify(tarefa), 200


# ---------- MÓDULO EXCLUSÃO ----------

@app.route("/tarefas/<int:id>", methods=["DELETE"])
def apagar_tarefa(id):
    tarefa = buscar_tarefa(id)
    if tarefa is None:
        return jsonify({"erro": "Tarefa não encontrada"}), 404

    tarefas.remove(tarefa)
    return jsonify({"mensagem": "Tarefa apagada"}), 200


if __name__ == "__main__":
    app.run(debug=True)
