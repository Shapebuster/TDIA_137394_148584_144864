"""Classe central do sistema: gere os textos e os léxicos."""

import os

from texto import Texto
from palavras_proibidas import PalavrasProibidas
from analise_sentimento import AnaliseSentimento

# Caminhos calculados a partir deste ficheiro, para o programa funcionar
# qualquer que seja a pasta de onde é corrido.
RAIZ = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
PASTA_TEXTOS = os.path.join(RAIZ, "textos")
PASTA_RELATORIOS = os.path.join(RAIZ, "relatorios")
LEXICO_PROIBIDAS = os.path.join(RAIZ, "lexicos", "lexico_palavras_proibidas.txt")
LEXICO_SENTIMENTO = os.path.join(RAIZ, "lexicos", "lexico_analise_sentimento.txt")


class Gestor:
    """Carrega os dados e executa as opções pedidas pelo utilizador."""

    def __init__(self):
        self.__lista_textos = []
        self.__lexico_palavras_proibidas = PalavrasProibidas(LEXICO_PROIBIDAS)
        self.__lexico_analise_sentimento = AnaliseSentimento(LEXICO_SENTIMENTO)

    def __str__(self):
        """Resumo dos dados carregados, mostrado no arranque do programa."""
        proibidas = self.__lexico_palavras_proibidas.get_palavras_proibidas()
        return ("Dados carregados: " + str(len(self.__lista_textos)) + " textos e "
                + str(len(proibidas)) + " palavras proibidas.\n"
                + "Léxico de sentimento: " + str(self.__lexico_analise_sentimento) + ".")

    # ----- Getters -----

    def get_lista_textos(self):
        return self.__lista_textos

    def get_lexico_palavras_proibidas(self):
        return self.__lexico_palavras_proibidas

    def get_lexico_analise_sentimento(self):
        return self.__lexico_analise_sentimento

    # ----- Carregamento dos dados -----

    def carregar_dados(self):
        """Carrega textos e léxicos. Devolve False se não existirem textos."""
        self.__carregar_textos()
        if len(self.__lista_textos) == 0:
            print("Não existem textos. O programa vai terminar.")
            return False
        self.__lexico_palavras_proibidas.carregar()
        self.__lexico_analise_sentimento.carregar()
        return True

    def __carregar_textos(self):
        """Lê todos os ficheiros .txt da pasta de textos."""
        try:
            # Ordenar os nomes garante os mesmos IDs em qualquer computador
            ficheiros = sorted(os.listdir(PASTA_TEXTOS))
        except FileNotFoundError:
            print("Erro: a pasta 'textos' não existe.")
            return
        except OSError:
            print("Erro: não foi possível abrir a pasta 'textos'.")
            return
        for nome in ficheiros:
            if nome.lower().endswith(".txt"):
                self.__carregar_texto(nome)

    def __carregar_texto(self, nome):
        """Lê um ficheiro: a primeira linha é o título e o resto é o corpo."""
        caminho = os.path.join(PASTA_TEXTOS, nome)
        try:
            with open(caminho, "r", encoding="utf-8-sig") as ficheiro:
                linhas = ficheiro.read().strip().split("\n")
        except FileNotFoundError:
            print("Erro: o ficheiro " + nome + " não existe.")
            return
        except UnicodeDecodeError:
            print("Erro: o ficheiro " + nome + " não está em UTF-8 e foi ignorado.")
            return
        except OSError:
            print("Erro: não foi possível abrir o ficheiro " + nome + ".")
            return

        titulo = linhas[0].strip()
        if titulo == "":
            print("Aviso: o ficheiro " + nome + " está vazio e foi ignorado.")
            return
        corpo = "\n".join(linhas[1:]).strip()
        id_texto = len(self.__lista_textos) + 1
        self.__lista_textos.append(Texto(id_texto, nome, titulo, corpo))

    # ----- Listagem e pesquisa de textos -----

    def listar_textos(self):
        """Mostra todos os textos, no formato definido em Texto.__str__."""
        print("\nTextos disponíveis:")
        for texto in self.__lista_textos:
            print(texto)

    def pesquisar_textos(self):
        """Lista os textos com a palavra-chave no título ou no corpo."""
        chave = input("Palavra-chave: ").strip().lower()
        if chave == "":
            print("Palavra vazia.")
            return
        encontrados = []
        for texto in self.__lista_textos:
            if chave in texto.get_titulo().lower() or chave in texto.get_corpo().lower():
                encontrados.append(texto)
        if len(encontrados) == 0:
            print("Nenhum texto encontrado.")
        else:
            print("Textos encontrados:")
            for texto in encontrados:
                print(texto)

    # ----- Processamento de um texto -----

    def __procurar_texto(self, id_texto):
        """Devolve o texto com o ID indicado, ou None se não existir."""
        for texto in self.__lista_textos:
            if texto.get_id() == id_texto:
                return texto
        return None

    def processar_texto(self):
        """Pede o ID de um texto e mostra o menu desse texto."""
        self.listar_textos()
        try:
            id_escolhido = int(input("ID do texto: "))
        except ValueError:
            print("ID inválido. Escreva um número da lista.")
            return
        texto = self.__procurar_texto(id_escolhido)
        if texto is None:
            print("Texto não encontrado.")
            return

        opcao = ""
        while opcao != "6":
            self.__mostrar_menu_texto(texto)
            opcao = input("Escolha uma opção: ").strip()
            if opcao == "1":
                print("\nCorpo:")
                print(texto.get_corpo())
            elif opcao == "2":
                print("Tamanho do corpo: " + str(texto.get_tamanho()) + " caracteres")
            elif opcao == "3":
                self.__lexico_palavras_proibidas.listar_palavras_proibidas(texto)
            elif opcao == "4":
                sentimento, pontuacao = self.__lexico_analise_sentimento.analisar_sentimento(texto)
                print("Análise de sentimento: " + sentimento
                      + " (pontuação total: " + str(pontuacao) + ")")
            elif opcao == "5":
                self.criar_relatorio(texto)
            elif opcao != "6":
                print("Opção inválida. Tente novamente.")

    def __mostrar_menu_texto(self, texto):
        """Mostra a informação do texto e as opções disponíveis para ele."""
        print("\n--- GESTOR DE CONTEUDOS TEXTUAIS ---")
        print("Texto:")
        print(texto)
        print()
        print("1) Visualizar corpo")
        print("2) Ver tamanho do corpo")
        print("3) Listar palavras proibidas no texto")
        print("4) Realizar análise de sentimento")
        print("5) Criar relatório completo")
        print("6) Voltar ao menu inicial")

    def criar_relatorio(self, texto):
        """Mostra o relatório completo de um texto e guarda-o num ficheiro."""
        encontradas = self.__lexico_palavras_proibidas.analisar_texto(texto)
        sentimento, pontuacao = self.__lexico_analise_sentimento.analisar_sentimento(texto)

        conteudo = "Relatório do Texto\n"
        conteudo = conteudo + "Nome do ficheiro: " + texto.get_nome_ficheiro() + "\n"
        conteudo = conteudo + "ID: " + str(texto.get_id()) + "\n"
        conteudo = conteudo + "Título: " + texto.get_titulo() + "\n"
        conteudo = conteudo + "Tamanho: " + str(texto.get_tamanho()) + " caracteres\n"
        conteudo = conteudo + "Palavras proibidas (ocorrências):\n"
        if len(encontradas) == 0:
            conteudo = conteudo + "Nenhuma\n"
        else:
            for palavra, ocorrencias in encontradas:
                conteudo = conteudo + "- " + palavra + ": " + str(ocorrencias) + "\n"
        conteudo = conteudo + "Análise de sentimento: " + sentimento
        conteudo = conteudo + " (pontuação total: " + str(pontuacao) + ")\n"
        print("\n" + conteudo)

        nome_relatorio = "relatório_" + str(texto.get_id()) + ".txt"
        caminho = os.path.join(PASTA_RELATORIOS, nome_relatorio)
        try:
            os.makedirs(PASTA_RELATORIOS, exist_ok=True)  # cria a pasta se não existir
            with open(caminho, "w", encoding="utf-8") as ficheiro:
                ficheiro.write(conteudo)
            print("Relatório guardado em relatorios/" + nome_relatorio)
        except OSError:
            print("Erro: não foi possível guardar o relatório.")

    # ----- Gestão das palavras proibidas -----

    def listar_palavras_proibidas(self):
        """Mostra todas as palavras proibidas do léxico."""
        print(self.__lexico_palavras_proibidas)

    def adicionar_palavra_proibida(self):
        """Pede uma palavra e acrescenta-a ao léxico."""
        palavra = input("Nova palavra proibida: ")
        self.__lexico_palavras_proibidas.adicionar_palavra(palavra)

    def editar_palavras_proibidas(self):
        """Pede uma palavra que já existe e troca-a por outra."""
        antiga = input("Palavra a editar: ")
        nova = input("Nova palavra: ")
        self.__lexico_palavras_proibidas.editar_palavra(antiga, nova)

    def apagar_palavra_proibida(self):
        """Pede uma palavra e apaga-a do léxico."""
        palavra = input("Palavra a apagar: ")
        self.__lexico_palavras_proibidas.remover_palavra(palavra)
