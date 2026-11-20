#6 Exibir o ranking de consumo 
dados = [
    ("Estabilizador", 440, 8),
    ("TV Smart", 100, 3),
    ("Geladeira", 150, 24),
    ("Microondas", 1250, 0.5),
    ("TV Samsung AU7700", 175, 8),
    ("Ventilador", 50, 10),
    ("Modem", 24, 24),
    ("Ar condicionado", 2000, 5),
    ("Carregador Motorola", 125, 1.5),
    ("Notebook Lenovo", 170, 1),
]

ranking = []
for i in range(len(dados)):
    nome, potencia, tempo = dados[i]
    consumo = (potencia * tempo) / 1000
    ranking.append([nome, consumo])

for i in range(len(ranking)):
    for j in range(len(ranking) - 1 - i):
        if ranking[j][1] < ranking[j + 1][1]:
            auxiliar = ranking[j]
            ranking[j] = ranking[j + 1]
            ranking[j + 1] = auxiliar

print("=" *15 + " RANKING DE CONSUMO " + "="*15 +"\n")
print(f"{'POSIÇÃO':<10} {'APARELHO':<25} {'CONSUMO':>12}")
print("-" * 50)
for i in range(len(ranking)):
    nome = ranking[i][0]
    consumo = ranking[i][1]
    print(f"{i + 1}º{'':<8} {nome:<25} {consumo:>9.2f} kWh")

#7 Alterar horas de utilização
nome_busca = input("Digite o nome do aparelho que deseja alterar as horas de utilização: ")
for i in range(len(dados)):
    if dados[i][0] == nome_busca:
        print(f"Aparelho encontrado: {dados[i][0]} - Horas de utilização: {dados[i][2]}h")
        nova_hora = float(input("Digite a nova quantidade de horas de utilização: "))
        dados[i] = (dados[i][0], dados[i][1], nova_hora)
        print(f"Novo valor de horas de utilização para {dados[i][0]}: {dados[i][2]}h")

# 8 Simular economia de energia

ranking = []

for i in range(len(dados)):
    nome, potencia, tempo = dados[i]
    consumo = (potencia * tempo) / 1000
    ranking.append([nome, consumo])

# Encontrar o aparelho de maior consumo
maior_consumo = ranking[0]

for i in range(1, len(ranking)):
    if ranking[i][1] > maior_consumo[1]:
        maior_consumo = ranking[i]

# Encontrar a potência e o tempo do aparelho
for i in range(len(dados)):
    if dados[i][0] == maior_consumo[0]:
        potencia = dados[i][1]
        tempo = dados[i][2]

print("\n===== SIMULAÇÃO DE ECONOMIA DE ENERGIA =====")
print(f"Aparelho de maior consumo: {maior_consumo[0]}")
K = 32
horas_reduzidas = (K % 3) + 1

print(f"Redução de uso: {horas_reduzidas}")

# Calcular economia
economia_diaria = (potencia * horas_reduzidas) / 1000
economia_mensal = economia_diaria * 30
tarifa = float(input("Digite o valor do kWh em R$: "))
economia_reais = economia_mensal * tarifa
print(f"Economia estimada: R$ {economia_reais:.2f}")
