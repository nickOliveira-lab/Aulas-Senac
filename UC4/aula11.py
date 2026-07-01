# ==========================================================
# LISTA DE COMANDOS UTILIZADOS NO CÓDIGO
# ==========================================================
# input()       -> Recebe dados digitados pelo usuário
# print()       -> Exibe mensagens na tela
# while         -> Estrutura de repetição enquanto a condição for verdadeira
# for           -> Estrutura de repetição com quantidade definida
# if / else     -> Estrutura de decisão
# break         -> Interrompe o laço de repetição
# continue      -> Volta para o início do laço
# int()         -> Converte valores para inteiro
# float()       -> Converte valores para decimal
# len()         -> Conta quantidade de caracteres
# range()       -> Gera sequência numérica
# .upper()      -> Converte texto para maiúsculo
# .strip()      -> Remove espaços extras
# [0]           -> Pega o primeiro caractere do texto
# +=            -> Soma acumulativa
# ==========================================================


# ==========================================================
# EXERCÍCIO 1
# Validação de sexo
# ==========================================================

'''
while True:
    # Solicita o sexo do usuário
    # upper() -> deixa maiúsculo
    # strip() -> remove espaços
    # [0] -> pega apenas a primeira letra digitada
    sexo = input('Digite seu sexo: [M/F] ').upper().strip()[0]

    # Verifica se o sexo digitado é M ou F
    if sexo == "M" or sexo == "F":
        print(f'Sexo {sexo} registrado com sucesso')
        break  # encerra o laço
    else:
        print('Dados inválidos, tente novamente')
        continue  # volta para o início do while
'''


# ==========================================================
# EXERCÍCIO 2
# Soma de números até digitar 00
# ==========================================================

'''
# Recebe o primeiro número
numero = int(input('Digite um número ou [00] para sair: '))

# Variável acumuladora
soma = 0

# Enquanto o número for diferente de 0
while numero != 0:

    # Soma o número digitado
    soma += numero

    # Pede outro número
    numero = int(input('Digite um número ou [00] para sair: '))

# Exibe a soma total
print(f'A soma dos números é {soma}')
'''


# ==========================================================
# EXERCÍCIO 3
# Tabuada usando while + for
# ==========================================================

'''
# Recebe o número da tabuada
linha = int(input('Qual a tabuada? ou -1 para sair: '))

# Enquanto o número for positivo
while linha > 0:

    print('Tabuada:', linha)

    # Gera números de 1 até 10
    for coluna in range(1, 11):

        # Multiplicação da tabuada
        print(f'{linha} x {coluna} =', (linha * coluna))

    # Solicita outra tabuada
    linha = int(input('Qual a tabuada ou -1 para sair: '))

print('*** PROGRAMA FINALIZADO ***')
'''


# ==========================================================
# EXERCÍCIO 4
# Contagem de 1 até 50
# ==========================================================

'''
# Usando FOR
for numero in range(1, 51):
    print(numero, end=' ')
'''

'''
# Usando WHILE
while True:

    numero = 0

    while numero < 50:
        numero += 1
        print(numero, end=" ")

    break
'''

'''
# Outra forma usando WHILE
contador = 1

while contador <= 50:
    print(contador, end=' ')

    contador += 1
'''


# ==========================================================
# EXERCÍCIO 5
# Validação de nota entre 0 e 10
# ==========================================================

'''
# Recebe a nota
nota = float(input("Digite uma nota de 0 a 10: "))

# Enquanto a nota for inválida
while nota < 0 or nota > 10:

    nota = float(input("Nota inválida. Tente novamente: "))

print('Nota válida')
'''


# ==========================================================
# EXERCÍCIO 6
# Validação de senha diferente do usuário
# ==========================================================

'''
# Recebe login
usuario = input('Digite o login: ')

# Recebe senha
senha = input('Digite a senha: ')

# Enquanto senha for igual ao login
while senha == usuario:

    print('Senha deve ser diferente do login!')

    senha = input('Digite a senha: ')

print('Senha válida!')
'''


# ==========================================================
# EXERCÍCIO 7
# Cadastro com validações
# ==========================================================

# Recebe o nome
nome = input('Digite seu nome: ')

# Enquanto o nome tiver menos de 3 caracteres
while len(nome) < 3:

    nome = input(
        'O nome deve ter mais de 3 caracteres.\nDigite seu nome: '
    )

# Recebe a idade
idade = int(input('Digite sua idade: '))

# Enquanto idade for inválida
while idade < 0 or idade > 150:

    idade = int(input(
        'Você deve ter entre 0 e 150 anos.\nDigite sua idade: '
    ))

# Recebe salário
salario = float(input('Digite seu salário: '))

# Enquanto salário for negativo
while salario < 0:

    salario = float(input(
        'Salário não pode ser negativo.\nDigite seu salário: '
    ))

# Exibe os dados cadastrados
print(f'''
Seu nome é: {nome}
Sua idade é: {idade}
Seu salário é: {salario}
''')

