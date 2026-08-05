
pessoa = 0

while pessoa>=0:
    idade = int(input('Idade:'))
    if idade<18 :
        print('Menor de idade')
    elif idade<65:
        print('Maior de idade')
    else:
        print('Idoso')

