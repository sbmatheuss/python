class Carro:
    def __init__(self, marca, modelo):
        self.marca = marca
        self.modelo = modelo
        self.velocidade = 0

    def acelerar(self, valor):
        self.velocidade += valor
 
    def frear(self, valor):
        self.velocidade -= valor

    def mostrar(self):
        return f" {self.marca} {self.modelo} está a {self.velocidade} km/h"

c1 = Carro("Fiat", "Uno")
c2 = Carro("Honda", "Civic")

c1.acelerar(30)
c1.frear(20)

c2.acelerar(80)

print(c1.mostrar())
print(c2.mostrar())