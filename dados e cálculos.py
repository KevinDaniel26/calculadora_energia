# DADOS DA FATURA E DO GRUPO
K = 32                          # numero K do grupo
CONSUMO_REAL_KWH = 360.0        # kWh consumidos na fatura
VALOR_REAL_FATURA = 567.08      # R$ total da fatura
TARIFA_KWH = 1.5752             # R$/kWh da fatura
DIAS_MES = 30


# 1. CADASTRO DOS APARELHOS (lista de dicionarios)

def criar_aparelho(nome, potencia_w, horas_dia):
    #Dicionário
    return {"nome": nome, "potencia": potencia_w, "horas": horas_dia}


def validar_aparelho(potencia_w, horas_dia):
    #Retorna (True) se valido, senao (False, motivo).
    if potencia_w <= 0:
        return False, "A potencia deve ser maior que 0 W."
    if horas_dia <= 0:
        return False, "As horas por dia devem ser maiores que 0."
    if horas_dia > 24:
        return False, "Um dia tem no maximo 24 horas."
    return True, ""


def cadastrar_aparelho(lista, nome, potencia_w, horas_dia):
    #Valida e adiciona o aparelho na lista. Retorna True/False.
    ok, motivo = validar_aparelho(potencia_w, horas_dia)
    if not ok:
        print(f"  Entrada invalida para '{nome}': {motivo}")
        return False
    lista.append(criar_aparelho(nome, potencia_w, horas_dia))
    return True


def aparelhos_iniciais():
    #Aparelhos reais levantados na casa.
    lista = []
    dados = [
        ("Estabilizador", 440, 8),
        ("TV Smart", 100, 3),
        ("Geladeira", 150, 24),
        ("Microondas", 1250, 0.5),# 30 min/dia
        ("TV Samsung AU7700", 175, 8),
        ("Ventilador", 50, 10),
        ("Modem", 24, 24),
        ("Ar condicionado", 2000, 5),
        ("Carregador Motorola", 125, 1.5),# 1h30/dia
        ("Notebook Lenovo", 170, 1),
    ]
    for nome, pot, horas in dados:
        cadastrar_aparelho(lista, nome, pot, horas)
    return lista


# 2 e 3. CALCULOS

def consumo_mensal_kwh(aparelho):
    #potencia x horas x 30 / 1000.
    return aparelho["potencia"] * aparelho["horas"] * DIAS_MES / 1000


def consumo_total_kwh(lista):
    total = 0.0
    for ap in lista:
        total += consumo_mensal_kwh(ap)
    return total


def valor_conta(consumo_kwh):
    #Valor estimado da conta = consumo x tarifa da fatura.
    return consumo_kwh * TARIFA_KWH

# 4. COMPARACAO COM A FATURA

def diferenca_percentual(estimado, real):
    #((estimado - real) / real) * 100
    if real == 0:
        return 0.0
    return (estimado - real) / real * 100
