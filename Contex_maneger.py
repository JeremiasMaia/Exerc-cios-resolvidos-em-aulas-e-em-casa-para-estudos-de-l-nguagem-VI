#Problema: Gerenciar recursos externos (como ficheiros ou conexões de rede) de forma segura,
# garantindo que sejam abertos e fechados corretamente, mesmo em caso de erros.

class GerenciadorArquivo:
    def __init__(self, nome_arquivo, modo):
        self.nome_arquivo = nome_arquivo
        self.modo = modo
        self.arquivo = None

    def __enter__(self):  # Chamado ao entrar no bloco 'with'
        print(f"Abrindo arquivo: {self.nome_arquivo} no modo {self.modo}")
        self.arquivo = open(self.nome_arquivo, self.modo)
        return self.arquivo

    def __exit__(self, exc_type, exc_val, exc_tb):  # Chamado ao sair do bloco 'with'
        if self.arquivo:
            print(f"Fechando arquivo: {self.nome_arquivo}")
            self.arquivo.close()
        if exc_type:
            print(f"Ocorreu uma exceção: {exc_type.__name__}: {exc_val}")
        # Retornar False propaga a exceção, True a suprime
        return False


# Exemplo de uso com sucesso
print("\n--- Context Manager Personalizado (Sucesso) ---")
with GerenciadorArquivo("meu_log.txt", "w") as f:
    f.write("Esta é a primeira linha.\n")
    f.write("Esta é a segunda linha.\n")

# Exemplo de uso com exceção
print("\n--- Context Manager Personalizado (Com Exceção) ---")
try:
    with GerenciadorArquivo("outro_log.txt", "w") as f:
        f.write("Linha antes do erro.\n")
        raise ValueError("Erro simulado dentro do bloco with!")
        f.write("Esta linha nunca será escrita.\n")
except ValueError as e:
    print(f"Capturado fora do bloco with: {e}")

# Verificar conteúdo dos arquivos
with open("meu_log.txt", "r") as f:
    print("\nConteúdo de meu_log.txt:")
    print(f.read())


