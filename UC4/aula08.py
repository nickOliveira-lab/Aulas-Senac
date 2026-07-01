# ==========================================================
# LISTA DE COMANDOS UTILIZADOS
# ==========================================================
# print()        -> Exibe mensagens na tela
# input()        -> Recebe dados do usuário
# float()        -> Converte valores para decimal
# int()          -> Converte valores para inteiro
# if / elif / else -> Estrutura de decisão
# f-string       -> Permite inserir variáveis em textos
# *              -> Repetição de caracteres
# /              -> Divisão
# +              -> Soma
# -              -> Subtração
# \33[]m         -> Código ANSI para cores no terminal
# ==========================================================


# ==========================================================
# CABEÇALHO DA LOJA
# ==========================================================

# \n faz quebra de linha
# '=' * 20 repete o símbolo "=" 20 vezes
# \33[45m altera a cor de fundo do texto
print('\n' + '=' * 20 + "\33[45mLOJAS C&A\33[m" + '=' * 20)


# ==========================================================
# ENTRADA DO VALOR DA COMPRA
# ==========================================================

# Recebe o valor da compra
valorDasCompras = float(input("Digite o valor da compra: "))

# Exibe o valor digitado
# \33[32m deixa o texto verde
print(f'Valor das compras: R$ \33[32m{valorDasCompras}\33[m')


# ==========================================================
# MENU DE PAGAMENTO
# ==========================================================

# Título do menu em vermelho
print("\33[31mFORMAS DE PAGAMENTO\33[m")

# Exibe as opções disponíveis
print('''\33[41m[ 1 ]\33[m à vista dinheiro/pix \33[32m(10% de desconto)\33[m
\33[41m[ 2 ]\33[m à vista cartão \33[32m(5% de desconto)\33[m
\33[41m[ 3 ]\33[m 2x no cartão \33[33m(5% de acréscimo)\33[m
\33[41m[ 4 ]\33[m 3x no cartão \33[33m(10% de acréscimo)\33[m''')


# ==========================================================
# ESCOLHA DA FORMA DE PAGAMENTO
# ==========================================================

# Recebe a opção do usuário
formaPagamento = int(input("\n\33[31mQual a forma de pagamento? \33[m"))


# ==========================================================
# PAGAMENTO À VISTA DINHEIRO/PIX
# ==========================================================

if formaPagamento == 1:

    # Calcula 10% de desconto
    precoFinal = valorDasCompras - (valorDasCompras * 10 / 100)

    # Exibe valor final
    print(f'O total da compra será \33[42m{precoFinal}\33[m')


# ==========================================================
# PAGAMENTO À VISTA NO CARTÃO
# ==========================================================

elif formaPagamento == 2:

    # Calcula 5% de desconto
    precoFinal = valorDasCompras - (valorDasCompras * 5 / 100)

    # Exibe valor final
    print(f'O total da compra será \33[42m{precoFinal}\33[m')


# ==========================================================
# PAGAMENTO EM 2X NO CARTÃO
# ==========================================================

elif formaPagamento == 3:

    # Calcula acréscimo de 5%
    precoFinal = valorDasCompras + (valorDasCompras * 5 / 100)

    # Divide em 2 parcelas
    parcela = precoFinal / 2

    # Exibe parcelas e valor total
    print(f'''O valor da parcela será 2x de R$ \33[31m{parcela}\33[m com juros
O total da compra será \33[42m{precoFinal}\33[m''')


# ==========================================================
# PAGAMENTO EM 3X OU MAIS
# ==========================================================

elif formaPagamento == 4:

    # Pergunta quantidade de parcelas
    numparcela = int(input("Em quantas parcelas (3x até 10x)? "))

    # Verifica se a quantidade é válida
    if numparcela > 2 and numparcela < 11:

        # Calcula acréscimo de 10%
        precoFinal = valorDasCompras + (valorDasCompras * 10 / 100)

        # Calcula valor da parcela
        parcela = precoFinal / numparcela

        # Exibe resultado final
        print(f'''O valor da parcela será {numparcela}x de R$ \33[31m{parcela}\33[m com juros
O total da compra será \33[42m{precoFinal}\33[m''')

    # Caso o número de parcelas seja inválido
    else:

        print("Número de parcelas indisponível")


# ==========================================================
# OPÇÃO INVÁLIDA
# ==========================================================

else:

    print("Valor inválido, digite uma forma de pagamento disponível!!!")