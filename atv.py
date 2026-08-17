
import os


print("===== Gerenciador =====")
tarefas = [
    {
    "nome": "Estudar Python",
    "concluida": False
    },
    {
    "nome": "Fazer exercício",
    "concluida": False
    }
]

def limpar_tela():
    os.system('cls' if os.name == 'nt' else 'clear')

def menu():
    print("\n1-Adicionar tarefa")
    print("2-Listar tarefas")
    print("3-Remover tarefas")
    print("4-Concluir tarefas")
    print("5-Sair")

def adicionar_tarefa(tarefas):
    limpar_tela()
    tarefa_desejada = input("Qual tarefa deseja adicionar a lista?\n")
    nova_tarefa = {"nome": tarefa_desejada, "concluida": False}
    tarefas.append(nova_tarefa)
    print("\nTarefa adicionada com sucesso")
    return tarefas

def listar_tarefa(tarefas):
    limpar_tela()
    for i, tarefa in enumerate(tarefas):
        print(f"{i + 1} - {tarefa['nome'].ljust(20)} | {tarefa['concluida']}")

def remover_tarefa(tarefas):
    limpar_tela()
    listar_tarefa(tarefas)
    try:
        numero = int(input("Digite um número que deseja retirar da lista:"))
        indice = numero -1

        if 1 <= numero <= len(tarefas):
            tarefa_removida = tarefas.pop(indice)
            print(f"\nTarefa '{tarefa_removida['nome']}' removida com sucesso")
        else:
            print("\nNão existe essa tarefa")
    except ValueError:
        print("\nPor favor, digite apenas números")    

def concluir_tarefa(tarefas):
    limpar_tela()
    listar_tarefa(tarefas)
    numero = int(input("Qual tarefa deseja concluir? "))
    indice = numero - 1
    while True:
        if numero >= 1 and numero <= len(tarefas):
            print("\nTarefa concluida com sucesso!")

        else:
            print("Não existe está tarefa!")
        break


while True:
    menu()
    try:
        escolha = int(input("Qual opção você deseja?"))
    except ValueError:
        print("Digite apenas um número!")
        continue

    if escolha == 1:
        adicionar_tarefa(tarefas)
    elif escolha == 2:
        listar_tarefa(tarefas)
    elif escolha == 3:
        listar_tarefa(tarefas)
        remover_tarefa(tarefas)
    elif escolha == 4:
        concluir_tarefa(tarefas)
    elif escolha ==5:
        break
    else:
        print("opção inválida!")

