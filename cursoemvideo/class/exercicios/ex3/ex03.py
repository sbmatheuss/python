from rich import print
from rich import inspect
class ContaBancaria:
    """
    Cria uma conta bancária e permite fazer saques e depósitos
    """
    def __init__(self, id, nome, saldo = 0):
        self.id = id
        self.titular = nome
        self.saldo = saldo

    def __str__(self):
        # representação geral do objeto
        print (f"Conta {self.id} criada com sucesso. Saldo atual de R${self.saldo:,.2f} de saldo")

   
    def depositar(self, valor):
        self.saldo += valor
        return(f"Depósito de R${valor:,.2f} autorizado na conta {self.id}")

    def sacar(self, valor):
        if valor > self.saldo:
            print(f"Saque NEGADO de R${valor:,.2f} na conta {self.id}")
        else:
            self.saldo -= valor
            print(f"Saque de R${valor:,.2f} autorizado na conta {self.id}: SALDO INSUFICIENTE")


c1 = ContaBancaria(112, "Gustavo", 3000)
inspect(c1)