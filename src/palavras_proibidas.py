class PalavrasProibidas:
    def __init__(self):
        self.palavras = []

    def carregar(self, caminho):
        try:
            with open(caminho, "r", encoding="utf-8") as f:
                for linha in f:
                    palavra = linha.strip().lower()
                    if palavra != "":
                        self.palavras.append(palavra)
        except:
            print("Aviso: não foi possível carregar palavras proibidas.")

    def guardar(self, caminho):
        try:
            with open(caminho, "w", encoding="utf-8") as f:
                for p in self.palavras:
                    f.write(p + "\n")
        except:
            print("Erro ao guardar palavras proibidas.")

    def adicionar_palavra(self, palavra, caminho):
        palavra = palavra.strip().lower()
        if palavra == "":
            print("Palavra vazia.")
            return
        if palavra in self.palavras:
            print("A palavra já existe.")
            return
        self.palavras.append(palavra)
        self.guardar(caminho)
        print("Palavra adicionada.")

    def remover_palavra(self, palavra, caminho):
        palavra = palavra.strip().lower()
        if palavra not in self.palavras:
            print("A palavra não existe.")
            return
        self.palavras.remove(palavra)
        self.guardar(caminho)
        print("Palavra removida.")

    def listar(self):
        if len(self.palavras) == 0:
            print("Não existem palavras proibidas.")
            return
        print("Palavras proibidas:")
        for p in self.palavras:
            print("- " + p)

    def analisar_texto(self, texto):
        encontradas = []
        conteudo = (texto.titulo + " " + texto.corpo).lower()
        palavras_texto = conteudo.split()
        for p in self.palavras:
            contador = 0
            for palavra in palavras_texto:
                if p in palavra:  # simples, contém
                    contador = contador + 1
            if contador > 0:
                encontradas.append((p, contador))
        return encontradas
