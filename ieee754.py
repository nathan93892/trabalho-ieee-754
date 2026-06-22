def calcular_epsilon_da_maquina():
    # Começamos o teste com o número 1.0
    epsilon = 1.0
    
    # O laço roda enquanto o computador conseguir somar 1.0 + epsilon
    # e perceber que o resultado é maior do que 1.0 sozinho.
    while (1.0 + epsilon) > 1.0:
        # Guarda o último valor que o computador conseguiu entender
        epsilon_anterior = epsilon
        # Divide o valor por 2 para deixar ele ainda menor
        epsilon = epsilon / 2
        
    # Quando o laço para, significa que o número ficou pequeno demais para a memória.
    # Então, retornamos o último valor que funcionou.
    return epsilon_anterior


def demonstrar_erro_pratico():
    print("-" * 60)
    print("TESTE PRÁTICO DO ERRO DE ARREDONDAMENTO:")
    print("-" * 60)
    
    # Na matemática normal, 0.1 + 0.2 é exatamente igual a 0.3
    soma_humana = 0.3
    soma_computador = 0.1 + 0.2
    
    print(f"Resultado que a gente espera: {soma_humana}")
    print(f"Resultado que o computador dá: {soma_computador}")
    
    # Faz um teste para ver se o computador acha os dois números iguais
    if soma_computador == soma_humana:
        print("Resultado: As duas somas são iguais!")
    else:
        print("Resultado: O computador errou por causa do limite de bits!")
    print("-" * 60)


# Executa os testes na tela
if __name__ == "__main__":
    print("INICIANDO OS TESTES...\n")
    
    meu_epsilon = calcular_epsilon_da_maquina()
    print(f"O Épsilon da Máquina encontrado foi: {meu_epsilon}\n")
    
    demonstrar_erro_pratico()