import time


def cache_interativo(func):
    cache_data = {}

    def wrapper(*args):
        if args in cache_data:
            print(f"\n[CACHE HIT] Resultado encontrado na memória instantaneamente!")
            return cache_data[args], True
        else:
            print(
                f"\n[CACHE MISS] Cálculo novo detectado. Processando operação..."
            )
            resultado = func(*args)
            cache_data[args] = resultado
            return resultado, False

    wrapper.obter_historico = lambda: cache_data
    return wrapper


@cache_interativo
def calcular_potencia(base, expoente):
    time.sleep(1.5)  # Simula um processamento pesado propositadamente
    return base**expoente


while True:
    print("\n" + "=" * 30)
    print("   CALCULADORA DE POTÊNCIA")
    print("=" * 30)
    print("1. Calcular Potência (Base^Expoente)")
    print("2. Visualizar Dados em Cache")
    print("3. Sair")

    opcao = input("\nEscolha uma opção (1-3): ").strip()

    if opcao == "1":
        try:
            base = float(input("Digite a base: "))
            expoente = int(input("Digite o expoente (inteiro): "))

            # Executa a função decorada
            resultado, veio_do_cache = calcular_potencia(base, expoente)

            print(f"Resultado de {base} elevado a {expoente} = {resultado}")
            if not veio_do_cache:
                print("(Esta operação demorou 1.5 segundos a calcular)")

        except ValueError:
            print("\n[Erro] Por favor, digite valores numéricos válidos.")

    elif opcao == "2":
        historico = calcular_potencia.obter_historico()
        if not historico:
            print("\nO cache está vazio de momento.")
        else:
            print("\n--- Operações Guardadas no Cache ---")
            for (b, e), res in historico.items():
                print(f"Base: {b} | Expoente: {e} => Resultado: {res}")

    elif opcao == "3":
        print("\nA terminar o programa de cálculo. Adeus!")
        break
    else:
        print("\n[Erro] Opção inválida.")
