import re

HORA_REGEX = re.compile(r"^([01]\d|2[0-3]):[0-5]\d$")


def _eh_numero(texto):
    return texto.isascii() and texto.isdigit()


def ler_texto(pergunta):
    while True:
        texto = input(pergunta).strip()
        if texto:
            return texto
        print("Não pode ficar vazio.")


def ler_horarios(atual=None):
    #Lê horários HH:MM. Se 'atual' for passado, Enter em branco mantém os atuais.
    while True:
        dica = f" [Enter para manter: {', '.join(atual)}]" if atual else ""
        entrada = input(f"Horários separados por vírgula (ex: 08:00, 14:00, 22:00){dica}: ")
        if not entrada.strip() and atual:
            return list(atual)
        horarios = sorted({h.strip() for h in entrada.split(",") if h.strip()})
        invalidos = [h for h in horarios if not HORA_REGEX.match(h)]
        if horarios and not invalidos:
            return horarios
        print("Horário inválido. Use o formato HH:MM, como 08:00.")


def ler_inteiro(pergunta, minimo=0):
    while True:
        texto = input(pergunta).strip()
        if _eh_numero(texto) and int(texto) >= minimo:
            return int(texto)
        print(f"Digite um número inteiro a partir de {minimo}.")


def ler_inteiro_opcional(pergunta):
    #Devolve um inteiro, ou None se a pessoa deixar em branco.
    while True:
        texto = input(pergunta).strip()
        if not texto:
            return None
        if _eh_numero(texto):
            return int(texto)
        print("Digite um número inteiro ou deixe em branco.")


def escolher_usuario(dados):
    if not dados:
        print("Nenhum usuário cadastrado.")
        return None
    nomes = list(dados)
    for i, nome in enumerate(nomes, start=1):
        print(f"  {i}- {nome}")
    escolha = input("Escolha o número do usuário: ").strip()
    if _eh_numero(escolha) and 1 <= int(escolha) <= len(nomes):
        return nomes[int(escolha) - 1]
    print("Opção inválida.")
    return None


def escolher_remedio(remedios):
    #Lista os remédios e devolve o dicionário do escolhido (ou None).
    if not remedios:
        print("Esse usuário não tem remédios.")
        return None
    for i, r in enumerate(remedios, start=1):
        print(f"  {i}- {r['nome']} ({', '.join(r['horarios'])})")
    escolha = input("Número do remédio: ").strip()
    if _eh_numero(escolha) and 1 <= int(escolha) <= len(remedios):
        return remedios[int(escolha) - 1]
    print("Opção inválida.")
    return None