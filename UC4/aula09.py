# ==========================================================
# LISTA DE COMANDOS UTILIZADOS
# ==========================================================
# input()        -> Recebe dados digitados pelo usuário
# print()        -> Exibe mensagens na tela
# for            -> Estrutura de repetição
# if             -> Estrutura de decisão
# range()        -> Gera sequência numérica
# enumerate()    -> Percorre listas mostrando índice e valor
# float()        -> Converte valores para decimal
# int()          -> Converte valores para inteiro
# end=''         -> Define como o print termina
# %              -> Operador de resto da divisão
# +=             -> Soma acumulativa
# ==========================================================


# ==========================================================
# PERCORRENDO UMA STRING
# ==========================================================

'''
# Variável contendo uma palavra
palavra = 'Python'

# Percorre cada letra da palavra
for letra in palavra:

    # Exibe letra por letra
    print(letra)
'''


# ==========================================================
# ENUMERATE EM LISTA
# ==========================================================

'''
# Lista de frutas
frutas = ['maçã', 'banana', 'laranja', 'uva']

# enumerate() mostra índice e valor da lista
# start=1 faz a contagem começar em 1
for indice, fruta in enumerate(frutas, start=1):

    print(f"{indice}: {fruta}")
'''


# ==========================================================
# RECEBENDO PESO DE PESSOAS
# ==========================================================

'''
# range(1,5) gera números de 1 até 4
for pessoa in range(1, 5):

    # Solicita o peso de cada pessoa
    peso = float(input(f'Peso da {pessoa}ª pessoa: '))
'''


# ==========================================================
# MOSTRANDO LETRAS DE UMA PALAVRA
# ==========================================================

'''
# Recebe palavra digitada
palavra = input("Digite uma palavra: ")

# Percorre cada letra
for letra in palavra:

    print(letra)
'''


# ==========================================================
# FOR BÁSICO
# ==========================================================

'''
# range(5) gera números de 0 até 4
for i in range(5):

    # Exibe um número por linha
    print(i)
'''


# ==========================================================
# FOR COM END
# ==========================================================

'''
# Exibe números na mesma linha
for cont in range(5):

    # end=' ' impede quebra de linha
    print(cont, end=' ')
'''


# ==========================================================
# CONTAGEM CRESCENTE
# ==========================================================

'''
# range(início, fim, passo)
# Conta de 1 até 9 pulando de 2 em 2
for i in range(1, 10, 2):

    print(i)
'''


# ==========================================================
# CONTAGEM DECRESCENTE
# ==========================================================

'''
# Conta de 10 até 1 diminuindo de 2 em 2
for i in range(10, 0, -2):

    print(i)
'''


# ==========================================================
# TABUADA COM FOR DENTRO DE FOR
# ==========================================================

'''
# Laço externo
for linha in range(1, 2):

    print('Tabuada:', linha)

    # Laço interno
    for coluna in range(10):

        # Soma entre linha e coluna
        print(f'{linha} + {coluna} =', (linha + coluna))
'''


# ==========================================================
# SOMA DE NÚMEROS PARES
# ==========================================================

'''
# Variável acumuladora da soma
soma = 0

# Contador de números pares
cont = 0

# Repete 6 vezes
for num in range(1, 7):

    # Recebe um valor
    valor = int(input(f"Digite o {num}º valor: "))

    # Verifica se o número é par
    # Número par possui resto 0 na divisão por 2
    if valor % 2 == 0:

        # Soma o valor
        soma += valor

        # Conta quantidade de pares
        cont += 1

# Exibe resultado final
print(f'Você informou {cont} números pares e a soma é {soma}')
'''