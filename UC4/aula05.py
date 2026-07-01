# ==========================================================
# LISTA DE COMANDOS UTILIZADOS
# ==========================================================
# input()          -> Recebe dados digitados pelo usuário
# print()          -> Exibe mensagens na tela
# int()            -> Converte valores para inteiro
# float()          -> Converte valores para decimal
# if / elif / else -> Estrutura de decisão
# and              -> Operador lógico "E"
# or               -> Operador lógico "OU"
# not              -> Operador lógico de negação
# .lower()         -> Converte texto para minúsculo
# .strip()         -> Remove espaços extras
# ==========================================================


# ==========================================================
# CONTROLE DE ACESSO AO LABORATÓRIO
# ==========================================================

'''
# Pergunta se a pessoa possui crachá
cracha = input("Possui crachá? (s/n): ").lower()

# Pergunta se está acompanhada pelo professor
professor = input("Está acompanhado pelo professor? (s/n): ").lower()

# Pergunta se o laboratório está aberto
laboratorio = input("O laboratório está aberto? (s/n): ").lower()


# Verifica:
# Laboratório aberto E possui crachá
# OU
# Está acompanhado do professor
if laboratorio == "s" and cracha == "s" or professor == "s":

    print("Acesso Liberado!")

# Caso contrário
else:

    print("Acesso Negado!")
'''


# ==========================================================
# EXERCÍCIO 1 - VERIFICAÇÃO DE IDADE
# ==========================================================

"""
# Recebe idade do usuário
idade = int(input("Digite sua idade: "))

# Verifica se pode assistir ao filme
if idade >= 12:

    print("Você pode assistir ao filme!")

# Caso tenha menos de 12 anos
else:

    print("Você não pode assistir ao filme!")
"""


# ==========================================================
# EXERCÍCIO 2 - NÚMERO POSITIVO OU NEGATIVO
# ==========================================================

"""
# Recebe um número
num = float(input("Digite um número: "))

# Verifica se é positivo
if num >= 0:

    print("Número Positivo!")

# Caso contrário, é negativo
else:

    print("Número Negativo!")
"""


# ==========================================================
# EXERCÍCIO 3 - TEMPERATURA
# ==========================================================

'''
# Recebe temperatura
temperatura = int(input("Digite a temperatura: "))

# Muito quente
if temperatura > 35:

    print("Muito quente!")

# Temperatura quente
elif temperatura <= 35 and temperatura >= 25:

    print("Quente!")

# Temperatura agradável
elif temperatura <= 24 and temperatura >= 15:

    print("Agradável")

# Caso contrário
else:

    print("Frio!")
'''


# ==========================================================
# EXERCÍCIO 4 - ENTRADA EM EVENTO
# ==========================================================

'''
# Recebe idade
idade = int(input("Digite sua idade: "))

# Pergunta se possui ingresso
ingresso = input(
    "Possui ingresso? (s/n): "
).lower().strip()

# Pergunta se é convidado especial
especial = input(
    "É convidado especial? (s/n): "
).lower().strip()


# Verifica:
# Maior de idade E possui ingresso
# OU
# É convidado especial
if idade >= 18 and ingresso == "s" or especial == "s":

    print("Você pode entrar no evento!")

# Caso contrário
else:

    print("Você não pode entrar no evento!")


# Verifica se NÃO possui ingresso
if not ingresso == "s":

    print("Atenção: Você não possui ingresso!")
'''