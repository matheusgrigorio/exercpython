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

'''n1 = int(input("Digite n1: "))
n2 = int(input("Digite n2: "))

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

nome = input("Informe seu nome: ")
pedido = int(input("Informe pelo código"))

hotdog = 11.20
hb = 16.60
chs = 22.00
refr = 8.00
bata = 32.50
mis = 13.00
suc = 8.00