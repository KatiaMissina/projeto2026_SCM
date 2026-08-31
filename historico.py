"""Registra informações simples sobre a evolução do projeto."""


ALTERACOES = [
    "Criação do menu inicial",
    "Inclusão da funcionalidade de adicionar tarefas",
    "Inclusão da listagem de tarefas",
]


def exibir_historico():
    print("=== HISTÓRICO DE ALTERAÇÕES ===")
    for numero, alteracao in enumerate(ALTERACOES, start=1):
        print(f"{numero}. {alteracao}")


if __name__ == "__main__":
    exibir_historico()
