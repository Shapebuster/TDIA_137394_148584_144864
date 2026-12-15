class AnaliseSentimento:
    def __init__(self):
        self.positivas = {}
        self.negativas = {}
        self.negacao = []

    def carregar(self, caminho):
        try:
            with open(caminho, "r", encoding="utf-8") as f:
                modo = ""
                for linha in f:
                    linha = linha.strip()
                    if linha == "":
                        continue
                    if linha.startswith("Palavras positivas"):
                        modo = "pos"
                        continue
                    if linha.startswith("Palavras negativas"):
                        modo = "neg"
                        continue
                    if linha.startswith("Palavras de negação") or linha.startswith("Palavras de negacao"):
                        modo = "negacao"
                        continue
                    if modo == "pos" or modo == "neg":
                        partes = linha.split(":")
                        if len(partes) >= 2:
                            palavra = partes[0].strip().lower()
                            try:
                                pont = int(partes[1].strip())
                                if modo == "pos":
                                    self.positivas[palavra] = pont
                                else:
                                    self.negativas[palavra] = pont
                            except:
                                pass
                    elif modo == "negacao":
                        self.negacao.append(linha.lower())
        except:
            print("Aviso: não foi possível carregar análise de sentimento.")

    def analisar(self, texto):
        conteudo = (texto.titulo + " " + texto.corpo).lower()
        palavras = conteudo.split()
        pontuacao = 0
        i = 0
        while i < len(palavras):
            palavra = palavras[i]
            # limpar pontuação simples
            palavra_limpa = palavra.replace(".", "").replace(",", "").replace("!", "").replace("?", "")
            negacoes = 0
            # verificar se a palavra anterior é negação
            if i > 0:
                anterior = palavras[i-1].replace(".", "").replace(",", "")
                if anterior in self.negacao:
                    negacoes = 1
            if palavra_limpa in self.positivas:
                valor = self.positivas[palavra_limpa]
                if negacoes % 2 == 1:
                    valor = valor * -1
                pontuacao = pontuacao + valor
            elif palavra_limpa in self.negativas:
                valor = self.negativas[palavra_limpa]
                if negacoes % 2 == 1:
                    valor = valor * -1
                pontuacao = pontuacao + valor
            i = i + 1
        if pontuacao >= 3:
            return "Muito positivo"
        elif pontuacao >= 1:
            return "Positivo"
        elif pontuacao == 0:
            return "Neutro"
        elif pontuacao >= -2:
            return "Negativo"
        else:
            return "Muito negativo"
