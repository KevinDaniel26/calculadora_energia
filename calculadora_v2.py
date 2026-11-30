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
        ("TV Smart", 100, 4),
        ("Geladeira", 63.75, 24),
        ("Microondas", 1250, 0.5),# 30 min/dia
        ("TV Samsung AU7700", 175, 8),
        ("Ventilador", 45, 10),
        ("Modem", 24, 24),
        ("Ar condicionado", 760, 5),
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


# 6. Exibir o ranking de consumo 
def exibir_ranking(lista): # [IA] Correção do erro: adicionado parâmetro 'lista' para receber os aparelhos cadastrados
    ranking = []
    for ap in lista: # [IA] Correção do erro: utilizando a lista de dicionários padrão
        nome = ap["nome"]
        consumo = consumo_mensal_kwh(ap) # [IA] Correção do erro: utilizando a função de consumo mensal padronizada
        ranking.append([nome, consumo])

    for i in range(len(ranking)):
        for j in range(len(ranking) - 1 - i):
            if ranking[j][1] < ranking[j + 1][1]:
                auxiliar = ranking[j]
                ranking[j] = ranking[j + 1]
                ranking[j + 1] = auxiliar

    print("=" * 15 + " RANKING DE CONSUMO " + "=" * 15 + "\n")
    print(f"{'POSIÇÃO':<10} {'APARELHO':<25} {'CONSUMO':>12}")
    print("-" * 50)
    for i in range(len(ranking)):
        nome = ranking[i][0]
        consumo = ranking[i][1]
        print(f"{i + 1}º{'':<8} {nome:<25} {consumo:>9.2f} kWh")


# 7. Alterar horas de utilização
def alterar_horas_utilizacao(dados):
    nome_busca = input("Digite o nome do aparelho que deseja alterar as horas de utilização: ")
    encontrado = False
    for i in range(len(dados)):
        if dados[i]["nome"].lower() == nome_busca.lower():
            encontrado = True
            print(f"Aparelho encontrado: {dados[i]['nome']} - Horas de utilização: {dados[i]['horas']}h")

            # Repete até o usuário digitar um número válido
            while True:
                entrada = input("Digite a nova quantidade de horas de utilização: ").strip()
                try:
                    nova_hora = float(entrada.replace(",", "."))
                except ValueError:
                    print("Erro: digite apenas números (ex.: 2 ou 2.5).")
                    continue

                ok, motivo = validar_aparelho(dados[i]["potencia"], nova_hora)
                if not ok:
                    print(f"Erro: {motivo}")
                    continue

                break  # valor numérico e válido

            dados[i]["horas"] = nova_hora
            print(f"Novo valor de horas de utilização para {dados[i]['nome']}: {dados[i]['horas']}h")
            break
    if not encontrado:
        print("Aparelho não encontrado.")


# 8. Simular economia de energia
def simular_economia(dados):
    if not dados:
        print("Nenhum aparelho cadastrado.")
        return
        
    ranking = []
    for ap in dados: # [IA] Correção do erro: percorrendo a lista de dicionários padrão
        nome = ap["nome"]
        consumo = consumo_mensal_kwh(ap)
        ranking.append([nome, consumo])

    # Encontrar o aparelho de maior consumo
    maior_consumo = ranking[0]
    for i in range(1, len(ranking)):
        if ranking[i][1] > maior_consumo[1]:
            maior_consumo = ranking[i]

    # Encontrar a potência e o tempo do aparelho
    potencia = 0
    for ap in dados:
        if ap["nome"] == maior_consumo[0]:
            potencia = ap["potencia"]
            break

    print("\n===== SIMULAÇÃO DE ECONOMIA DE ENERGIA =====")
    print(f"Aparelho de maior consumo: {maior_consumo[0]}")
    horas_reduzidas = (K % 3) + 1
    
    try:
        reducao = float(input(f"Redução de uso diária (sugestão {horas_reduzidas}h): "))
    except ValueError:
        reducao = horas_reduzidas

    # Calcular economia
    economia_diaria = (potencia * reducao) / 1000
    economia_mensal = economia_diaria * DIAS_MES
    economia_reais = economia_mensal * TARIFA_KWH # [IA] Correção do erro: utilizando a tarifa real da fatura definida no escopo global
    print(f"Economia estimada: R$ {economia_reais:.2f}")


