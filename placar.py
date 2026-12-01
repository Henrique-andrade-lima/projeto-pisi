from entrada import escolher_usuario
from progresso import resumo


def mostrar_progresso(dados):
    nome = escolher_usuario(dados)
    if nome is None:
        return
    r = resumo(nome)
    conquistadas = sum(1 for _, _, ok in r["conquistas"] if ok)
    print(f"\n🏆 Progresso de {nome}")
    print(f"   Pontos: {r['pontos']}")
    print(f"   Dias seguidos: {r['sequencia']} (melhor: {r['maior_sequencia']})")
    print(f"   Desconto atual: {r['desconto']}%")
    print(f"   Conquistas: {conquistadas}/{len(r['conquistas'])}")
    meta = r["proxima_meta"]
    if meta:
        dias_meta, desconto_meta = meta
        faltam = dias_meta - r["sequencia"]
        print(f"   Próxima meta: {dias_meta} dias ({desconto_meta}% de desconto), faltam {faltam} dia(s)")
    else:
        print("   Você atingiu o desconto máximo! 🎉")


def _mostrar_ranking(dados):
    if not dados:
        print("Nenhum usuário cadastrado.")
        return
    linhas = [(nome, resumo(nome)) for nome in dados]
    linhas.sort(key=lambda x: (x[1]["pontos"], x[1]["sequencia"]), reverse=True)
    medalhas = ["🥇", "🥈", "🥉"]
    print("\n🏅 Ranking (por pontos)")
    for pos, (nome, r) in enumerate(linhas, start=1):
        marca = medalhas[pos - 1] if pos <= 3 else f"{pos}º"
        print(f"   {marca} {nome} - {r['pontos']} pts | "
              f"{r['sequencia']} dia(s) seguidos | {r['desconto']}% de desconto")


def _mostrar_conquistas(dados):
    nome = escolher_usuario(dados)
    if nome is None:
        return
    conquistas = resumo(nome)["conquistas"]
    ganhas = sum(1 for _, _, ok in conquistas if ok)
    print(f"\n🎖️  Conquistas de {nome} ({ganhas}/{len(conquistas)})")
    for titulo, descricao, ok in conquistas:
        print(f"   {'✅' if ok else '🔒'} {titulo}: {descricao}")


def conquistas_e_ranking(dados):
    while True:
        print("\n=== Conquistas e Ranking ===")
        print("1- Ranking dos usuários")
        print("2- Conquistas de um usuário")
        print("0- Voltar")
        escolha = input("Escolha: ").strip()
        if escolha == "1":
            _mostrar_ranking(dados)
        elif escolha == "2":
            _mostrar_conquistas(dados)
        elif escolha == "0":
            break
        else:
            print("Opção inválida. Escolha entre 0 e 2.")