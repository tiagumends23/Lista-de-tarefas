import sqlite3
conexao = sqlite3.connect('tarefas.db')
cursor = conexao.cursor()
cursor.execute (""" CREATE TABLE IF NOT EXISTS tarefas (id INTEGER PRIMARY KEY AUTOINCREMENT, nome TEXT NOT NULL) """)
conexao.commit()
def adicionar_tarefa():
    nova_tarefa = input("\nDigite o nome da tarefa")
    cursor.execute("INSERT INTO tarefas (nome) VALUES (?)", (NOVA_TAREFA,))
    
    conexao.commit()
    print("✅ Tarefa adicionada com sucesso!")

def listar_tarefas():
    print("\n--- SUAS TAREFAS ---")

    cursor.execute("SELECT * FROM tarefas")
    tarefas = cursor.fetchall()
    
    if not tarefas:
        print(f"[{t[0]}] {t[1]}")

def remover_tarefa():
    listar_tarefas()
    id_para_mover = input("\nDigite o numero (ID) da tarefa para remover:")

    try:
        cursor.execute("DELETE FROM tarefas WHERE id = ?", (id_para_remover,))
        if cursor.rowcount > 0:
            conexao.commit()
            print("🗑️ Tarefa removida!")
        else:
            print("⚠️ID não encontrado.")
    1except:
        print("Erro: Digite um numero valido.")

    while True:
        print("\n=== MENU ===")
        print("1. Adicionar Tarefa")
        print("2. Listar Tarefas")
        print("3. Remover Tarefa")
        print("4. Sair")

        opcao = input("Escolha uma opção:")

        if opcao == '1':
            adicionar_tarefa()
        elif opcao == '2':
            listar_tarefas()
        elif opcao == '3':
            remover_tarefa()
        elif opcao == '4':
            print("Saindo... Seus dados estão salvos no banco!")
            conexao.close ()
            break
        else:
            print ("Opção inválida.")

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
        concluir_tarefa
    elif escolha == "4":
        remover_tarefa()
    elif escolha == "5":
        print("Saindo...")
        break
    else:
        print("Opção inválida. Tente novamente")