tarefas = []
[{'tarefa': 'Estudar Python', 'concluida': False}]

def mostrar_menu():
    print("\n===== LISTA DE TAREFAS =====")
    print("1. Adicionar tarefa")
    print("2. Listar tarefas")
    print("3. Concluir tarefa")
    print("4. Remover tarefa")
    print("5. Sair")

def adicionar_tarefa():
    tarefa = input("Digite a nova tarefa: ")
    tarefas.append({"tarefa": tarefa, "concluida": False})
    print("Tarefa adicionada com sucesso!")

def listar_tarefas():
    if not tarefas:
        print("nenhuma tarefa na lista.")
    else:
        for i, t in enumerate(tarefas):
            status = "✔️" if t["concluida"] else "❌"
            print(f"{i+1}. [{status}] {t['tarefa']}")

def concluir_tarefa():
    listar_tarefas()
    indice = int(input("Digite o número da tarefa concluída: ")) - 1
    if 0 <= indice < len(tarefas):
        tarefas[indice]["concluida"] = True
        print("Tarefa marcada como concluída.")
    else:
        print("Índice inválido.")

def remover_tarefa():
    listar_tarefas()
    indice = int(input("Digite o número da tarefa a remover:")) - 1
    if 0 <= indice < len(tarefas):                            
        tarefa_removida = tarefas.pop(indice)
        print("Tarefa removida com sucesso!")
    else:
        print("Índice  inválido.")


while True:
    mostrar_menu()
    escolha = input("Escolha uma opção: ")

    if escolha == "1":
        adicionar_tarefa()
    elif escolha == "2":
        listar_tarefas()
    elif escolha == "3":
        concluir_tarefa()
    elif escolha == "4":
        remover_tarefa()
    elif escolha == "5":
        print("Saindo...")
        break
    else:
        print("Opção inválida. Tente novamente")