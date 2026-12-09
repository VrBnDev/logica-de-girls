# Entradas de dados

tipo_cha = int(input(""))
respostas_competidores = list(map(int, input().split())) # é necessário converter a lista para inteiro antes de realizar a comparação;
contador = 0

# map() => aplicar uma função a todos os itens de uma sequência, gerando outra lista contendo os resultados.
# No caso dessa resolução, cada valor da entrada será convertido para inteiro

# Resolução

for item in respostas_competidores:
    if item == tipo_cha:
        contador+=1

print(contador)

# Tempo na plataforma: 0.029s
# Tamanho: 324 Bytes