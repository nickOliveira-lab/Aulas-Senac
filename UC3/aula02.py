# Função 
'''def somaNumeros():
    num1 = float(input('Primeiro numero: '))
    num2 = float(input('Segundo numero: '))
    soma = num1 + num2
    print(f'Soma: {soma}')

somaNumeros()'''
#Função com retorno de dados

'''def recebeNum(numero1, numero2):#Criando a função e definindo parametros
    soma = numero1 + numero2
    return soma #palavra reservada para ...

num1 = int(input('Digite n1: '))
num2 = int(input('Digite n2: '))
print(recebeNum(num1,num2))'''

#Palavra reservada Pass
# Caso queira definir uma função sem dados...

'''def funcaoVazia():
    ...
    pass'''

#Função com apenas uma linha

'''def soma(n1,n2): return n1+n2
def subtracao(n1,n2): return n1-n2
valor1 = int(input('num1: '))
valor2 = int(input('num2: '))
print(soma(valor1,valor2))
print(subtracao(valor1,valor2))'''

#Função enumerate()

'''lista = ['ana', 'maria', 'jose']

for palavra in enumerate(lista):
    print(lista)

lista = ['ana', 'maria', 'jose']

for indice, palavra in enumerate(lista):
    print(indice, lista)'''

#Função global - São variáveis universais que podem ser usadas em todas as funções / OBS: O valor só será atualuzadi casi chame a funcção que modi
#ficou a variável global

# Numeros Aleatórios
#A vantagem dos numero aleatórios são enormes, principalmente em jogos... Por exemplo, restornar um personagem aleatório ou inimigo

'''import random

print(random.randint(1,10)) - Numeros inteiros

print(random.uniform(2.1,10.1)) - Numeros flutuantes'''

#radrange
# radrange, diferente do randint e uniform que retorna apenas um valor, retorna todos os valores entre os intervalos
'''import random

print(random.randrange(1,10)) 
print(random.randrange(10))'''

#Modulos em python
#Nada mais são do que arquivos que contém codigos prontos para uso. Exemplo: Python Module index.

# Para usar um modilo, você deve usar o comando import
#Exempli: para cada comando devera especificar qual módulo pertence
'''import _tkinter'''

# Maneiras de importação

# Em partes (só algumas funções especifica)

'''from random import randrange'''

#Por nomeação do objeto: from nomeDoModulo importe objeto as 

#Criando um modulo

'''def soma(n1,n2): return n1+n2
def subtracao(n1,n2): return n1-n2
def multiplicacao(n1,n2): return n1*n2
def divisao(n1,n2): return n1/n2'''
# Importando o modulo criado
'''import calculadora

print('1. Soma\n2. Subtração\n3. Multiplicação\n4. Divisão')
opcao = int(input('Digite operação desejada: '))

n1 = float(input('Digite o primeiro numero: '))
n2 = float(input('Digite o primeiro numero: '))

if opcao == 1:
    print("Soma", calculadora.soma(n1,n2))
elif opcao == 2:
    print('Subtração:', calculadora.subtracao(n1,n2))
elif opcao == 3:
    print('Divisão: ', calculadora.divisao(n1,n2))
elif opcao == 4:
    print('Multiplicação: ', calculadora.multiplicacao(n1,n2))
else:'''