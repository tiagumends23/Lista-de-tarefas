import sqlite3
conexao = sqlite3.connect('tarefas.db')
cursor = conexao.cursor()

cursor.execute("""
               CREATE TABLE IF NOT EXISTS tarefas (
               id INTEGER PRIMARY KEY AUTOINCREMENT,
               nome TEXT NOT NULL,
               concluida INTEGER DEFAULT 0
            )
               """)
conexao.commit()

def mostrar_menu():
    print("\n===== LISTA DE TAREFAS =====")
    print("1. Adicionar tarefa")
    print("2. Listar tarefas")
    print("3. Concluir tarefa")
    print("4. Remover tarefa")
    print("5. Sair")

def adicionar_tarefa():
    nova_tarefa = input("\nDigite o nome da tarefa")
    cursor.execute("INSERT INTO tarefas (nome) VALUES (?)", (nova_tarefa,))
    conexao.commit()
    print("✅ Tarefa adicionada com sucesso!")

def listar_tarefa():
    print("\n--- SUAS TAREFAS ---")
    cursor.execute("SELECT *FROM tarefas")
    tarefas = cursor.fetchall()

    if not tarefas:
        print("Nenhuma tarefa na lista.")
    else:
        for t in tarefas:

            status = "✔️" if t[2] == 1 else "❌"
            print(f"{t[0]}. [{status}] {t[1]}")

def concluir_tarefa():
    listar_tarefa()
    try:
        id_para_concluir = int(input("\nDigite o número (ID) da tarefa para concluir: "))
        cursor.execute("UPDATE tarefas SET concluida = 1 WHERE id = ?", (id_para_concluir,))
        if cursor.rowcount > 0:
            conexao.commit()
            print("✅ Tarefa marcada como concluída!")
        else:
            print("⚠️ ID não encontrado.")
    except ValueError:
            print("Erro:Digite um número válido.")

def remover_tarefa():
    listar_tarefa()
    try:

        id_para_remover = int(input("\nDigite o número (ID) da tarefa para remover: "))
        cursor.execute("DELETE FROM tarefas WHERE id = ?", (id_para_remover,))

        if cursor.rowcount > 0:
            conexao.commit()
            print("🗑️ Tarefa removida!")
        else:
            print("⚠️ID não encontrado")
    except ValueError:
        print("Erro: Digite um número válido")

while True:
    mostrar_menu()
    escolha = input("Escolha uma opção: ")

    if escolha == '1':
        adicionar_tarefa()
    elif escolha == '2':
        listar_tarefa()
    elif escolha == '3':
        concluir_tarefa()
    elif escolha == '4':
        remover_tarefa()
    elif escolha == '5':
        print("Saindo... Seus dados estão salvos no banco!")
        conexao.close()
        break
    else:

        print("Opção inválida. Tente novamente.")

