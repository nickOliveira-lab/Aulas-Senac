#lista = []
#lista.append('algo') Adiciona algo a lista
#lista[1] = 'algo' - Substitui o indice indicado
#lista.insert(1, algo) - adiciona algo ao indice indicado pelo numero
#frutas.remove('laranja') - Remove o item indicado da lista
#del frutas[0] - Remove o item do indice indicado
#lista.extend(lista2) - Anexa os elementos da lista entre parentezes à primeira lista
#{checagem in lista}')  - Verifica se o nome digitato está na lista e retorna True ou False
#list() tranforma variável indicada em lista
#tuple() transforma variável indicada em tupla
#min(tuplaNumeros) - Encontra o menor numero
#max(tuplaNumeros) - Encontra o maior numero


'''frutas = ['maçã', 'banana', 'morango', 'laranja']

frutas[1] = 'uva' # Substitui o indice indicado pelo valor que está sendo atribuído
frutas.append('morango') # Adiciona algo a lista
frutas.insert(1, 'pera') # Adiciona algo ao indice indicado pelo numero
frutas.remove('laranja') # Remove o item indicado da lista

print(frutas)

del frutas[0] # Remove o item do indice indicado

print(frutas)
print(len(frutas))'''

'''lista = ['Maria', 12]
lista2 = ['Paulo', 25]
lista.extend(lista2) #Anexa os elementos da lista entre parentezes à primeira lista

print(lista)'''
#Exemplo 2
'''lista = ['Maria', 12]

print(lista.pop(1)) # pop 

print(lista)'''
#Exemplo 3
'''lista = []

for indice in range(2): #vai executar o seguinte codigo duas vezes
    nome= input('informe seu nome: ')
    lista.append(nome) #Adiciona o valor da variável à lista vazia'''

#exercio 1

'''lista = []

for indice in range(2):
    nome = input('Nome: ')
    idade = int(input('Idade: '))
    prof = input('Prof: ')
    lista.append([nome, idade, prof]) # Adiciona os valores das variáveis à lista

print(lista)'''

#Exercicio 2

'''lista = []

for indice in range(2):
    nome = input('Nome: ')
    lista.append(nome)

checagem = input('Qual Nome deseja consultar: ')

print(f'o nome {checagem} faz parte da lista? {checagem in lista}') #Verifica se o nome digitato está na lista'''

#Exemplo 4

'''tupla = ('Maria', 12, 1.56, True)

lista = list(tupla) # Transformou a tupla "tupla"(nome da variavel), em uma lista chamada "lista"(nome da variável)
lista.append('novo valor') # Adicionou um valor a lista
tupla = tuple(lista) # Transforma a lista 'lista' novamente em uma tupla chamada "tupla"

print(tupla)'''
# Exemplo 5

'''minhaTupla = (10,20,30,40,50)

print(minhaTupla[1;4]) # Acessa os elementos de indice 1 ao 3 (20,30,40 são os elementos nesses indices na tupla)'''

#Exemplo 6

'''tuplaNumeros = (4,10,-2,5,9)

maiorNumero = max(tuplaNumeros) # Encontra o maior numero
menorNumero = min(tuplaNumeros) # Encontra o menor numero

print(f'Maior numero: {maiorNumero}, Menos numero: {menorNumero}')'''

#Ecercicio 3

'''lista = []
listaPar = []
listaImpar = []

for coluna in range(1,11): # Define o tamanho
    numeros = int(input(f'Digite o {coluna}º numero: '))
    lista.append(numeros)

for pares in lista:
    if pares %2 ==0:
        listaPar.append(pares)
    else:
        listaImpar.append(pares)

print(lista)
print(listaPar)
print(listaImpar)'''

#Exercicio 4

'''frutas = ['banana', 'laranja', 'maçã', 'morango', 'graviola']
print(frutas[3])'''

# Exercicio 5

lista = []
tupla = ()

for indice in range(4):
    numeros = int(input('Informe o numero: '))
    lista.append(numeros)

tupla = tuple(lista)

print(lista)
print(tupla)
