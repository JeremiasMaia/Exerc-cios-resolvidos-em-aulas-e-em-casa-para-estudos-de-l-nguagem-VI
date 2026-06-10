#Problema: Implementar o algoritmo de Busca em Largura (BFS) para encontrar o caminho
#mais curto entre dois nós em um grafo não ponderado.

from collections import deque


class GrafoBFS:
    def __init__(self):
        self._adjacencia = {}

    def adicionar_aresta(self, u, v, direcionado=False):
        if u not in self._adjacencia:
            self._adjacencia[u] = []
        if v not in self._adjacencia:
            self._adjacencia[v] = []
        self._adjacencia[u].append(v)
        if not direcionado:
            self._adjacencia[v].append(u)

    def bfs_caminho_mais_curto(self, inicio, fim):
        if inicio not in self._adjacencia or fim not in self._adjacencia:
            return None  # Nós não existem no grafo

        fila = deque([(inicio, [inicio])])  # (nó_atual, caminho_ate_aqui)
        visitados = {inicio}

        while fila:
            no_atual, caminho = fila.popleft()

            if no_atual == fim:
                return caminho

            for vizinho in self._adjacencia.get(no_atual, []):
                if vizinho not in visitados:
                    visitados.add(vizinho)
                    fila.append((vizinho, caminho + [vizinho]))

        return None  # Caminho não encontrado


# Exemplo de uso
g_bfs = GrafoBFS()
g_bfs.adicionar_aresta("A", "B")
g_bfs.adicionar_aresta("A", "C")
g_bfs.adicionar_aresta("B", "D")
g_bfs.adicionar_aresta("C", "E")
g_bfs.adicionar_aresta("D", "E")
g_bfs.adicionar_aresta("D", "F")
g_bfs.adicionar_aresta("E", "G")
g_bfs.adicionar_aresta("F", "G")

print("\n--- Busca em Largura (BFS) ---")
caminho = g_bfs.bfs_caminho_mais_curto("A", "G")
print(f"Caminho mais curto de A para G: {caminho}")

caminho2 = g_bfs.bfs_caminho_mais_curto("B", "G")
print(f"Caminho mais curto de B para G: {caminho2}")

caminho3 = g_bfs.bfs_caminho_mais_curto("A", "Z")
print(f"Caminho mais curto de A para Z: {caminho3}")
