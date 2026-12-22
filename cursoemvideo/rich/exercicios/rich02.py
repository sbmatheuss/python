# testando o erro organizado com o traceback
from rich.traceback import install
install(show_locals=True)

def media(notas):
    total = sum(notas)
    return total / len(notas)

media([])