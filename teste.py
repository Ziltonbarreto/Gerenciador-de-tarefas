tarefas = [
    {
        "nome": "Estudar python",
        "prioridade": "Alta",
        "concluida": False
    },
    {
        "nome": "Fazer exercicio",
        "prioridade": "Alta",
        "concluida": True
    }
]

for tarefa in tarefas:
    print(tarefa["nome"])

    if tarefa["concluida"]:
        print("Concluida: SIM")
    else:
        print("Concluida: NÃO")