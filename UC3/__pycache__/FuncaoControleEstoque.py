def cadastrarProduto(nome, preco, estoque, vendido, qtInicial):
    produto = {
        'nome': nome,
        'preco': preco,
        'estoque': estoque,
        'vendido': vendido,
        'qtInicial':qtInicial
    }
    return produto

def exibir_produto(produto):
    print(f'''===DADOS DO PRODUTO===
Nome: {produto['nome']}
Preço: R$ {produto['preco']:.2f}
Quantidade Inicial: {produto['qtInicial']}
Estoque: {produto['estoque']}
Vendido: {produto['vendido']}''')

def menu():
    print('''===TechSoluções===
1. Cadastrar produto.
2. Realizar venda.
3. Listar produtos
4. Relatório
0. Sair''')