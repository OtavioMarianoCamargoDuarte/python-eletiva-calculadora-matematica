# CABEÇALHO DA CALCULADORA

nome_calculadora = "CALCULADORA MATEMÁTICA"

print('=' * len(nome_calculadora))
print(nome_calculadora)
print('=' * len(nome_calculadora))
print()

print('=' * len(nome_calculadora))
print('Seja bem-vindo à')
print(nome_calculadora)
print('=' * len(nome_calculadora))
print()

# MENU DE OPERAÇÕES
while True:

    print('=' * len(nome_calculadora))
    print('ESCOLHA UMA OPERAÇÃO')
    print('[1] - Adição')
    print('[2] - Subtração')
    print('[3] - Multiplicação')
    print('[4] - Divisão')
    print('[0] - Encerrar')
    print('=' * len(nome_calculadora))

    escolha = input('Escolha: ')

    # PROCESSAMENTO DA ESCOLHA

    if escolha == '0':
        print('Encerrando o programa...')
        print('Até a próxima!')
        break

    elif escolha in ('1', '2', '3', '4'):

        print('=' * len(nome_calculadora))
        print('INSIRA OS NÚMEROS')

        try:
            primeiro_numero = float(input('1º Número: '))
            segundo_numero = float(input('2º Número: '))

        except ValueError:
            print('ERRO: Digite apenas valores numéricos.')

        else:

            if escolha == '1':
                resultado = primeiro_numero + segundo_numero
                print(f'{primeiro_numero} + {segundo_numero} = {resultado}')

            elif escolha == '2':
                resultado = primeiro_numero - segundo_numero
                print(f'{primeiro_numero} - {segundo_numero} = {resultado}')

            elif escolha == '3':
                resultado = primeiro_numero * segundo_numero
                print(f'{primeiro_numero} x {segundo_numero} = {resultado}')

            elif escolha == '4':
                if segundo_numero == 0:
                    print('Impossível divisão por zero.')
                else:
                    resultado = primeiro_numero / segundo_numero
                    print(f'{primeiro_numero} / {segundo_numero} = {resultado}')

    else:
        print('Escolha inválida.')

# RODAPÉ

print('=' * len(nome_calculadora))
print('VERSÃO 1.0.0')
print('=' * len(nome_calculadora))