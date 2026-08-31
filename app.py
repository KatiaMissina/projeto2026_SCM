"""Versão atualizada do projeto de controle de tarefas."""


tarefas = []


def exibir_menu():
    print("=== CONTROLE DE TAREFAS ===")
    print("1 - Adicionar tarefa")
    print("2 - Exibir tarefas")
    print("0 - Sair")


def adicionar_tarefa(descricao):
    tarefas.append(descricao)
    print(f'Tarefa "{descricao}" adicionada com sucesso.')


def listar_tarefas():
    if not tarefas:
        print("Nenhuma tarefa cadastrada.")
        return

    for numero, tarefa in enumerate(tarefas, start=1):
        print(f"{numero}. {tarefa}")


if __name__ == "__main__":
    exibir_menu()
    adicionar_tarefa("Revisar artefatos do projeto")
    listar_tarefas()
