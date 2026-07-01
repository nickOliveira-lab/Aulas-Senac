from FuncaoControleEstoque import menu
from FuncaoControleEstoque import cadastrarProduto
from FuncaoControleEstoque import exibir_produto
produtos = []
while True:
  menu()

  acao = int(input('Digite uma opção: '))

  if acao ==1:
      print('=== CADASTRO DE PRODUTO ===')
      nome = input('Digite o nome do produto: ')
      preco = float(input('Digite o preço do produto: '))
      estoque = int(input('Digite a quantidade em estoque: '))
      vendido = 0

      produto = cadastrarProduto(nome, preco, estoque, vendido, estoque)
      produtos.append(produto)

  elif acao ==2:
      contador = 1
      if len(produtos) == 0:
          print('Nenhum Produto cadastrado!')
      else:
        for produto in produtos:
          print(f"{contador}. {produto['nome']}")
          contador +=1
        escolha = int(input("Digite o numero do poduto: "))
        while escolha > len(produtos) or escolha < 1:
          print('Opção inválida. Tente novamente! ')
          escolha = int(input("Digite o numero do poduto: "))
        indice = escolha - 1
        escolhido = produtos[indice]
        print(f"Produto escolhido: {escolhido['nome']}")
        print(f"Estoque: {escolhido['estoque']}")
        print(f"Preço: {escolhido['preco']}")

        venda = int(input('Quantidadade a ser vendida: '))
        while venda > escolhido['estoque']:
          print('quantidade inváliada')
          print(f"Estoque disponível: {escolhido['estoque']}")
          venda = int(input('Quantidadade a ser vendida: '))
        
        escolhido['estoque'] = escolhido['estoque'] - venda
        escolhido['vendido'] = escolhido['vendido'] + venda
        print('Venda realizada com sucesso!')


  elif acao == 3:
      if len(produtos) == 0:
          print('Nenhum Produto cadastrado!')
      else:
        for produto in produtos:
          exibir_produto(produto)

  elif acao == 4:
        if len(produtos) == 0:
          print('Nenhum Produto cadastrado!')
        else:
           vendasLoja = 0
           for produto in produtos:
              vendasProduto = produto['vendido'] * produto['preco']
              print('=================')
              print(f"""Produto: {produto['nome']}
Preço: {produto['preco']}
Quantidade inicial: {produto['qtInicial']}
Quantidade vendida: {produto['vendido']}
Estoque Atual: {produto['estoque']}
Total em vendas: R${vendasProduto}""")
              vendasLoja = vendasLoja + vendasProduto
        print(f'Vendas totais da loja: {vendasLoja}')
              
  elif acao == 0:
    print('Encerrando programa')
    break
  else: 
     print('Ação inválida!')