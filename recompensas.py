from datetime import date, timedelta

PONTOS_POR_DOSE = 10

# (dias seguidos mínimos, desconto em %), do maior para o menor
FAIXAS_DESCONTO = [
    (50, 30),
    (30, 15),
    (20, 10),
    (10, 5),
]

# (nome, descrição, tipo, mínimo). Tipos: "doses", "pontos", "sequencia"
CONQUISTAS = [
    ("Primeira dose", "Confirme sua primeira dose", "doses", 1),
    ("100 pontos", "Chegue a 100 pontos", "pontos", 100),
    ("500 pontos", "Chegue a 500 pontos", "pontos", 500),
    ("3 dias seguidos", "Complete 3 dias seguidos", "sequencia", 3),
    ("7 dias seguidos", "Complete 7 dias seguidos", "sequencia", 7),
    ("10 dias seguidos", "Complete 10 dias seguidos (primeiro desconto)", "sequencia", 10),
    ("30 dias seguidos", "Complete 30 dias seguidos", "sequencia", 30),
    ("50 dias seguidos", "Complete 50 dias seguidos (desconto máximo)", "sequencia", 50),
]


def dia_completo(registro):
    esperadas = set(registro.get("esperadas", []))
    confirmadas = set(registro.get("confirmadas", []))
    return bool(esperadas) and esperadas <= confirmadas


def calcular_sequencia(dias, hoje=None):
    hoje = hoje or date.today()
    dia = hoje
    # Se hoje ainda não está completo, a contagem parte de ontem
    if not dia_completo(dias.get(dia.isoformat(), {})):
        dia -= timedelta(days=1)
    sequencia = 0
    while dia_completo(dias.get(dia.isoformat(), {})):
        sequencia += 1
        dia -= timedelta(days=1)
    return sequencia


def maior_sequencia(dias):
    """Maior sequência de dias completos já alcançada em todo o histórico."""
    datas = sorted(date.fromisoformat(d) for d, reg in dias.items() if dia_completo(reg))
    maior = atual = 0
    anterior = None
    for d in datas:
        if anterior is not None and d - anterior == timedelta(days=1):
            atual += 1
        else:
            atual = 1
        maior = max(maior, atual)
        anterior = d
    return maior


def calcular_desconto(sequencia):
    for minimo, desconto in FAIXAS_DESCONTO:
        if sequencia >= minimo:
            return desconto
    return 0


def proxima_meta(sequencia):
    for minimo, desconto in reversed(FAIXAS_DESCONTO):
        if sequencia < minimo:
            return minimo, desconto
    return None


def calcular_doses(dias):
    return sum(len(r.get("confirmadas", [])) for r in dias.values())


def calcular_pontos(dias):
    return calcular_doses(dias) * PONTOS_POR_DOSE


def calcular_conquistas(dias):
    """Devolve [(nome, descrição, conquistada?)]. Conquistas não se perdem."""
    valores = {
        "doses": calcular_doses(dias),
        "pontos": calcular_pontos(dias),
        "sequencia": maior_sequencia(dias),
    }
    return [(nome, desc, valores[tipo] >= minimo) for nome, desc, tipo, minimo in CONQUISTAS]