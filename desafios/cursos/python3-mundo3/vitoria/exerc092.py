# Aula de Dicionários
# Exercício Python 092: Crie um programa que leia nome, ano de nascimento e carteira de trabalho e cadastre-o (com idade) em um dicionário. 
# Se por acaso a CTPS for diferente de ZERO, o dicionário receberá também o ano de contratação e o salário. 
# Calcule e acrescente, além da idade, com quantos anos a pessoa vai se aposentar."""

from datetime import datetime

funcionario = {}
ano_atual = datetime.now().year

funcionario['nome'] = input('Nome do funcionário: ')
nascimento = int(input('Ano de nascimento: '))
funcionario['idade'] = ano_atual - nascimento
funcionario['cpts'] = int(input('Nº da CTPS (0 se não tiver): '))

if funcionario['cpts'] != 0:
    funcionario['ano_contratacao'] = int(input('Ano de Contratação: '))
    funcionario['salario'] = float(input("Salário: R$ "))
    funcionario['aposentadoria'] = funcionario['idade'] + (funcionario['ano_contratacao'] + 35 - ano_atual)


print("-="*20)

for campo, valor in funcionario.items():
    print(f"- No campo {campo} tem o valor {valor}")
    