class ContaBancaria:
    def __init__(self, titular, saldo=0):
        self.titular = titular # atributo de instância
        self.saldo = saldo # atributo de instância

    def depositar(self, valor): # método de instância
        self.saldo += valor

    def extratp(self):
        return f"{self.titular}: R$ {self.saldo:.2f}"

conta1 = ContaBancaria("Ana", 100)
conta2 = ContaBancaria("Bruno")

conta1.depositar(50)
print(conta1.entrato()) # Ana: R$ 150.00
print(conta2.extrato()) # Bruno: R$ 0.00