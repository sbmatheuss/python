from rich import print
from rich import inspect
class Funcionario:
    # Atributos de Classe
    empresa = "Curso em Video"

    def __init__(self, nome, setor, cargo):
        # Atributos
        self.nome = nome
        self.setor = setor
        self.cargo = cargo

    def apresentar(self) -> str:
        return f":handshake: Meu nome é [blue]{self.nome}[/blue] sou do setor de {self.setor} e sou {self.cargo}"

c1 = Funcionario("Maria", "Administração", "Diretora")
print(c1.apresentar())
# inspect(c1, methods=True)

c2 = Funcionario("Pedro", "TI", "Programador")
print(c2.apresentar())