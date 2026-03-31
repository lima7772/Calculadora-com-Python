#henrique
#calculadora simples
#titulos
tit = (''' 
    ▜     ▜    ▌      
▛▘▀▌▐ ▛▘▌▌▐ ▀▌▛▌▛▌▛▘▀▌
▙▖█▌▐▖▙▖▙▌▐▖█▌▙▌▙▌▌ █▌
                      
''')
linha = "="
tit2 = (''' 
        ▜ ▗    ▌  
▛▘█▌▛▘▌▌▐ ▜▘▀▌▛▌▛▌
▌ ▙▖▄▌▙▌▐▖▐▖█▌▙▌▙▌
                  
''')
#printando os titulos
print(linha*50)
print(f'\033[0;032m{tit}\033[0m')
print(linha*50)
#inputs 
N1 = float(input('Digite um número: '))
OP = input('Coloque um operador: ')
N2 = float(input('Digite outro número: '))
conta = None
#if e else
if OP == "+" : 
    conta = N1 + N2
elif OP == "-" : 
    conta = N1 - N2 
elif OP == "**" or OP == "ˆ":
    conta = N1 ** N2 
elif OP == "*":
    conta = N1 * N2 
elif OP == "/" :
    if N2 == 0.0:
        print ('Divisao por zero inexistente')
    else: 
        conta = N1 / N2
else:
    print('conta inexistente')
#output 

if conta is not None: 
    print(f'\033[0;032m{tit2}\033[0m')
    print (f'O resultado da sua operação ({N1} {OP} {N2}) é igual a {conta}')