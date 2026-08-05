
j1 = int(input('Insira um número de 1 a 10: '))
while j1 <=0 or j1 >10:
    j1 = int(input('Digite um numero de 1 a 10!'))

j2 = int (input("Tente adivinhar: "))
contador = 1

if j1 == j2:
    print('SENSACIONAL VOCÊ ACERTOU DE PRIMEIRA!!')
    
while j1 != j2:
    j2 = int (input("\nVocê ERROU!\nTente adivinhar novamente: "))
    contador +=1
    print(f'\nVocê acertou em {contador} Tentativas!\nO número do jogador 1 era: {j1}\n')