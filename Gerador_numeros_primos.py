def is_primo(n):
    if n < 2:
        return False
    for i in range(2, int(n**0.5) + 1):
        if n % i == 0:
            return False
    return True


def gerador_primos(limite):
    num = 2
    while num <= limite:
        if is_primo(num):
            yield num
        num += 1

print("\n=== Gerador de Números Primos ===")
try:
    # Solicita o limite ao utilizador e converte para número inteiro
    limite_usuario = int(input("Até que número deseja gerar a lista de primos? "))

    if limite_usuario < 2:
        print("Não existem números primos abaixo de 2.")
    else:
        print(f"\nPrimos até {limite_usuario}:")
        
        # Iterando diretamente sobre o gerador
        for primo in gerador_primos(limite_usuario):
            print(primo, end=" ")
        print()  # Quebra de linha final

except ValueError:
    print("\nErro: Por favor, introduza apenas números inteiros válidos.")
