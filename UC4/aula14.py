#Exercicio 3

'''alunos = {}

for i in range(3):
    nome = input('Digite o nome do aluno: ')
    nota = (input('Digite a nota do aluno: '))

    alunos[nome] = nota

for nome1, nota1 in alunos.items():
    print(f'Nome: {nome1}\nNota: {nota1}')
'''

# Exercicio 4

'''n1 = int(input('Digite o primeiro numero: '))
n2 = int(input('Digite o segundo numero: '))

if n1>n2:
    print(f'O maior numero é {n1}')
elif n1<n2:
    print(f'O maior numero é {n2}')
else:
    print('Ambos são iguais')

print(f''Soma: {n1 + n2}
Subtração: {n1 - n2}
Multiplicação: {n1 * n2}'')
if n1 == 0 or n2 == 0:
    print('Divisão por zero não permitida')
else:
    print(f'Divisão: {n1/n2}')'''

#Exercicio 5

'''frase = input('Digite uma frase: ')
palavra = 'carteiro'

print('Numero de caracteres: ',len(frase))
print('Frase em Maiúsculas: ', frase.upper())

if palavra.lower() not in frase.lower():
    print(f'A palavra {palavra} não está presente na frase.')
else:
    print(f'A palavra {palavra} está presente na frase')'''

#Exercicio 6
#Não vou mentir, copiei da aula 11 🙏

'''linha = int(input('Qual a tabuada? ou -1 para sair: '))


print('Tabuada:', linha)

    for coluna in range(1, 11):
        
         print(f'{linha} x {coluna} =', (linha * coluna))'''
    

#Exercicio 7

pessoas = []

for i in range(2):
    nome = input('Digite o nome: ')
    idade = int(input('Digite a idade: '))
    profissao = input('Digite a profissão: ')

    pessoa = [nome, idade, profissao]
    pessoas.append(pessoa)

print(f'informações das pessoas:')
for pessoa in pessoas:
    print(f'''Nome: {pessoa[0]}
    Idade: {pessoa[1]}
    Profissão: {pessoa[2]}''')