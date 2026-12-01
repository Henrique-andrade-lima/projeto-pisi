from datetime import datetime, time, timedelta

from entrada import escolher_usuario
from progresso import registrar_confirmacao, doses_confirmadas, id_dose
from recompensas import PONTOS_POR_DOSE
from estoque import descontar_dose

TOLERANCIA_MIN = 30  # pode confirmar até 30 min antes do horário da dose


def _horario_da_dose(agora, horario):
    return datetime.combine(agora.date(), time.fromisoformat(horario))


def _doses_do_dia(remedios):
    doses = [(h, r) for r in remedios for h in r["horarios"]]
    doses.sort(key=lambda d: (d[0], d[1]["nome"].casefold()))
    return doses


def doses_pendentes(dados, agora=None):
    """Doses de hoje cujo horário já passou e que ainda não foram confirmadas."""
    agora = agora or datetime.now()
    pendentes = []
    for usuario, remedios in dados.items():
        confirmadas = doses_confirmadas(usuario, agora.date())
        for h, r in _doses_do_dia(remedios):
            if _horario_da_dose(agora, h) <= agora and id_dose(r["nome"], h) not in confirmadas:
                pendentes.append((usuario, r["nome"], h))
    return pendentes


def mostrar_pendencias(dados):
    pendentes = doses_pendentes(dados)
    if not pendentes:
        return
    print(f"\n⚠️  {len(pendentes)} dose(s) de hoje sem confirmação "
          "(use 'Confirmar dose manualmente'):")
    for usuario, remedio, horario in pendentes[:5]:
        print(f"   - {usuario}: {remedio} ({horario})")
    if len(pendentes) > 5:
        print(f"   ... e mais {len(pendentes) - 5}.")


def confirmar_dose_manual(dados):
    nome = escolher_usuario(dados)
    if nome is None:
        return
    remedios = dados[nome]
    doses = _doses_do_dia(remedios)
    if not doses:
        print("Esse usuário não tem remédios cadastrados.")
        return
    while True:
        agora = datetime.now()
        confirmadas = doses_confirmadas(nome, agora.date())
        print(f"\nDoses de hoje de {nome}:")
        for i, (h, r) in enumerate(doses, start=1):
            marca = "✅" if id_dose(r["nome"], h) in confirmadas else "⬜"
            print(f"  {i}- {marca} {r['nome']} às {h}")
        escolha = input("Número da dose que você tomou (Enter para voltar): ").strip()
        if not escolha:
            break
        if not (escolha.isascii() and escolha.isdigit() and 1 <= int(escolha) <= len(doses)):
            print("Opção inválida.")
            continue
        h, r = doses[int(escolha) - 1]
        if id_dose(r["nome"], h) in confirmadas:
            print("Essa dose já foi confirmada.")
            continue
        if agora < _horario_da_dose(agora, h) - timedelta(minutes=TOLERANCIA_MIN):
            print(f"Ainda é cedo: essa dose é às {h}.")
            continue
        if registrar_confirmacao(nome, remedios, r["nome"], h, agora.date()):
            print(f"✅ Confirmado! +{PONTOS_POR_DOSE} pontos")
            aviso = descontar_dose(dados, r)
            if aviso:
                print(aviso)