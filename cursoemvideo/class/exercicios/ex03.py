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
        return f"Conta {self.id} - {self.titular}"

    def extrato(self):
        # texto com uma finalidade específica
        return f"EXTRATO\nTitular: {self.titular}\nSaldo: R$ {self.saldo:.2f}"
    


c1 = ContaBancaria(112, "Gustavo", 3000)
print(c1)
print(c1.extrato())