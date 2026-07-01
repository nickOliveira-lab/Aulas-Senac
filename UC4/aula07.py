# ==========================================================
# LISTA DE COMANDOS UTILIZADOS
# ==========================================================
# print()        -> Exibe mensagens na tela
# input()        -> Recebe dados do usuário
# float()        -> Converte valores para decimal
# if / elif / else -> Estrutura de decisão
# f-string       -> Permite inserir variáveis em textos
# [inicio:fim]   -> Fatiamento de strings (slice)
# [::-1]         -> Inverte uma string
# %              -> Operador de resto da divisão
# +              -> Soma
# /              -> Divisão
# \33[]m         -> Código ANSI para estilizar texto no terminal
# ==========================================================


# ==========================================================
# SLICE (FATIAMENTO DE STRING)
# ==========================================================

'''
# String utilizada no exemplo
texto = 'Programação'

# Mostra caracteres do início até índice 3
print(texto[:4])

# Mostra caracteres do índice 3 até 6
print(texto[3:7])

# Mostra os 3 últimos caracteres
print(texto[-3:])

# Mostra a string completa
print(texto[:])

# Mostra apenas o último caractere
print(texto[-1])

# Inverte a string
print(texto[::-1])
'''


# ==========================================================
# CORES NO PYTHON (ANSI ESCAPE)
# ==========================================================

"""
saldo = 100

# Exibe texto estilizado com cores
print(f'Seu saldo é de \33[4;35;42m{saldo}\33[m reais')

# Explicação dos códigos ANSI:

# \33 -> Início do código ANSI

# [1;30;42m
# 1  -> Estilo do texto
# 30 -> Cor do texto
# 42 -> Cor do fundo

# ESTILOS:
# 0 = Normal
# 1 = Negrito
# 4 = Sublinhado
# 7 = Negativo/Inverso

# CORES DO TEXTO:
# 30 = Preto
# 31 = Vermelho
# 32 = Verde
# 33 = Amarelo
# 34 = Azul
# 35 = Roxo
# 36 = Ciano
# 37 = Branco

# CORES DE FUNDO:
# 40 = Preto
# 41 = Vermelho
# 42 = Verde
# 43 = Amarelo
# 44 = Azul
# 45 = Roxo
# 46 = Ciano
# 47 = Branco

# \33[m -> Finaliza o estilo
"""
 

# ==========================================================
# EXEMPLOS DE CORES NO PYTHON
# ==========================================================

'''
a = 'menina'
b = 'menino'

# Utilizando f-string
print(f'O sexo do bebê é \33[1;34m{a}\33[m ou \33[1;32m{b}\33[m?')

# Utilizando format()
print('O sexo do bebê é \33[1;34m{}\33[m ou \33[1;32m{}\33[m?'.format(a,b))

# Utilizando vírgulas
print('O sexo do bebê é \33[1;34m', a, '\33[m ou \33[1;32m', b, '\33[m?')

# Utilizando concatenação
print('O sexo do bebê é \33[1;34m' + a + '\33[m ou \33[1;32m ' + b + '\33[m?')
'''


# ==========================================================
# MAIS EXEMPLOS DE CORES
# ==========================================================

'''
a = 'menina'
b = 'menino'

# Texto verde e roxo
print(f'O sexo do bebê é \33[32m{a}\33[m ou \33[35m{b}\33[m?')

# Texto com fundo roxo
print(f'O sexo do bebê é \33[7;0;45m{a}\33[m!!!')
'''


# ==========================================================
# VERIFICANDO NÚMERO PAR OU ÍMPAR
# ==========================================================

'''
# Recebe um número
num = float(input("Digite um número: "))

# Verifica se o resto da divisão por 2 é 0
if num % 2 == 0:

    print(f'\33[32m{num}\33[m é par!!!')

# Caso contrário, é ímpar
else:

    print(f'\33[31m{num}\33[m é ímpar!!!')
'''


# ==========================================================
# ATIVIDADE FINAL - MÉDIA DO ALUNO
# ==========================================================

# Recebe a primeira nota
nota1 = float(input('Digite a primeira nota: '))

# Recebe a segunda nota
nota2 = float(input('Digite a segunda nota: '))

# Calcula a média
media = (nota1 + nota2) / 2

# Exibe as notas digitadas
print(
    f'A primeira nota é: \33[34m{nota1}\33[m '
    f'e a segunda nota é: \33[34m{nota2}\33[m'
)

# Exibe a média
print(f'A média do aluno é \33[34m{media}\33[m')


# ==========================================================
# VERIFICAÇÃO DE APROVAÇÃO
# ==========================================================

# Média maior ou igual a 7
if media >= 7:

    print('Você foi \33[0;0;42mAPROVADO\33[m')


# Média entre 5 e 6.9
elif media >= 5 and media <= 6.9:

    print('Você está em \33[0;0;43mRECUPERAÇÃO\33[m')


# Média abaixo de 5
else:

    print('Você foi \33[0;0;41mREPROVADO\33[m')