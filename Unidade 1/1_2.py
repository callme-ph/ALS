# 
# MAQUINA DE ESTADOS FINITOS DA ATIVIDADE
#

def TTE(entrada, estadoAtual):
    print("Entrada recebida pelo TTE: ", entrada)
    print("Estado atual recebido pelo TTE: ", estadoAtual)

    if entrada == 0:
        if estadoAtual == 0:
            proxEstado = 1;
        elif estadoAtual == 1 or estadoAtual == 2:
            proxEstado = 2;
    
    elif entrada == 1:
        if estadoAtual == 0 or estadoAtual == 2:
            proxEstado = 0;
        elif estadoAtual == 1:
            proxEstado = 1;

    else:
        print(f'\nValor de entrada ({entrada}) inválido.');

    return proxEstado;

def VS(estadoAtual):
    if estadoAtual == 1 or estadoAtual == 2:
        saida = 1;
    elif estadoAtual == 0:
        saida = 0;
    else:
        print(f'Estado recebido inválido ({estadoAtual})')
        saida = -1;

    return saida;

def main():

    estadoAtual = 0;
    print("Estado inicial: ", estadoAtual);
    
    while(True):
        print("Digite a entrada ( 0 ou 1 ): ");
        entrada = input();
        
        if( entrada == 'r' ):
            print(" SINAL DE RESET ")
            estadoAtual = 0;
            saidaDoEstado = 0;
            print(" ESTADO E SAIDA RESTAURADOS: ")
            print(f' Estado: {estadoAtual} ')
            print(f' Saida: {saidaDoEstado}')

            continue;
        
        elif(int(entrada) != 1 and int(entrada) != 0):
            print("ERRO: Entrada inválida, digite o valor 1 ou 0 \n");
            continue;
            
        estadoAtual = TTE(int(entrada), estadoAtual)
        print("Estado atualizado: ", estadoAtual);
        saidaDoEstado = VS(estadoAtual);
        print(f'Saída do estado atual: {saidaDoEstado} \n')

if __name__ == "__main__":
    main()