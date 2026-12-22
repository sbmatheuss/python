
class Funcionario:
    def __init__(self, nome, setor, cargo):
        # Atributos
        self.nome = nome
        self.setor = setor
        self.cargo = cargo

    def apresentar(self):
        return f"Meu nome é {self.nome} sou do setor de {self.setor} e sou {self.cargo}"

c1 = Funcionario("Maria", "Administração", "Diretora")
print(c1.apresentar())

c2 = Funcionario("Pedro", "TI", "Programador")
print(c2.apresentar())