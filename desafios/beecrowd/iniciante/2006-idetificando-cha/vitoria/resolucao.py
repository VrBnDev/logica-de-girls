# Entradas de dados

tipo_cha = int(input(""))
respostas_competidores = list(map(int, input().split())) # é necessário converter a lista para inteiro antes de realizar a comparação;
contador = 0

# Resolução

for item in respostas_competidores:
    if item == tipo_cha:
        contador+=1

print(contador)

# Tempo na plataforma: 0.029s