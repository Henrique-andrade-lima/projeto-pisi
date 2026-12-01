from armazenamento import salvar
from entrada import escolher_usuario, escolher_remedio, ler_inteiro

DIAS_ALERTA = 3  # avisa quando o estoque dura este número de dias ou menos


def dias_restantes(remedio):
    estoque = remedio.get("estoque")
    doses_por_dia = len(remedio.get("horarios", []))
    if estoque is None or doses_por_dia == 0:
        return None
    return estoque // doses_por_dia


def mensagem_alerta(remedio):
    """Texto de alerta se o estoque está acabando; senão, None."""
    estoque = remedio.get("estoque")
    if estoque is None:
        return None
    if estoque == 0:
        return f"⚠️  {remedio['nome']}: o estoque acabou! Hora de repor."
    dias = dias_restantes(remedio)
    if dias is not None and dias <= DIAS_ALERTA:
        duracao = "menos de 1 dia" if dias == 0 else f"cerca de {dias} dia(s)"
        return f"⚠️  {remedio['nome']}: restam {estoque} dose(s), o suficiente para {duracao}."
    return None


def descontar_dose(dados, remedio):
    """Tira 1 dose do estoque (se for controlado) e devolve o aviso, se houver."""
    estoque = remedio.get("estoque")
    if estoque is None:
        return None
    remedio["estoque"] = max(0, estoque - 1)
    salvar(dados)
    return mensagem_alerta(remedio)


def _ver_estoque(dados):
    achou = False
    for usuario, remedios in dados.items():
        if not remedios:
            continue
        print(f"\n👤 {usuario}")
        for r in remedios:
            achou = True
            estoque = r.get("estoque")
            if estoque is None:
                linha = "estoque não controlado"
            else:
                dias = dias_restantes(r)
                linha = f"{estoque} dose(s)"
                if dias is not None:
                    linha += f" (dura ~{dias} dia(s))"
            alerta = " ⚠️" if mensagem_alerta(r) else ""
            print(f"   💊 {r['nome']}: {linha}{alerta}")
    if not achou:
        print("Nenhum remédio cadastrado.")


def _atualizar_estoque(dados):
    nome = escolher_usuario(dados)
    if nome is None:
        return
    r = escolher_remedio(dados[nome])
    if r is None:
        return
    atual = r.get("estoque")
    print(f"Estoque atual de {r['nome']}: {'não controlado' if atual is None else f'{atual} dose(s)'}")
    print("1- Adicionar doses (comprei mais)")
    print("2- Definir quantidade exata")
    opcao = input("Escolha: ").strip()
    if opcao == "1":
        r["estoque"] = (atual or 0) + ler_inteiro("Quantas doses adicionar? ", minimo=1)
    elif opcao == "2":
        r["estoque"] = ler_inteiro("Quantidade total em estoque: ")
    else:
        print("Opção inválida.")
        return
    salvar(dados)
    print(f"Estoque de {r['nome']} agora: {r['estoque']} dose(s).")


def gerenciar_estoque(dados):
    while True:
        print("\n=== Controle de Estoque ===")
        print("1- Ver estoque")
        print("2- Adicionar ou definir estoque de um remédio")
        print("0- Voltar")
        escolha = input("Escolha: ").strip()
        if escolha == "1":
            _ver_estoque(dados)
        elif escolha == "2":
            _atualizar_estoque(dados)
        elif escolha == "0":
            break
        else:
            print("Opção inválida. Escolha entre 0 e 2.")