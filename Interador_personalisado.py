#Problema: Criar uma classe que represente uma sequência numérica personalizada e que possa
#ser iterada diretamente com um loop for.

class SequenciaNumerica:
    def __init__(self, inicio, fim, passo=1):
        self.inicio = inicio
        self.fim = fim
        self.passo = passo
        self._current = inicio  # Estado interno para a iteração

    def __iter__(self):  # Torna o objeto iterável
        self._current = self.inicio  # Reinicia o iterador a cada nova iteração
        return self

    def __next__(self):  # Define como o próximo item é obtido
        if self._current < self.fim:
            valor = self._current
            self._current += self.passo
            return valor
        else:
            raise StopIteration  # Sinaliza o fim da iteração

    def __len__(self):
        if self.passo == 0:
            return 0
        return max(0, (self.fim - self.inicio + self.passo - 1) // self.passo)

    def __getitem__(self, index):
        if isinstance(index, slice):
            # Lidar com fatiamento (slice)
            start = index.start if index.start is not None else 0
            stop = index.stop if index.stop is not None else self.__len__()
            step = index.step if index.step is not None else 1

            # Calcular os valores do slice
            valores = []
            for i in range(start, stop, step):
                if i < 0 or i >= self.__len__():
                    raise IndexError("Índice fora do limite")
                valores.append(self.inicio + i * self.passo)
            
            if valores:
                # Corrigido o primeiro argumento para passar o valor inicial numérico correto do slice
                return SequenciaNumerica(valores[0], valores[-1] + self.passo, self.passo)
            else:
                return SequenciaNumerica(0, 0)
        else:
            # Lidar com acesso por índice único
            if index < 0 or index >= self.__len__():
                raise IndexError("Índice fora do limite")
            return self.inicio + index * self.passo

print("=== Configuração da Sequência Numérica ===")
try:
    # Recolha dos dados do utilizador
    user_inicio = int(input("Digite o valor de INÍCIO: "))
    user_fim = int(input("Digite o valor de FIM: "))
    user_passo = int(input("Digite o PASSO (padrão é 1): ") or 1)

    # Criação da sequência com os dados introduzidos
    seq = SequenciaNumerica(user_inicio, user_fim, user_passo)

    print("\n--- Iterador Personalizado ---")
    print("Iterando com for:")
    for num in seq:
        print(num, end=" ")
    print()

    print(f"Comprimento da sequência: {len(seq)}")
    
    # Exemplo de acesso por índice seguro com base no tamanho gerado
    if len(seq) > 2:
        print(f"Acessando por índice: seq[2] = {seq[2]}")
        
        # Testando fatiamento (slice)
        seq_slice = seq[1:4]
        print("Fatiamento seq[1:4]: ", end="")
        for num in seq_slice:
            print(num, end=" ")
        print()
    else:
        print("Sequência muito curta para testar índice [2] ou fatiamento [1:4].")

except ValueError:
    print("\nErro: Por favor, introduza apenas números inteiros válidos.")
