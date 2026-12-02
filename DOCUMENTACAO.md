# Documentação - Atividade N3 - Linguagem de Programação

**Curso:** Análise e Desenvolvimento de Sistemas - UNIFASIPE, Campus Aquarela, Sinop-MT

**Disciplina:** Linguagem de Programação - Prof. Yuri Ignacio da Silva Gobatto

**Aluno(s):** Matheus Teixeira Gomes

---

## 1. Nome do projeto

API de Lista de Tarefas

## 2. Resumo

Esta Web API foi feita com Python e Flask para controlar tarefas do dia a dia. Ela permite cadastrar, consultar, alterar e apagar tarefas.
Os dados ficam guardados em uma lista na memória, sem banco de dados.
A API recebe pedidos HTTP e responde em JSON.

## 3. Módulos

1. Cadastro
2. Consulta
3. Alteração
4. Exclusão

## 4. Descrição dos módulos

**Cadastro:** cria uma tarefa nova (rota `POST /tarefas`). Recebe o `titulo` em JSON, cria a tarefa com
um `id` próprio e com `concluida` igual a `false`, e guarda na lista. Se o título não for enviado ou estiver vazio, responde 400.

**Consulta:** mostra as tarefas. `GET /tarefas` devolve a lista inteira e `GET /tarefas/<id>` devolve
uma tarefa só. Se o id não existir, responde 404.

**Alteração:** muda uma tarefa que já existe (rota `PUT /tarefas/<id>`). Dá para trocar o `titulo`, marcar
a tarefa como concluída (`concluida`) ou fazer os dois. Responde 404 se a tarefa não existir e 400 se os dados estiverem errados.

**Exclusão:** apaga uma tarefa da lista (rota `DELETE /tarefas/<id>`). Responde 404 se a tarefa não existir.

## 5. Fluxograma da aplicação

![Fluxograma](fluxograma/fluxograma.png)

## 6. Link para o repositório no GitHub

[COLOCAR AQUI O LINK DO REPOSITÓRIO NO GITHUB]
