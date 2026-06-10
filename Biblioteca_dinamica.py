class ItemBiblioteca:

    def __init__(self, titulo, autor_ou_editora, ano_publicacao):
        self.titulo = titulo
        self.autor_ou_editora = autor_ou_editora
        self.ano_publicacao = ano_publicacao
        self.disponivel = True

    def emprestar(self):
        if self.disponivel:
            self.disponivel = False
            print(f"\n[Sucesso] '{self.titulo}' emprestado com sucesso!")
        else:
            print(f"\n[Erro] '{self.titulo}' não está disponível de momento.")

    def devolver(self):
        if not self.disponivel:
            self.disponivel = True
            print(f"\n[Sucesso] '{self.titulo}' devolvido com sucesso!")
        else:
            print(f"\n[Aviso] '{self.titulo}' já se encontra na biblioteca.")

    def exibir_detalhes(self):
        status = "Disponível" if self.disponivel else "Emprestado"
        print(f"Título: {self.titulo}")
        print(f"Autor/Editora: {self.autor_ou_editora}")
        print(f"Ano: {self.ano_publicacao}")
        print(f"Status: {status}")


class Livro(ItemBiblioteca):

    def __init__(self, titulo, autor, ano_publicacao, isbn):
        super().__init__(titulo, autor, ano_publicacao)
        self.isbn = isbn

    def exibir_detalhes(self):
        super().exibir_detalhes()
        print(f"ISBN: {self.isbn}")


class Revista(ItemBiblioteca):

    def __init__(self, titulo, editora, ano_publicacao, numero_edicao):
        super().__init__(titulo, editora, ano_publicacao)
        self.numero_edicao = numero_edicao

    def exibir_detalhes(self):
        super().exibir_detalhes()
        print(f"Edição: {self.numero_edicao}")

itens_biblioteca = {}

while True:
    print("\n" + "=" * 30)
    print("      SISTEMA DA BIBLIOTECA")
    print("=" * 30)
    print("1. Cadastrar Livro")
    print("2. Cadastrar Revista")
    print("3. Listar Itens do Catálogo")
    print("4. Emprestar um Item")
    print("5. Devolver um Item")
    print("6. Sair")

    opcao = input("\nEscolha uma opção (1-6): ").strip()

    if opcao == "1":
        titulo = input("Título do Livro: ")
        autor = input("Autor: ")
        try:
            ano = int(input("Ano de Publicação: "))
            isbn = input("ISBN: ")
            itens_biblioteca[titulo.lower()] = Livro(titulo, autor, ano, isbn)
            print(f"\nLivro '{titulo}' adicionado!")
        except ValueError:
            print("\n[Erro] Ano inválido. Operação cancelada.")

    elif opcao == "2":
        titulo = input("Título da Revista: ")
        editora = input("Editora: ")
        try:
            ano = int(input("Ano de Publicação: "))
            edicao = input("Número da Edição: ")
            itens_biblioteca[titulo.lower()] = Revista(
                titulo, editora, ano, edicao
            )
            print(f"\nRevista '{titulo}' adicionada!")
        except ValueError:
            print("\n[Erro] Ano inválido. Operação cancelada.")

    elif opcao == "3":
        if not itens_biblioteca:
            print("\nA biblioteca está vazia.")
        else:
            print("\n--- Catálogo Atual ---")
            for item in itens_biblioteca.values():
                item.exibir_detalhes()
                print("-" * 20)

    elif opcao in ["4", "5"]:
        acao = "emprestar" if opcao == "4" else "devolver"
        busca = input(f"Digite o título do item que deseja {acao}: ").lower()

        if busca in itens_biblioteca:
            if opcao == "4":
                itens_biblioteca[busca].emprestar()
            else:
                itens_biblioteca[busca].devolver()
        else:
            print("\n[Erro] Item não encontrado no catálogo.")

    elif opcao == "6":
        print("\nA fechar o sistema. Até breve!")
        break
    else:
        print("\n[Erro] Opção inválida.")
