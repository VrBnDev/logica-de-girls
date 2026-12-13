# Técnica Soma de Prefixos (Prefix Sum)
# É melhor somar todos os pacotes uma vez, do que somar toda vez que for responder uma pergunta.
# Com testes pequenos o processamento é de boa mas quando cresce é muito mais demorado. 

# Entradas

pct_montado, perguntas = map(int, input().split())
lista_pacotes = list(map(int, input().split()))

# Auxiliares

lista_soma_acumulada = [0]
resultado = []

# Resolução do Desafio

for pacote in lista_pacotes:
    lista_soma_acumulada.append(lista_soma_acumulada[-1]+pacote)

for pergunta in range(perguntas):
    inicio_intervalo, final_intervalo = map(int, input().split())
    calculo = lista_soma_acumulada[final_intervalo]- lista_soma_acumulada[inicio_intervalo - 1]
    resultado.append(calculo)
    calculo=0

for res in resultado:
    print(res)