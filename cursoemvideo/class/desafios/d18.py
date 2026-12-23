from rich.panel import Panel
from rich import print

class Churrasco:
    def __init__(self, qtd_pessoas):
        # Atributos
        self.qtd_pessoas = qtd_pessoas
        self.preco_carne = 82.40
        self.consumo_carne = 400

        # Métodos
    def analisar(self):
        kg = self.qtd_pessoas * self.consumo_carne / 1000
        custo_tot =  kg * self.preco_carne
        val_por_pessoa = custo_tot / self.qtd_pessoas
        caixa = Panel( 
                      f"Cada participante comerá {self.consumo_carne}kg e cada Kg custa {self.preco_carne}\n"
                      f"Recomendo comprar {kg}Kg de carne\n"
                      f"O custo total será de R${custo_tot}\n"
                      f"Cada pessoa pagará R${val_por_pessoa} para participar", 
                      title="Churrasco dos Amigos"
                      )
        print(caixa)

        

c1 = Churrasco(15)
c1.analisar()