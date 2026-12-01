from datetime import date

from armazenamento import carregar, salvar, ARQUIVO_PROGRESSO
from recompensas import (
    calcular_sequencia,
    calcular_desconto,
    calcular_pontos,
    calcular_conquistas,
    maior_sequencia,
    proxima_meta,
)


def id_dose(remedio, horario):
    return f"{remedio}|{horario}"


def doses_agendadas(remedios):
    return sorted({id_dose(r["nome"], h) for r in remedios for h in r["horarios"]})


def historico(usuario):
    return carregar(ARQUIVO_PROGRESSO).get(usuario, {})


def doses_confirmadas(usuario, dia=None):
    dia = dia or date.today()
    return set(historico(usuario).get(dia.isoformat(), {}).get("confirmadas", []))


def registrar_confirmacao(usuario, remedios, remedio, horario, hoje=None):
    """Registra a dose. Devolve True se foi registrada agora, False se já estava confirmada."""
    hoje = hoje or date.today()
    progresso = carregar(ARQUIVO_PROGRESSO)
    dias = progresso.setdefault(usuario, {})
    registro = dias.setdefault(hoje.isoformat(), {"esperadas": [], "confirmadas": []})
    registro["esperadas"] = doses_agendadas(remedios)
    dose = id_dose(remedio, horario)
    nova = dose not in registro["confirmadas"]
    if nova:
        registro["confirmadas"].append(dose)
    salvar(progresso, ARQUIVO_PROGRESSO)
    return nova


def resumo(usuario):
    dias = historico(usuario)
    sequencia = calcular_sequencia(dias)
    return {
        "pontos": calcular_pontos(dias),
        "sequencia": sequencia,
        "maior_sequencia": maior_sequencia(dias),
        "desconto": calcular_desconto(sequencia),
        "proxima_meta": proxima_meta(sequencia),
        "conquistas": calcular_conquistas(dias),
    }


def apagar_usuario(usuario):
    progresso = carregar(ARQUIVO_PROGRESSO)
    if usuario in progresso:
        del progresso[usuario]
        salvar(progresso, ARQUIVO_PROGRESSO)


def renomear_usuario(antigo, novo):
    progresso = carregar(ARQUIVO_PROGRESSO)
    if antigo in progresso:
        progresso[novo] = progresso.pop(antigo)
        salvar(progresso, ARQUIVO_PROGRESSO)


def renomear_remedio(usuario, antigo, novo):
    """Atualiza o nome do remédio no histórico, para o dia de hoje não perder confirmações."""
    progresso = carregar(ARQUIVO_PROGRESSO)
    dias = progresso.get(usuario)
    if not dias:
        return
    prefixo = f"{antigo}|"
    for registro in dias.values():
        for chave in ("esperadas", "confirmadas"):
            registro[chave] = [
                f"{novo}|{d[len(prefixo):]}" if d.startswith(prefixo) else d
                for d in registro.get(chave, [])
            ]
    salvar(progresso, ARQUIVO_PROGRESSO)