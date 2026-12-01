import re
from datetime import date, timedelta

from armazenamento import PASTA
from entrada import escolher_usuario
from progresso import historico, doses_agendadas

PERIODOS = (7, 30)  # janelas do relatório, em dias


def calcular_adesao(dias, doses_por_dia, qtd_dias, hoje=None):
    """Adesão nos últimos 'qtd_dias' dias completos (até ontem).

    Só considera dias a partir do primeiro registro do usuário. Dia sem registro
    conta como falha, usando as doses atuais como referência.
    """
    hoje = hoje or date.today()
    resultado = {"dias": 0, "esperadas": 0, "tomadas": 0, "percentual": None, "falhas": []}
    if not dias:
        return resultado
    primeiro = min(date.fromisoformat(d) for d in dias)
    for i in range(1, qtd_dias + 1):
        dia = hoje - timedelta(days=i)
        if dia < primeiro:
            continue
        registro = dias.get(dia.isoformat(), {})
        esperadas = set(registro.get("esperadas", []))
        confirmadas = set(registro.get("confirmadas", []))
        total = len(esperadas) if esperadas else doses_por_dia
        if total == 0:
            continue
        tomadas = len(esperadas & confirmadas)
        resultado["dias"] += 1
        resultado["esperadas"] += total
        resultado["tomadas"] += tomadas
        if tomadas < total:
            resultado["falhas"].append(dia)
    if resultado["esperadas"]:
        resultado["percentual"] = round(100 * resultado["tomadas"] / resultado["esperadas"])
    resultado["falhas"].sort()
    return resultado


def montar_relatorio(nome, dias, doses_por_dia, hoje=None):
    hoje = hoje or date.today()
    linhas = [f"Relatório de adesão - {nome} (gerado em {hoje.strftime('%d/%m/%Y')})", ""]
    for periodo in PERIODOS:
        r = calcular_adesao(dias, doses_por_dia, periodo, hoje)
        if r["percentual"] is None:
            linhas.append(f"Últimos {periodo} dias: sem dados suficientes.")
            continue
        linhas.append(
            f"Últimos {periodo} dias: {r['percentual']}% "
            f"({r['tomadas']} de {r['esperadas']} doses, {r['dias']} dia(s) avaliados)"
        )
        if r["falhas"]:
            datas = ", ".join(d.strftime("%d/%m") for d in r["falhas"])
            linhas.append(f"   Dias com falha: {datas}")
        else:
            linhas.append("   Nenhum dia com falha. 👏")
    linhas += ["", "Obs.: considera dias completos (até ontem) e começa no primeiro registro do usuário."]
    return linhas


def _exportar(nome, linhas):
    nome_seguro = re.sub(r"[^\w-]", "_", nome)
    caminho = PASTA / f"relatorio_{nome_seguro}.txt"
    with open(caminho, "w", encoding="utf-8") as f:
        f.write("\n".join(linhas) + "\n")
    print(f"Relatório salvo em: {caminho}")


def mostrar_relatorio(dados):
    nome = escolher_usuario(dados)
    if nome is None:
        return
    doses_por_dia = len(doses_agendadas(dados[nome]))
    linhas = montar_relatorio(nome, historico(nome), doses_por_dia)
    print()
    for linha in linhas:
        print(linha)
    if input("\nExportar para arquivo .txt? (s/n): ").strip().lower() == "s":
        _exportar(nome, linhas)