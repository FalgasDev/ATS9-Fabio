def validar_lista_tarefas(response):
    body = response.json()

    assert isinstance(body, list), (
        f"Esperava uma lista, mas recebeu: {type(body).__name__}"
    )

    assert len(body) > 0, "A lista de tarefas está vazia."

    tem_completed = any("completed" in tarefa for tarefa in body)
    assert tem_completed, (
        "Nenhuma tarefa na lista contém a chave 'completed'."
    )
