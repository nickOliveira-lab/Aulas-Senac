#Dicionário['chave'] = 'valor'  - Metodo de adicionar uma nova chave e valor dentro de um dicionário
#Dicionário['chave'] = valor  - Se uma chave ja existe no dicionário, seu valor é atualizado
#del Dicionário['chave'] # Deleta uma chave (logicamente seu seu valor) do dicionário
#for fruta, cor in frutasCores.items(): - .Items() percorre todos os itens. O fruta e cor, representam respectivamente as chaves e os valores
#Dicionário.values() percorre os valores
#Dicionários.keys() percorre as chaves
#Dicionário.items() percorre ambos


# Set

'''frutas = {'maçã', 'banana', 'laranja', 'maçã'}
print(frutas)
frutas.add('morango') # Adiciona algo ao set
print(frutas)
frutas.remove('banana') # Remove um item do set
print(frutas)
frutas.clear() # Limpa todo o set
print(frutas)'''

# Dicionario simples
'''pessoa = {
    'nome':'Alice',
    'idade':30,
    'cidade': 'São paulo'
}

print(pessoa['nome'])
print(pessoa['idade'])
print(pessoa['cidade'])

print(f'A {pessoa["nome"]} tem {pessoa["idade"]} anos')

pessoa['profissão'] = 'Engenheira' #Metodo de adicionar uma nova chave e valor dentro de um dicionário
pessoa['idade'] = 31 #Se uma chave ja existe no dicionário, seu valor é atualizado

del pessoa['cidade'] # Deleta uma chave (logicamente seu seu valor) do dicionário

print(pessoa)'''
# Dicionário aninhado
'''empresa = {
    'nome':'Tech Solutions',
    'funcionários': [
        {'nome': 'Alice', 'cargo': 'Engenheira'},
        {'nome': 'Bob', 'cargo': 'Designer'}
    ]
}
print(empresa['funcionários'][0]['nome'])
print(empresa['funcionários'][1]['cargo'])'''

#Percorrendo o dicionário

'''frutasCores = {
    'maçã': 'vermelha',
    'banana': 'amarela',
    'laranja': 'laranja'
}
for fruta, cor in frutasCores.items():#.Items() percorre todos os itens. O fruta e cor, representam respectivamente as chaves e os valores
    print(f' A {fruta} é {cor}.')'''

# busca em dicionário

'''pessoas = {
    'nome' : 'Ana',
    'sexo' : 'F',
    'idade': 22
}

for valor in pessoas.values(): # Dicionário.values() percorre os valores
    print(valor)

for chave in pessoas.keys(): # Dicionarios.keys() percorre as chaves
    print(chave)

for chave, valor in pessoas.items(): # Dicionário.items() percorre ambos
    print(f'{chave}:{valor}')'''


# Get

'''frutasCores = {
    'maçã': 'vermelha',
    'banana': 'amarela',
    'laranja': 'laranja'
}

corMaca = frutasCores.get('maçã') #Cria uma função e atribui a ela o valor da  chave em questão
print(f'Cor da Maçã: {corMaca}')

corAbacaxi = frutasCores.get('abacaxi') # Se a chave não existe, Ele apenas irá Exibir None
print(f'Cor do Abacaxi: {corAbacaxi}')

corUva = frutasCores.get('uva', 'Desconhecida') # Caso a chave não exista, você aina assim pode definir uma mensagem
print(f'Cor da Uva: {corUva}')'''

#Modificando, Adicionando, Removendo

'''frutasCores = {
    'maçã': 'vermelha',
    'banana': 'amarela',
    'laranja': 'laranja'
}

frutasCores['banana'] = 'verde' # Se uma chave ja existe no dicionário, seu valor é atualizado

frutasCores['morango'] = 'vermelho' #  Metodo de adicionar uma nova chave e valor dentro de um dicionário

print(frutasCores)

corLaranja = frutasCores.pop('laranja')
print(corLaranja)

del frutasCores['maçã']

print(frutasCores)'''
#Verificação em dicionário

'''emailsShopping = {
    'recife' : 'shoppingrecife@gmail.com',
    'tacaruna' : 'tacaruna@gmail.com',
    'guararapes': 'guararapes@gmail.com'
}
if 'tacaruna' in emailsShopping:
    print('Tem sim')
else:
    print('Tem não')

if 'tacaruna@gmail.com' in emailsShopping.values():
    print('O email está presente no dicionário.')'''

#Exercicio 1

'''produtos = {
    'arroz': 8.50,
    'feijão': 12.50,
    'salsicha': 1.50 
}

produto = input('Digite o nome do produto: ').lower()

if produto in produtos:
    print(f'Preço: R$ {produtos[produto]}')
else:
    print('produto não encontrado')'''

# Exercicio 2

'''clientes = {
    'Maria': 5000,
    'João' : 3200,
    'Ana' : 7500
}

cliente = input('Digite o nome do cliente: ').capitalize()

if cliente not in clientes:
    print('Cliente não encontrado!')
else:
    saldo = int(input('Digite o novo saldo: '))

    clientes[cliente] = saldo
    print('Saldo atualizado')
    print(clientes)'''

#Exercicio 3

'''alunos = {}

for i in range(3):
    nome = input('Digite o nome do aluno: ')
    nota = (input('Digite a nota do aluno: '))

    alunos[nome] = nota

for nome1, nota1 in alunos.items():
    print(f'Nome: {nome1}\nNota: {nota1}')'''


# Exercicio 4

n1 = int(input('Digite o primeiro numero: '))
n2 = int(input('Digite o segundo numero: '))

if n1>n2:
    print(f'O maior numero é {n1}')
else:
    print(f'O maior numero é {n2}')

print(f'''Soma: {n1 + n2}
Subtração: {n1 - n2}
Multiplicação: {n1 * n2}''')

if n1 == 0 or n2 == 0:
    print('Divisão por zero não permitida')
else:
    print(f'Divisão: {n1/n2}')