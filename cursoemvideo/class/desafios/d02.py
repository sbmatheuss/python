# OBJETO CONCRETO
class Janela:
    def __init__(self, tamanho=80, cor="marrom", estado=""): # Método Construtor
        # Atributos
        self.tamanho = tamanho
        self.cor = cor
        self.estado = estado

    # Métodos
    def abrir(self):
        if self.estado == "fechada":
            self.estado = "aberta"
            return "Janela foi aberta"
        elif self.estado == "aberta":
            return "A janela já se encontra aberta"
        else:
            return "O estado se encontra vazio"    

    def fechar(self):
        if self.estado == "aberta":
            self.estado = "fechada"
            return "Janela foi fechada"
        elif self.estado == "fechada":
            return "A janela já se encontra fechada"
        else: 
            return "O estado se encontra vazio"
    

j1 = Janela(120, "preto", "fechada")
print(j1.abrir())

j2 = Janela(90, "amarelo", "aberta")
print(j2.fechar())

j3 = Janela(50, "azul", "")
print(j3.abrir())