LIMITE_MUITO_POSITIVO = 3
LIMITE_MUITO_NEGATIVO = -3

class AnaliseSentimento:

    def __init__(self, caminho):
        self.__palavras_positivas = {}
        self.__palavras_negativas = {}
        self.__palavras_negacao = []
        self.__caminho = caminho

    def __str__(self):
        return (str(len(self.__palavras_positivas)) + " palavras positivas, "
                + str(len(self.__palavras_negativas)) + " negativas e "
                + str(len(self.__palavras_negacao)) + " de negação")

    def get_palavras_positivas(self):
        return self.__palavras_positivas

    def get_palavras_negativas(self):
        return self.__palavras_negativas

    def get_palavras_negacao(self):
        return self.__palavras_negacao

    def set_palavras_positivas(self, palavras):
        self.__palavras_positivas = palavras

    def set_palavras_negativas(self, palavras):
        self.__palavras_negativas = palavras

    def set_palavras_negacao(self, palavras):
        self.__palavras_negacao = palavras

    def carregar(self):
        try:
            with open(self.__caminho, "r", encoding="utf-8-sig") as ficheiro:
                linhas = ficheiro.readlines()
        except FileNotFoundError:
            print("Aviso: o léxico de análise de sentimento não existe.")
            return
        except UnicodeDecodeError:
            print("Aviso: o léxico de análise de sentimento não está em UTF-8 e não foi lido.")
            return
        except OSError:
            print("Aviso: não foi possível abrir o léxico de análise de sentimento.")
            return

        positivas = {}
        negativas = {}
        negacao = []
        tipo = ""
        for linha in linhas:
            linha = linha.strip().lower()
            if linha == "":
                continue
            if linha.startswith("palavras positivas"):
                tipo = "positivas"
            elif linha.startswith("palavras negativas"):
                tipo = "negativas"
            elif linha.startswith("palavras de nega"):
                tipo = "negacao"
            elif tipo == "negacao":
                negacao.append(linha)
            else:
                partes = linha.split(":")
                try:
                    palavra = partes[0].strip()
                    pontuacao = int(partes[1])
                except (IndexError, ValueError):
                    print("Aviso: linha ignorada no léxico de sentimento: " + linha)
                    continue
                if tipo == "positivas":
                    positivas[palavra] = pontuacao
                elif tipo == "negativas":
                    negativas[palavra] = pontuacao

        self.set_palavras_positivas(positivas)
        self.set_palavras_negativas(negativas)
        self.set_palavras_negacao(negacao)

    def calcular_pontuacao(self, texto):
        total = 0
        for frase in texto.separar_frases():
            negacoes = 0
            for palavra in frase:
                pontuacao = 0
                if palavra in self.__palavras_negacao:
                    negacoes = negacoes + 1
                elif palavra in self.__palavras_positivas:
                    pontuacao = self.__palavras_positivas[palavra]
                elif palavra in self.__palavras_negativas:
                    pontuacao = self.__palavras_negativas[palavra]

                if pontuacao != 0:
                    if negacoes % 2 == 1:
                        pontuacao = pontuacao * -1
                    total = total + pontuacao
                    negacoes = 0
        return total

    def classificar(self, pontuacao):
        if pontuacao >= LIMITE_MUITO_POSITIVO:
            return "Muito positivo"
        elif pontuacao > 0:
            return "Positivo"
        elif pontuacao == 0:
            return "Neutro"
        elif pontuacao > LIMITE_MUITO_NEGATIVO:
            return "Negativo"
        else:
            return "Muito negativo"

    def analisar_sentimento(self, texto):
        pontuacao = self.calcular_pontuacao(texto)
        return self.classificar(pontuacao), pontuacao
