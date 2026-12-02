# API de Lista de Tarefas

Web API feita com Python e Flask para cadastrar, consultar, alterar e apagar tarefas.
As tarefas ficam guardadas na memória, então somem quando o servidor é desligado.

## Como executar

Precisa ter o Python instalado. No Prompt de Comando, dentro da pasta do projeto:

```
python -m venv venv
venv\Scripts\activate
pip install -r requirements.txt
python app.py
```

A API fica em `http://127.0.0.1:5000`.

## Rotas

- `GET /tarefas` - lista todas as tarefas
- `GET /tarefas/<id>` - mostra uma tarefa
- `POST /tarefas` - cria uma tarefa
- `PUT /tarefas/<id>` - altera o titulo e/ou o concluida
- `DELETE /tarefas/<id>` - apaga uma tarefa

Exemplo de tarefa:

```json
{"id": 1, "titulo": "Estudar Flask", "concluida": false}
```

## Testes

```
python testar_api.py
```

O script testa as rotas e mostra `OK` ou `FALHOU` em cada teste.
