# Entradas

total_itens = int(input())
inventario = {'arco': 0, 'escudo': 0, 'espada': 0, 'pocao': 0}

# Resolução 

for i in range(0, total_itens):
    entrada = str(input())
    if entrada == 'arco':
        inventario['arco']+=1
    elif entrada == 'escudo':
        inventario['escudo']+=1
    elif entrada == 'espada':
        inventario['espada']+=1
    else:
        inventario['pocao']+=1

for chave, valor in inventario.items():
    print(f'{chave} {valor}')
    
# Tempo na plataforma: 0.000s
# Tamanho: 488 Bytes