# 1. CLASSE BASE (ABSTRAÇÃO E ENCAPSULAMENTO)
class ItemAcervo:
    def __init__(self, titulo: str):
        # Parte 1: Torne o atributo 'disponivel' privado usando __ antes do nome
        self.titulo = titulo
        self.disponivel = True

    def emprestar(self):
        # Parte 2: Se estiver disponível, mude para False e imprima: "[titulo] emprestado!"
        # Se não estiver, imprima: "[titulo] indisponível."
        if self.__disponivel:
            self.__disponivel = False
            print(f"{self.titulo} emprestado!")
        else:
            print(f"{self.titulo} indisponível.")

    def devolver(self):
        self.__disponivel = True
        print(f"{self.titulo} devolvido!")

    def exibir_detalhes(self):
        # Abstração nativa: obriga as classes filhas a sobrescreverem este método
        raise NotImplementedError("As classes filhas devem implementar exibir_detalhes()")


# 2. CLASSES FILHAS (HERANÇA E POLIMORFISMO)
# Parte 3: Faça 'Livro' herdar de 'ItemAcervo' e chame super().__init__(titulo) no construtor
class Livro(ItemAcervo):
    def __init__(self, titulo: str, autor: str):
        self.autor = autor

    # parte 4: Implemente exibir_detalhes() imprimindo: "Livro: [titulo] - Autor: [autor]"
    def exibir_detalhes(self):
        print(f"Livro: {self.titulo} - Autor: {self.autor}")


# Parte 5: Crie a classe 'Revista' herdando de 'ItemAcervo'.
# Ela deve receber (titulo, edicao) no __init__ e imprimir "Revista: [titulo] - Edição [edicao]" no exibir_detalhes()
class Revista :
    def __init__(self, titulo: str, edicao: int):
        super().__init__(titulo)
        self.edicao = edicao
    def exibir_detalhes(self):
        print(f"Revista: {self.titulo} - Edição {self.edicao}")
        
 

# 3. TESTES (NÃO ALTERE, APENAS DESCOMENTE A REVISTA NO FINAL)
if __name__ == "__main__":
    livro = Livro("Clean Code", "Robert Martin")
    livro.emprestar()  # Deve emprestar
    livro.emprestar()  # Deve avisar que está indisponível
    livro.devolver()

    # Descomente após fazer o TODO 5:
    # revista = Revista("National Geographic", 278)
    # catalogo = [livro, revista]
    # for item in catalogo:
    #     item.exibir_detalhes()