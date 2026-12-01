from armazenamento import carregar
from usuarios import adicionar_usuarios, remover_usuarios, editar_usuario
from remedios import adicionar_remedios, remover_remedio, listar, editar_remedio
from alarme import iniciar_alarmes
from placar import mostrar_progresso, conquistas_e_ranking
from catalogo_remedios import consultar_medicamentos
from confirmar import confirmar_dose_manual, mostrar_pendencias
from relatorio import mostrar_relatorio
from estoque import gerenciar_estoque


def menu():
    dados = carregar()
    opcoes = {
        "1": ("Adicionar usuário", adicionar_usuarios),
        "2": ("Remover usuário", remover_usuarios),
        "3": ("Adicionar remédio a um usuário", adicionar_remedios),
        "4": ("Remover remédio de um usuário", remover_remedio),
        "5": ("Listar tudo", listar),
        "6": ("Iniciar alarme", iniciar_alarmes),
        "7": ("Ver pontos e descontos", mostrar_progresso),
        "8": ("Banco de medicamentos", consultar_medicamentos),
        "9": ("Confirmar dose manualmente", confirmar_dose_manual),
        "10": ("Editar usuário", editar_usuario),
        "11": ("Editar remédio", editar_remedio),
        "12": ("Relatório de adesão", mostrar_relatorio),
        "13": ("Controle de estoque", gerenciar_estoque),
        "14": ("Conquistas e ranking", conquistas_e_ranking),
        "0": ("Sair", None),
    }
    while True:
        mostrar_pendencias(dados)
        print("\n=== Gerenciador de Remédios ===")
        for chave, (texto, _) in opcoes.items():
            print(f"{chave}- {texto}")
        escolha = input("Escolha: ").strip()
        if escolha == "0":
            print("Até mais!")
            break
        if escolha in opcoes:
            opcoes[escolha][1](dados)
        else:
            print(f"Opção inválida. Escolha entre 0 e {len(opcoes) - 1}.")


if __name__ == "__main__":
    menu()