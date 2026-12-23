from rich.traceback import install
install()
from rich.panel import Panel
from rich import print

class Produto:
    def __init__(self, nome, preco):
        # Atributos
        self.nome = nome
        self.preco = preco

    # Métodos
    def etiqueta(self):

        caixa = Panel(f"{self.nome} {self.preco:.2f}", title="Produto", width=30)
        print(caixa)

p1 = Produto("iPhone 17 Pro Max", 25_000.85)
p2 = Produto("Notebook Gamer", 8_000)

p1.etiqueta()
p2.etiqueta()
