class Filme():
    def __init__(self, titulo, descricao, arquivo_video):
        print(titulo)
        print(descricao)
        print(arquivo_video)

    def assistir_filme(self):
        duracao = self.calcular_duracao_filme()
        print("Dar play no arquivo de video do filme que tem", duracao, "minutos de duração")

    def calcular_duracao_filme(self):
        # varios comandos pra calcular a duração do filme
        return 130

filme1 = Filme(titulo="Não olhe para cima", descricao="Filme de meteoros e fim do mundo", arquivo_video="nao_olhe_para_cima.mp4")