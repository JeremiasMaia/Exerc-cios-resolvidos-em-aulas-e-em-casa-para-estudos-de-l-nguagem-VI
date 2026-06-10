from collections import deque


class SimuladorRede:

    def __init__(self):
        self._adjacencia = {}

    def adicionar_conexao(self, u, v):
        if u not in self._adjacencia:
            self._adjacencia[u] = []
        if v not in self._adjacencia:
            self._adjacencia[v] = []

        # Adiciona bidirecionalmente (Grafo não-direcionado)
        if v not in self._adjacencia[u]:
            self._adjacencia[u].append(v)
        if u not in self._adjacencia[v]:
            self._adjacencia[v].append(u)

    def encontrar_rota(self, inicio, fim):
        if inicio not in self._adjacencia or fim not in self._adjacencia:
            return None

        fila = deque([(inicio, [inicio])])
        visitados = {inicio}

        while fila:
            no_atual, caminho = fila.popleft()

            if no_atual == fim:
                return caminho

            for vizinho in self._adjacencia.get(no_atual, []):
                if vizinho not in visitados:
                    visitados.add(vizinho)
                    fila.append((vizinho, caminho + [vizinho]))
        return None

    def exibir_mapa(self):
        return self._adjacencia

rede = SimuladorRede()

# Conexões pré-carregadas por padrão para facilitar os testes iniciais do utilizador
rede.adicionar_conexao("Luanda", "Benguela")
rede.adicionar_conexao("Benguela", "Huambo")
rede.adicionar_conexao("Luanda", "Malanje")

while True:
    print("\n" + "=" * 30)
    print("    SIMULADOR DE ROTAS (BFS)")
    print("=" * 30)
    print("1. Adicionar Nova Conexão (Ponto A <-> Ponto B)")
    print("2. Visualizar Mapa de Conexões Existentes")
    print("3. Calcular Rota Mais Curta")
    print("4. Sair")

    opcao = input("\nEscolha uma opção (1-4): ").strip()

    if opcao == "1":
        ponto_a = input("Nome do Ponto A (Ex: Cidade/Pessoa): ").strip()
        ponto_b = input("Nome do Ponto B: ").strip()
        if ponto_a and ponto_b:
            rede.adicionar_conexao(ponto_a, ponto_b)
            print(f"\n[Sucesso] Conexão estabelecida entre '{ponto_a}' e '{ponto_b}'.")
        else:
            print("\n[Erro] Os nomes dos pontos não podem ficar vazios.")

    elif opcao == "2":
        mapa = rede.exibir_mapa()
        if not mapa:
            print("\nNenhuma conexão registada.")
        else:
            print("\n--- Mapa de Conexões ---")
            for local, conexoes in mapa.items():
                print(f"{local} está conectado a: {', '.join(conexoes)}")

    elif opcao == "3":
        partida = input("Ponto de Partida: ").strip()
        destino = input("Ponto de Destino: ").strip()

        rota = rede.encontrar_rota(partida, destino)

        if rota:
            print(f"\n[Rota Encontrada]: {' -> '.join(rota)}")
            print(f"Total de conexões/saltos: {len(rota) - 1}")
        else:
            print(
                f"\n[Aviso] Não foi possível encontrar uma rota entre '{partida}' e '{destino}'."
            )

    elif opcao == "4":
        print("\nA encerrar o simulador de rotas. Boa viagem!")
        break
    else:
        print("\n[Erro] Opção inválida.")
