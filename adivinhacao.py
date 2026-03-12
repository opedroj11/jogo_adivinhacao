import random
numero_sorteado = random.randint(1, 100)
tentativas = 0
print('Bem-vindo ao jogo de adivinhação!')
while True:
    try:
        numero = int(input('Digite um número entre 1 e 100: '))
        if numero < 1 or numero > 100:
            print('Por favor, digite um número entre 1 e 100.')
            continue
        tentativas += 1
        if numero_sorteado == numero:
            print('Parabéns! Você acertou o número sorteado!') 
            print(f'Você acertou em {tentativas} tentativas.')
            break 
        if tentativas >= 7:
            print(f'Você atingiu o número máximo de tentativass. O número sorteado era {numero_sorteado}. Tente novamente!  ')
            break
        if numero_sorteado > numero:
            print('O número sorteado é maior do que o número digitado.')
        else:
            print('O número sorteado é menor do que o número digitado.')
    except ValueError:
        print('Por favor, digite um número válido.')