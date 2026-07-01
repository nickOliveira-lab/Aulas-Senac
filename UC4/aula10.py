# ==========================================================
# LISTA DE COMANDOS UTILIZADOS
# ==========================================================
# input()        -> Recebe dados do usuário
# print()        -> Exibe mensagens na tela
# while          -> Estrutura de repetição
# for            -> Estrutura de repetição controlada
# if / elif / else -> Estrutura de decisão
# break          -> Interrompe o laço
# continue       -> Volta para o início do laço
# len()          -> Conta quantidade de caracteres
# range()        -> Cria sequência numérica
# .strip()       -> Remove espaços extras
# .upper()       -> Converte texto para maiúsculo
# .lower()       -> Converte texto para minúsculo
# .split()       -> Divide texto em partes
# ''.join()      -> Junta elementos em uma string
# [::-1]         -> Inverte uma string
# +=             -> Soma acumulativa
# .startswith() -> Verifica como o texto começa
# ==========================================================


# ==========================================================
# INVERSOR DE TEXO (FORMA MANUAL)
# ==========================================================

'''
# Recebe um texto do usuário
# strip() remove espaços extras
# upper() deixa tudo maiúsculo
frase = str(input('Digite um texto: ')).strip().upper()

# split() separa as palavras em lista
palavras = frase.split()

# join() junta tudo novamente sem espaços
junto = ''.join(palavras)

# Variável que armazenará o texto invertido
inverso = ''

# range() percorre os índices do final para o começo
for letra in range(len(junto) - 1, -1, -1):

    # Adiciona letra por letra invertida
    inverso += junto[letra]

# Exibe o texto invertido
print('O texto fica: {}'.format(inverso))
'''


# ==========================================================
# INVERSOR DE TEXO (FORMA SIMPLIFICADA)
# ==========================================================

'''
frase = str(input('Digite um texto: ')).strip().upper()

palavras = frase.split()

junto = ''.join(palavras)

# [::-1] inverte a string
inverso = junto[::-1]

print('O texto fica: {}'.format(inverso))
'''


# ==========================================================
# SOMA EM REPETIÇÃO
# ==========================================================

'''
# Variável acumuladora
soma = 0

# Recebe o primeiro número
num = int(input("Digite um número (ou digite 0 para sair): "))

# Enquanto o número for diferente de 0
while num != 0:

    # Soma o valor digitado
    soma += num

    # Solicita novo número
    num = int(input("Digite um número (ou digite 0 para sair): "))

# Exibe a soma total
print(f'Soma total: {soma}')
'''


# ==========================================================
# REPETIÇÃO COM RESPOSTA S/N
# ==========================================================

'''
# Variável inicial
res = 'S'

# Enquanto a resposta for S
while res == 'S':

    # Solicita número
    num = int(input('Digite um número: '))

    # Pergunta se deseja continuar
    res = input('Deseja continuar? [S/N] ').upper()

print('FIM')
'''


# ==========================================================
# ADIVINHE O NÚMERO
# ==========================================================

'''
# Número secreto
numeroSecreto = 7

# Primeira tentativa
tentativa = int(input('Tente adivinhar o número secreto: '))

# Enquanto errar o número
while tentativa != numeroSecreto:

    print('Tente novamente!')

    tentativa = int(input('Tente adivinhar o número secreto: '))

# Executa quando acertar
print('Parabéns, você acertou!')
'''


# ==========================================================
# CONTADOR FINITO COM BREAK
# ==========================================================

'''
contador = 0

# Enquanto contador for menor que 10
while contador < 10:

    # Interrompe o laço ao chegar em 5
    if contador == 5:
        break

    print(contador)

    contador += 1
'''


# ==========================================================
# MENU DE SOMA
# ==========================================================

'''
while True:

    # Menu
    opcao = int(input('1 - Somar ou 2 - Sair: '))

    # Se escolher somar
    if opcao == 1:

        n1 = int(input('Digite o número: '))
        n2 = int(input('Digite outro número: '))

        soma = n1 + n2

        print(soma)

    # Qualquer outra opção encerra
    else:
        print('Saiu do laço')
        break
'''


# ==========================================================
# WHILE COM ELSE
# ==========================================================

'''
contadora = 1

# Enquanto contador for menor ou igual a 5
while contadora <= 5:

    print(contadora)

    contadora += 1

# Else executa quando o while termina normalmente
else:

    print("Variável =", contadora)

    print('Final do loop While!')
'''


# ==========================================================
# NÚMERO SECRETO COM LIMITE DE TENTATIVAS
# ==========================================================

'''
numeroSecreto = 7

tentativa = 0

tentativas = 0

TentativasMaximas = 3

# Enquanto não acertar
while tentativa != numeroSecreto:

    tentativa = int(input('Adivinhe o número secreto (De 1 a 10): '))

    # Conta tentativas
    tentativas += 1

    # Verifica se atingiu o limite
    if tentativas >= TentativasMaximas and tentativa != numeroSecreto:

        print('Você excedeu o número máximo de tentativas.')

        break

# Executa se acertar
else:
    print('Você acertou!')
'''


# ==========================================================
# QUEBRA DE LOOP COM MENU
# ==========================================================

'''
while True:

    calcular = input(
        '1 - Para Somar ou 2 - Para Subtrair: '
    )

    # Verifica opção de soma
    if calcular == '1':

        print('Bem-vindo à soma!')

        break

    # Verifica opção de subtração
    elif calcular == '2':

        print('Bem-vindo à subtração!')

    # Caso digite algo inválido
    else:

        print('Digitou número inválido! Tente novamente!')

        # Verifica se deseja sair
        sair = input(
            'Sair do programa? [s]im ou [n]ão: '
        ).lower().startswith('s')

        # Se sair for True, encerra
        if sair is True:
            break

        # Caso contrário, volta ao início
        else:
            continue
'''


# ==========================================================
# MENU PRINCIPAL
# ==========================================================

while True:

    # Exibe menu
    print('''Menu:
1. Adicionar
2. Remover
3. Sair''')

    # Recebe a opção do usuário
    opcao = input("Escolha uma opção: ")

    # Verifica se escolheu adicionar
    if opcao == '1':

        print('Você escolheu Adicionar.')

    # Verifica se escolheu remover
    elif opcao == '2':

        print('Você escolheu Remover.')

    # Verifica se escolheu sair
    elif opcao == '3':

        print('Saindo do programa...')

        break

    # Caso digite algo inválido
    else:

        print('Ação inválida, escolha outra opção:')