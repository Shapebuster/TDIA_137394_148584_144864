"""Classe que gere o léxico de palavras proibidas."""


class PalavrasProibidas:
    """Lê, altera e grava as palavras proibidas, e procura-as nos textos."""

    def __init__(self, caminho):
        self.__palavras_proibidas = []
        self.__caminho = caminho
        self.__pode_gravar = False  # só passa a True se o ficheiro for bem lido

    def __str__(self):
        """Todas as palavras proibidas, uma por linha."""
        if len(self.__palavras_proibidas) == 0:
            return "Não existem palavras proibidas."
        resultado = "Palavras proibidas:"
        for palavra in self.__palavras_proibidas:
            resultado = resultado + "\n- " + palavra
        return resultado

    # ----- Getters e setters -----

    def get_palavras_proibidas(self):
        return self.__palavras_proibidas

    def set_palavras_proibidas(self, palavras):
        """Guarda as palavras em minúsculas, sem linhas vazias nem repetidas."""
        self.__palavras_proibidas = []
        for palavra in palavras:
            palavra = palavra.strip().lower()
            if palavra != "" and palavra not in self.__palavras_proibidas:
                self.__palavras_proibidas.append(palavra)

    # ----- Leitura e gravação do ficheiro -----

    def carregar(self):
        """Lê o léxico do ficheiro, que tem uma palavra por linha."""
        try:
            # "utf-8-sig" também aceita ficheiros UTF-8 gravados com BOM
            with open(self.__caminho, "r", encoding="utf-8-sig") as ficheiro:
                self.set_palavras_proibidas(ficheiro.readlines())
            self.__pode_gravar = True
        except FileNotFoundError:
            print("Aviso: o léxico de palavras proibidas não existe. "
                  "Será criado quando adicionar uma palavra.")
            self.__pode_gravar = True
        except UnicodeDecodeError:
            print("Aviso: o léxico de palavras proibidas não está em UTF-8 e não foi lido.")
        except OSError:
            print("Aviso: não foi possível abrir o léxico de palavras proibidas.")

    def guardar(self, palavras):
        """Grava as palavras no ficheiro. Devolve True se correu bem."""
        if not self.__pode_gravar:
            # Gravar agora apagava as palavras que não foi possível ler
            print("Erro: o léxico não foi lido no arranque, por isso não é alterado.")
            return False
        try:
            with open(self.__caminho, "w", encoding="utf-8") as ficheiro:
                for palavra in palavras:
                    ficheiro.write(palavra + "\n")
            return True
        except OSError:
            print("Erro: não foi possível gravar o ficheiro de palavras proibidas.")
            return False

    def __atualizar(self, palavras, mensagem):
        """Grava a nova lista e só a passa a usar se ficou no ficheiro."""
        if self.guardar(palavras):
            self.set_palavras_proibidas(palavras)
            print(mensagem)

    # ----- Adicionar, editar e remover -----

    def __palavra_valida(self, palavra):
        """Aceita uma palavra de cada vez, sem espaços nem pontuação."""
        if palavra == "":
            print("Palavra vazia.")
            return False
        if not palavra.replace("-", "").isalnum():
            print("Escreva uma só palavra, sem espaços nem pontuação.")
            return False
        return True

    def adicionar_palavra(self, palavra):
        """Acrescenta uma palavra ao léxico, se ainda não existir."""
        palavra = palavra.strip().lower()
        if not self.__palavra_valida(palavra):
            return
        if palavra in self.__palavras_proibidas:
            print("A palavra já existe.")
            return
        self.__atualizar(self.__palavras_proibidas + [palavra], "Palavra adicionada.")

    def editar_palavra(self, antiga, nova):
        """Troca uma palavra proibida por outra, na mesma posição da lista."""
        antiga = antiga.strip().lower()
        nova = nova.strip().lower()
        if antiga not in self.__palavras_proibidas:
            print("A palavra não existe.")
            return
        if not self.__palavra_valida(nova):
            return
        if nova in self.__palavras_proibidas:
            print("A palavra já existe.")
            return
        palavras = self.__palavras_proibidas.copy()
        palavras[palavras.index(antiga)] = nova
        self.__atualizar(palavras, "Palavra alterada.")

    def remover_palavra(self, palavra):
        """Apaga uma palavra do léxico, se existir."""
        palavra = palavra.strip().lower()
        if palavra not in self.__palavras_proibidas:
            print("A palavra não existe.")
            return
        palavras = self.__palavras_proibidas.copy()
        palavras.remove(palavra)
        self.__atualizar(palavras, "Palavra removida.")

    # ----- Análise dos textos -----

    def analisar_texto(self, texto):
        """Conta as palavras proibidas no título e no corpo de um texto.

        Devolve uma lista de pares (palavra, número de ocorrências), da mais
        frequente para a menos frequente.
        """
        frases = texto.separar_frases()
        encontradas = []
        for palavra in self.__palavras_proibidas:
            ocorrencias = 0
            for frase in frases:
                # count() compara palavras inteiras: "episódio" não conta como "ódio"
                ocorrencias = ocorrencias + frase.count(palavra)
            if ocorrencias > 0:
                encontradas.append((palavra, ocorrencias))
        # Ordena pelo segundo elemento de cada par (as ocorrências)
        encontradas.sort(key=lambda par: par[1], reverse=True)
        return encontradas

    def listar_palavras_proibidas(self, texto):
        """Mostra as palavras proibidas que aparecem num texto."""
        encontradas = self.analisar_texto(texto)
        if len(encontradas) == 0:
            print("Nenhuma palavra proibida encontrada.")
            return
        print("Palavras proibidas encontradas:")
        for palavra, ocorrencias in encontradas:
            print("- " + palavra + ": " + str(ocorrencias))
