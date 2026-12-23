"""Classe que representa um texto carregado de um ficheiro .txt."""

# Sinais que separam frases (uma negação só tem efeito até ao próximo sinal).
SINAIS_DE_SEPARACAO = ".,;:!?…–—"


class Texto:
    """Guarda os dados de um texto: id, nome do ficheiro, título, corpo e tamanho."""

    def __init__(self, id_texto, nome_ficheiro, titulo, corpo):
        self.__id = id_texto
        self.__nome_ficheiro = nome_ficheiro
        self.__titulo = titulo
        self.__corpo = corpo
        self.__tamanho = len(corpo)

    def __str__(self):
        """Formato de todas as listagens: <ID> | <Nome do ficheiro> | <Título>."""
        return str(self.__id) + " | " + self.__nome_ficheiro + " | " + self.__titulo

    # ----- Getters -----

    def get_id(self):
        return self.__id

    def get_nome_ficheiro(self):
        return self.__nome_ficheiro

    def get_titulo(self):
        return self.__titulo

    def get_corpo(self):
        return self.__corpo

    def get_tamanho(self):
        return self.__tamanho

    # ----- Setters -----
    # O id não tem setter porque identifica o texto e não deve mudar.
    # O tamanho também não, porque é sempre calculado a partir do corpo.

    def set_nome_ficheiro(self, nome_ficheiro):
        self.__nome_ficheiro = nome_ficheiro

    def set_titulo(self, titulo):
        self.__titulo = titulo

    def set_corpo(self, corpo):
        self.__corpo = corpo
        self.__tamanho = len(corpo)

    # ----- Análise -----

    def separar_frases(self):
        """Divide o título e o corpo em frases, e cada frase em palavras.

        Devolve uma matriz (lista de listas): cada linha é uma frase e cada
        elemento é uma palavra em minúsculas e sem pontuação.
        """
        conteudo = self.__titulo + ".\n" + self.__corpo

        # Só ficam letras, algarismos e hífenes. Os sinais de separação passam
        # todos a ponto final e o resto (aspas, parênteses...) passa a espaço.
        limpo = ""
        for caracter in conteudo.lower():
            if caracter.isalnum() or caracter == "-":
                limpo = limpo + caracter
            elif caracter in SINAIS_DE_SEPARACAO:
                limpo = limpo + "."
            else:
                limpo = limpo + " "

        frases = []
        for frase in limpo.split("."):
            palavras = []
            for palavra in frase.split():
                palavra = palavra.strip("-")  # travessões colados, como em "-Olá"
                if palavra != "":
                    palavras.append(palavra)
            if len(palavras) > 0:
                frases.append(palavras)
        return frases
