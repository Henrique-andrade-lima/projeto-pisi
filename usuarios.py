from armazenamento import salvar
from entrada import ler_texto, escolher_usuario
from progresso import apagar_usuario, renomear_usuario


def adicionar_usuarios(dados):
    nome = ler_texto("Nome do novo usuário: ")
    if nome in dados:
        print("Esse usuário já foi cadastrado.")
        return
    dados[nome] = []
    salvar(dados)
    print(f"Usuário/a {nome} cadastrado")


def editar_usuario(dados):
    antigo = escolher_usuario(dados)
    if antigo is None:
        return
    novo = ler_texto(f"Novo nome para {antigo}: ")
    if novo == antigo:
        print("O nome é igual ao atual. Nada foi alterado.")
        return
    if novo in dados:
        print("Já existe um usuário com esse nome.")
        return
    # Reconstrói o dicionário NO LUGAR (sem criar outro), mantendo a ordem
    itens = list(dados.items())
    dados.clear()
    for chave, valor in itens:
        dados[novo if chave == antigo else chave] = valor
    renomear_usuario(antigo, novo)
    salvar(dados)
    print(f"Usuário {antigo} agora se chama {novo}. Pontos e histórico foram mantidos.")


def remover_usuarios(dados):
    nome = escolher_usuario(dados)
    if nome is None:
        return
    if input(f"Remover {nome} e todos os remédios? (s/n): ").lower() == "s":
        del dados[nome]
        apagar_usuario(nome)
        salvar(dados)
        print("Usuário removido do sistema com sucesso!")