"""MENU PRINCIPAL
Exibe as opções disponíveis no programa."""
def exibir_menu():
    print("\n" + "=" * 45)
    print("     CALCULADORA DA CONTA DE ENERGIA\n")
    print("     1. Cadastrar Aparelhos")
    print("     2. Listar Aparelhos Cadastrados")
    print("     3. Calcular Consumo de Energia")
    print("     4. Estimar valor da conta")
    print("     5. Comparar com a conta real")
    print("     6. Exibir ranking de consumo")
    print("     7. Alterar horas de utilização")
    print("     8. Simular economia de energia")
    print("     0. Sair")
    print("=" * 45)
    return input("Escolha uma opção: ").strip()


# Aguarda o usuário pressionar Enter
def pausar(mensagem="\nPressione Enter para continuar..."): # [IA] Correção do erro: mensagem genérica para evitar confusão em menus
    input(mensagem)


# Controle de fluxo do menu principal
def main():
    meus_aparelhos = aparelhos_iniciais()

    while True:
        opcao = exibir_menu()
       
        if opcao == "1":
            print("Opção 1 selecionada: Cadastrar Aparelhos\n")
            print(f"{'APARELHO':<25} {'POTÊNCIA (W)':<15} {'HORAS/DIA':<10}")
            print("-" * 50)
            for ap in meus_aparelhos: # [IA] Correção do erro: iteração correta na lista de dicionários em vez de chamar a função inicializadora
                print(f"{ap['nome']:<25} {ap['potencia']:<15} {ap['horas']:<10}")
            print('-'*50)
            nome = input("Nome do aparelho: ")
            try:
                potencia = float(input("Potência em Watts (W): "))
                horas = float(input("Horas de uso por dia: "))
                cadastrar_aparelho(meus_aparelhos, nome, potencia, horas) # [IA] Correção do erro: chamada com os argumentos corretos solicitados
            except ValueError:
                print("Erro: Digite valores numéricos válidos para potência e horas.")
            pausar()
            
        elif opcao == "2":
            print("Opção 2 selecionada: Listar Aparelhos Cadastrados")  
            print("-" * 50)
            print(f"{'APARELHO':<25} {'POTÊNCIA (W)':<15} {'HORAS/DIA':<10}")
            print("-" * 50)
            for ap in meus_aparelhos: # [IA] Correção do erro: iteração correta na lista de dicionários em vez de chamar a função inicializadora
                print(f"{ap['nome']:<25} {ap['potencia']:<15} {ap['horas']:<10}")
            pausar()

        elif opcao == "3":
            print("Opção 3 selecionada: Calcular Consumo de Energia")   
            total = consumo_total_kwh(meus_aparelhos) # [IA] Correção do erro: capturando e exibindo o retorno da função
            print(f"Consumo total estimado: {total:.2f} kWh")
            pausar()

        elif opcao == "4":
            print("Opção 4 selecionada: Estimar valor da conta")
            total_kwh = consumo_total_kwh(meus_aparelhos)
            estimativa = valor_conta(total_kwh) # [IA] Correção do erro: calculando o consumo primeiro para passar o valor numérico
            print(f"Valor estimado da conta: R$ {estimativa:.2f}")
            pausar()

        elif opcao == "5":
            print("Opção 5 selecionada: Comparar com a conta real")
            total_kwh = consumo_total_kwh(meus_aparelhos)
            estimativa = valor_conta(total_kwh)
            dif = diferenca_percentual(estimativa, VALOR_REAL_FATURA) # [IA] Correção do erro: passando o valor estimado e o real da fatura
            print(f"Valor Real: R$ {VALOR_REAL_FATURA:.2f} | Valor Estimado: R$ {estimativa:.2f}")
            print(f"Diferença percentual: {dif:.2f}%")
            pausar()

        elif opcao == "6":
            print("Opção 6 selecionada: Exibir ranking de consumo")
            exibir_ranking(meus_aparelhos) # [IA] Correção do erro: passando a lista de aparelhos como parâmetro
            pausar()

        elif opcao == "7":
            print("Opção 7 selecionada: Alterar horas de utilização")
            print("-" * 50)
            print(f"{'APARELHO':<25} {'POTÊNCIA (W)':<15} {'HORAS/DIA':<10}")
            print("-" * 50)
            for ap in meus_aparelhos: # [IA] Correção do erro: iteração correta na lista de dicionários em vez de chamar a função inicializadora
                print(f"{ap['nome']:<25} {ap['potencia']:<15} {ap['horas']:<10}")
            print('-'*50)    
            alterar_horas_utilizacao(meus_aparelhos)
            pausar()

        elif opcao == "8":
            print("Opção 8 selecionada: Simular economia de energia")
            simular_economia(meus_aparelhos)
            pausar()

        elif opcao == "0":
            print("Saindo do programa...")
            break 
        else:
            pausar("\nOpção inválida. Pressione Enter para continuar...")
            
if __name__ == "__main__":
    main()
