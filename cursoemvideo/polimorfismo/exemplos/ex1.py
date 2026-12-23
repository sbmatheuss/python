class Animal:
    def __init__(self, nome):
        self.nome = nome

    def dormir(self):
        print(f"{self.nome} está dormindo")

    def emitir_som(self):
        print("Som genérico")


class Cachorro(Animal):
    def __init__(self, nome, raca):
        super().__init__(nome)
        self.raca = raca

    def emitir_som(self):
        print("Au au!")


rex = Cachorro("Rex", "Labrador")
rex.dormir()
rex.emitir_som()