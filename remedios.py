from armazenamento import salvar
from entrada import (
    ler_texto,
    ler_horarios,
    ler_inteiro_opcional,
    escolher_usuario,
    escolher_remedio,
)
from progresso import renomear_remedio


def adicionar_remedios(dados):
    nome_usuario = escolher_usuario(dados)
    if nome_usuario is None:
        return
    remedio = {
        "nome": ler_texto("Nome do remédio: "),
        "dosagem": input("Dosagem (ex: 100 mg): ").strip(),
        "tratamento": input("Qual problema está sendo tratado: ").strip(),
        "horarios": ler_horarios(),
        "estoque": ler_inteiro_opcional("Doses em estoque (Enter para não controlar): "),
    }
    dados[nome_usuario].append(remedio)
    salvar(dados)
    print(f"Remédio {remedio['nome']} adicionado para {nome_usuario}.")


def _editar_campo(rotulo, atual):
    """Enter mantém; '-' limpa; qualquer outro texto substitui."""
    novo = input(f"{rotulo} [{atual or 'vazio'}]: ").strip()
    if not novo:
        return atual
    return "" if novo == "-" else novo


def editar_remedio(dados):
    nome_usuario = escolher_usuario(dados)
    if nome_usuario is None:
        return
    r = escolher_remedio(dados[nome_usuario])
    if r is None:
        return
    print("Enter mantém o valor atual (digite - para limpar dosagem ou tratamento).")
    nome_antigo = r["nome"]
    novo_nome = input(f"Nome [{r['nome']}]: ").strip()
    if novo_nome:
        r["nome"] = novo_nome
    r["dosagem"] = _editar_campo("Dosagem", r.get("dosagem", ""))
    r["tratamento"] = _editar_campo("Tratamento", r.get("tratamento", ""))
    r["horarios"] = ler_horarios(atual=r["horarios"])
    salvar(dados)
    if r["nome"] != nome_antigo:
        renomear_remedio(nome_usuario, nome_antigo, r["nome"])
    print(f"Remédio {r['nome']} atualizado.")


def remover_remedio(dados):
    nome_usuario = escolher_usuario(dados)
    if nome_usuario is None:
        return
    remedios = dados[nome_usuario]
    if not remedios:
        print("Esse usuário não tem remédios.")
        return
    for i, r in enumerate(remedios, start=1):
        print(f"  {i}- {r['nome']}")
    escolha = input("Número do remédio a remover: ").strip()
    if escolha.isascii() and escolha.isdigit() and 1 <= int(escolha) <= len(remedios):
        removido = remedios.pop(int(escolha) - 1)
        salvar(dados)
        print(f"{removido['nome']} removido.")
    else:
        print("Opção inválida.")


def listar(dados):
    if not dados:
        print("Nada cadastrado ainda.")
        return
    for nome, remedios in dados.items():
        print(f"\n👤 {nome}")
        if not remedios:
            print("   (sem remédios)")
        for r in remedios:
            print(f"   💊 {r['nome']} - {r['dosagem'] or 'sem dosagem'}")
            print(f"      Tratamento: {r['tratamento'] or 'não informado'}")
            print(f"      Horários: {', '.join(r['horarios'])}")
            estoque = r.get("estoque")
            if estoque is not None:
                print(f"      Estoque: {estoque} dose(s)")