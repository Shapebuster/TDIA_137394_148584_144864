"""Classe que faz a análise de sentimento com base em regras e num léxico."""

# Limites a partir dos quais um sentimento é considerado "muito".
LIMITE_MUITO_POSITIVO = 3
LIMITE_MUITO_NEGATIVO = -3


class AnaliseSentimento:
    """Guarda o léxico de sentimento e calcula o sentimento dos textos."""

    def __init__(self, caminho):
        self.__palavras_positivas = {}  # palavra: pontuação (acima de 0)
        self.__palavras_negativas = {}  # palavra: pontuação (abaixo de 0)
        self.__palavras_negacao = []
        self.__caminho = caminho

    def __str__(self):
        """Resumo do léxico carregado."""
        return (str(len(self.__palavras_positivas)) + " palavras positivas, "
                + str(len(self.__palavras_negativas)) + " negativas e "
                + str(len(self.__palavras_negacao)) + " de negação")

    # ----- Getters e setters -----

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

    # ----- Leitura do ficheiro -----

    def carregar(self):
        """Lê o léxico, dividido em palavras positivas, negativas e de negação."""
        try:
            # "utf-8-sig" também aceita ficheiros UTF-8 gravados com BOM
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
        tipo = ""  # secção do ficheiro que está a ser lida
        for linha in linhas:
            linha = linha.strip().lower()
            if linha == "":
                continue
            if linha.startswith("palavras positivas"):
                tipo = "positivas"
            elif linha.startswith("palavras negativas"):
                tipo = "negativas"
            elif linha.startswith("palavras de nega"):  # "negação" ou "negacao"
                tipo = "negacao"
            elif tipo == "negacao":
                negacao.append(linha)
            else:
                # As outras linhas têm o formato "palavra: pontuação"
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

    # ----- Análise dos textos -----

    def calcular_pontuacao(self, texto):
        """Soma a pontuação das palavras do título e do corpo de um texto.

        Uma palavra com um número ímpar de negações antes dela, na mesma frase,
        troca de sinal: "mau" vale -1, mas "não é mau" vale 1.
        """
        total = 0
        for frase in texto.separar_frases():
            negacoes = 0  # negações desde a última palavra com pontuação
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
        """Compara a pontuação total com os limites de cada sentimento."""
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
        """Devolve o sentimento de um texto e a pontuação que lhe deu origem."""
        pontuacao = self.calcular_pontuacao(texto)
        return self.classificar(pontuacao), pontuacao
