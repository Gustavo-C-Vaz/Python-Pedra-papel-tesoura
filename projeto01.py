from random import randint

def interface_usuario(opcoes):
    '''
    Função que apresenta as opções e pergunta para o jogador a opção pretendida
    Retorna um inteiro.
    '''
    for indice,opcao in enumerate(opcoes):
        print(f'{indice}: {opcao}')
        escolha = int(input("Qual a sua escolha: "))
        return escolha

    '''OU escolha = int(input("Qual a sua escolha: Pedra (0), Papel(1) ou Tesoura (2)?"))
    return escolha'''

def escolha_computador(conteudo):
    '''
    Função que gera a escolha aleatória de uma opção dentre as disponíveis.
    retorna um inteiro aleatório
    '''
    escolha = randint(0, len(conteudo)-1)
    return escolha

    '''OU return randint(0,2)'''

    

def verifica_resultado(escolhas, jogador, computador):
    '''
    Função que verifica quem ganhou.
    retorna uma string
    '''
    if jogador == 0 and computador == 1 or jogador == 1 and computador == 2 or jogador == 2 and computador == 0:
        print("O computador venceu!")
    elif jogador == computador:
        print("Empate, tentem novamente")
        jogar()
    else: 
        print("O jogador venceu")


def jogar():
    print('''
    ---------------------------------
    Bem vindo ao Pedra, Papel e Tesoura.
    Prepare-se!
    ''')

    # Define as opções e pergunta a cada um a sua escolha
    lista_opcoes = ['Pedra', 'Papel', 'Tesoura']
    resultado_jogador = interface_usuario(lista_opcoes)
    resultado_computador = escolha_computador(lista_opcoes)

    # Representação visual no terminal qual foi a opção escolhida por cada um
    print(f'          sua escolha: {lista_opcoes[resultado_jogador]}')
    print(f'escolha do computador: {lista_opcoes[resultado_computador]}')

    # checa o resultado entre as duas opções e mostra o ganhador
    resultado = verifica_resultado(lista_opcoes, resultado_jogador, resultado_computador)
    print(f'\n{resultado}')


def main():
    # Força um loop de jogos, até o jogador decidir parar.
    jogar_novamente = ''
    while jogar_novamente.lower() != 'n':
        jogar()
        print(f'Você gostaria de jogar novamente? ')
        jogar_novamente = input('Digite \'s\' para sim ou \'n\' para não: ')


# Aqui inicia a execução do programa!
main()