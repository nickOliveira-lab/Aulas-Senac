# ==========================================================
# LISTA DE COMANDOS UTILIZADOS
# ==========================================================
# print()          -> Exibe mensagens na tela
# input()          -> Recebe dados do usuário
# len()            -> Conta quantidade de caracteres
# in               -> Verifica presença de texto
# .lower()         -> Converte texto para minúsculo
# .upper()         -> Converte texto para maiúsculo
# .capitalize()    -> Primeira letra maiúscula
# .strip()         -> Remove espaços extras
# .replace()       -> Substitui partes do texto
# .count()         -> Conta caracteres/palavras
# type()           -> Mostra o tipo da variável
# .isnumeric()     -> Verifica se é número
# .isalpha()       -> Verifica se contém apenas letras
# .isalnum()       -> Verifica se é alfanumérico
# .isspace()       -> Verifica se contém apenas espaços
# .istitle()       -> Verifica se está capitalizado
# .isupper()       -> Verifica se está em maiúsculo
# .islower()       -> Verifica se está em minúsculo
# ==========================================================


# ==========================================================
# EXERCÍCIO 1 - QUEBRA DE LINHA
# ==========================================================

'''
# A "\" permite continuar o código na próxima linha
total = 4 + \
        7 + \
        5

# Exibe o resultado da soma
print(total)  # Resultado: 16
'''


# ==========================================================
# EXERCÍCIO 2 - TEXTO DE VÁRIAS LINHAS
# ==========================================================

'''
# Strings de múltiplas linhas usam aspas triplas
texto = """
Esse texto tem várias linhas
    Esse texto tem várias linhas
        Esse texto tem várias linhas
            Esse texto tem várias linhas
"""

# Exibe o texto
print(texto)
'''


# ==========================================================
# EXERCÍCIO 3 - NÚMERO DE CARACTERES
# ==========================================================

'''
# Frase utilizada no exemplo
frase = "Curso de programação de sistemas"

# len() conta a quantidade de caracteres
print(len(frase))
'''


# ==========================================================
# EXERCÍCIO 4 - CHECAGEM DE PRESENÇA
# ==========================================================

'''
frase = "Curso de programação de sistemas"

# Verifica se a palavra existe na frase
print('programação' in frase)
'''


# ==========================================================
# EXERCÍCIO 5 - MANIPULAÇÃO DE STRING
# ==========================================================

'''
texto = 'Texto Exemplo'

# Converte para minúsculo
print(texto.lower())

# Converte para maiúsculo
print(texto.upper())

# Deixa apenas a primeira letra maiúscula
print(texto.capitalize())
'''


# ==========================================================
# EXERCÍCIO 6 - STRING COM FRUTAS
# ==========================================================

'''
# String contendo nomes de frutas
frutas = 'banana uva limão morango'

# Exibe a string
print(frutas)
'''


# ==========================================================
# EXERCÍCIO 7 - REMOÇÃO DE ESPAÇOS
# ==========================================================

'''
# String com possíveis espaços extras
nome = ' maria dos santos '

# strip() remove espaços do início e do fim
print(nome.strip())
'''


# ==========================================================
# EXERCÍCIO 8 - REPLACE
# ==========================================================

'''
frase = 'Texto exemplo'

# replace() substitui parte do texto
print(frase.replace('Texto', 'Teste'))
'''


# ==========================================================
# EXERCÍCIO 9 - CONTAGEM DE LETRAS
# ==========================================================

'''
frase = 'Curso de Programador de Sistemas'

# Conta letras minúsculas
print(frase.count('a'))

# Conta letras maiúsculas
print(frase.count('A'))

# Converte tudo para maiúsculo antes de contar
print(frase.upper().count('A'))
'''


# ==========================================================
# EXERCÍCIO 10 - VERIFICAÇÕES DE INFORMAÇÕES
# ==========================================================

# Recebe uma informação do usuário
info = input("Digite uma informação: ")

# type() mostra o tipo da variável
print('A informação é do tipo?', type(info))

# Verifica se é número
print('A informação é um número?', info.isnumeric())

# Verifica se possui apenas letras
print('A informação é alfabética?', info.isalpha())

# Verifica se possui letras e números
print('A informação é alfanumérica?', info.isalnum())

# Verifica se possui apenas espaços
print('A informação é um espaço?', info.isspace())

# Verifica se está capitalizada
print('A informação é capitalizada?', info.istitle())

# Verifica se está em maiúsculo
print('A informação é maiúscula?', info.isupper())

# Verifica se está em minúsculo
print('A informação é minúscula?', info.islower())