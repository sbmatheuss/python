from rich.traceback import install


class Produto:
    def __init__(self, nome, preco):
        # Atributos
        self.nome = nome
        self.preco = preco

    # Métodos
    def etiqueta(self):
        print (f"Preço do produto R${self.preco:,.2f}")

p1 = Produto("iPhone 17 Pro Max", 25_000.85)
p2 = Produto("Notebook Gamer", 8_000)

p1.etiqueta()
p2.etiqueta()