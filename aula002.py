#Dia da semana

'''d = int(input("Digite o número da semana: "))

if d==1:
    print("Domingo")
elif d==2:
    print("Segunda-feira")
elif d==3:
    print("Terça-feira")
elif d==4:
    print("Quarta-feira")
elif d==5:
    print("Quinta-feira")
elif d==6:
    print("Sexta-feira")
elif d==7:
    print("Sábado")
else:
    print("Não corresponde a dia da semana")'''


#Faça um algoritmo que leia dois números 
# e apresente-os em ordem crescente. Use estrutura de desvio condicional simples.

'''n1 = float(input("Digite n1: "))
n2 = float(input("Digite n2: "))

if n1>n2: print(f'{n2} {n1}')

elif n2>n1: print(f'{n1} {n2}')'''


#2. Faça um algoritmo que leia um número inteiro e mostre 
# uma mensagem indicando se este número é par ou ímpar e se é positivo ou negativo.
'''
n = int(input("digite n1: "))

if n>1:
    print(f'Seu número é positivo')
    
elif n==0:
    print(f'Seu número é neutro ')

else:
    print(f'Seu número é negativo ')    
    

if n %2 ==0:
    print(f'Seu numero é par')

else:
    print(f'Seu numero é ímpar')
'''

#4. Faça um algoritmo que determine o grau de obesidade de uma pessoa,
# sendo fornecido o peso e a altura da pessoa. 
# O grau de obesidade é determinado pelo índice 
# da massa corpórea (Massa = Peso / Altura2 ), 
# conforme ilustrado na tabela abaixo.
'''
p = float(input("Informe seu peso: "))
a = float(input("Informe sua altura: "))

m = p/a**2

if m<26:
    print("Seu grau de obesidade está normal")
    
elif m>26<30:
    print("Seu grau está grave (obesidade)")

else:
    print("Seu grau é mórbido")'''

#3. Faça um algoritmo que calcule a média aritmética 
# das 3 notas de um aluno e mostre, além do valor da média, uma mensagem de "Aprovado", 
# caso a média seja igual ou superior a 6, ou a mensagem "Reprovado", caso contrário.
'''
p1 = float(input("Nota 1: "))
p2 = float(input("Nota 2: "))
p3 = float(input("Nota 3: "))

m = (p1+p2+p3)/3

if m>=6:
    print(f'Aprovado')

else:
    print(f'Reprovado')
'''

#5. Na lanchonete “DeliciososLanches”, o atendente precisa 
# anotar o nome dos clientes e a quantidade de cada item do menu 
# (vide tabela abaixo) que ele vai pedir. Faça um programa que o auxilie,
#ler os dados necessários e que exiba o nome do cliente e o total da compra.
'''
nome = input("Informe seu nome: ").title()

cardap = print('Informe o código da sua opção: \n[01]Hotdog\n[02]Hamburguer\n[03]Cheeseburguer'
'\n[04]Refrigente em lata\n[05]Batatas fritas\n[06]Misto quente\n[07]Sucos naturais\n')

pedido = int(input("Selecione sua opção: "))

quantidade = int(input("Informe a quantidade: "))


if pedido==1:
    pedido = 11.20
elif pedido==2:
    pedido = 16.60
elif pedido==3:
    pedido = 22.00
elif pedido==4:
    pedido = 8.00
elif pedido==5:
    pedido = 32.50
elif pedido==6:
    pedido = 13.00
elif pedido==7:
    pedido = 8.00
else:
    print(f'{cardap}')
t = pedido * quantidade

pd = (input("Deseja algo a mais?: ")).lower().strip()
if pd == 'nao':
    
    print(f'O total do pedido de {nome} foi:{t}')

elif pd == 'sim':
    
    pedido = int(input("Selecione sua opção: "))
    quantidade = int(input("Informe a quantidade: "))
    
    if pedido==1:
        pedido = 11.20
    elif pedido==2:
        pedido = 16.60
    elif pedido==3:
        pedido = 22.00
    elif pedido==4:
        pedido = 8.00
    elif pedido==5:
        pedido = 32.50
    elif pedido==6:
        pedido = 13.00
    elif pedido==7:
        pedido = 8.00
    
    soma = t + pedido * quantidade
    print(f'{soma:.2f}')
 '''
 #1. Faça um algoritmo que leia as 3 notas (N1, N2 e N3) de um aluno e 
 # calcule a média final (MF) deste aluno. Considerar que a média é ponderada e 
 # que o peso das notas é: 2, 3 e 5, respectivamente.
 # Ou seja, MF = N1 * 0,2 + N2 * 0,3 + N3 *0,5.   
    
'''
n1 = float(input('Digite nota 1: '))
n2 = float(input('Digite nota 2: '))
n3 = float(input('Digite nota 3: '))

mp = n1 * 0.2 + n2 * 0.3 + n3 * 0.5


print(f'Sua média final foi {mp}')
'''