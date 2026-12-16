# OBJETO ABSTRATO

class Notificacao:
    def __init__(self, horario=14, tipo='audio', estado='fechado'):
        # Atributos 
        self.horario = horario
        self.tipo = tipo
        self.estado = estado

    # Métodos
    def abrir(self):
        if self.estado == 'fechado':
            self.estado = 'aberto'
            return "Notificação aberta"
        elif self.estado == 'aberto':
            return 'A notificação já está aberta'
        else:
            return 'O estado está vazio'

    def apagar(self):
        if self.estado == 'aberto':
            self.estado = 'apagar'
            return "A notificação foi apagada"
        elif self.estado == 'fechado':
             self.estado = 'aberto'
             return "A notificação está aberta"
        else:
            return 'O estado está vazio'

not1 = Notificacao(13, 'audio', 'fechado')
print(not1.abrir())

not2 = Notificacao(16, 'sms', 'aberto')
print(not2.apagar())


# OBS: Quando a notificação for aberta ela teria que ter dois tipos de métodos (apagar ou arquivar)