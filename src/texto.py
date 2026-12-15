class Texto:
    def __init__(self, id_texto, nome_ficheiro, titulo, corpo):
        self.id = id_texto
        self.nome_ficheiro = nome_ficheiro
        self.titulo = titulo
        self.corpo = corpo
        self.tamanho = len(corpo)

    def __str__(self):
        return str(self.id) + " | " + self.nome_ficheiro + " | " + self.titulo
