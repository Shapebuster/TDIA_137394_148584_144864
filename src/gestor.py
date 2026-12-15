import os
from texto import Texto
from palavras_proibidas import PalavrasProibidas
from analise_sentimento import AnaliseSentimento

class Gestor:
    def __init__(self):
        self.lista_textos = []
        self.lexico_proibidas = PalavrasProibidas()
        self.lexico_sentimento = AnaliseSentimento()
        self.caminho_proibidas = "../lexicos/lexico_palavras_proibidas.txt"
        self.caminho_sentimento = "../lexicos/lexico_analise_sentimento.txt"
        self.pasta_textos = "../textos"
        self.pasta_relatorios = "../relatorios"

    def carregar_dados(self):
        # Carregar textos
        try:
            ficheiros = os.listdir(self.pasta_textos)
        except:
            print("Pasta textos não encontrada.")
            return False
        id_atual = 1
        for nome in ficheiros:
            if nome.endswith(".txt"):
                caminho = self.pasta_textos + "/" + nome
                try:
                    with open(caminho, "r", encoding="utf-8") as f:
                        linhas = f.readlines()
                        if len(linhas) >= 1:
                            titulo = linhas[0].strip()
                            corpo = ""
                            for i in range(1, len(linhas)):
                                corpo = corpo + linhas[i]
                            corpo = corpo.strip()
                            t = Texto(id_atual, nome, titulo, corpo)
                            self.lista_textos.append(t)
                            id_atual = id_atual + 1
                except:
                    print("Erro a ler " + nome)
        if len(self.lista_textos) == 0:
            print("Não existem textos. O programa vai terminar.")
            return False
        # Carregar léxicos
        self.lexico_proibidas.carregar(self.caminho_proibidas)
        self.lexico_sentimento.carregar(self.caminho_sentimento)
        return True

    def listar_textos(self):
        print("\nTextos disponíveis:")
        for t in self.lista_textos:
            print(t)

    def pesquisar_textos(self):
        chave = input("Palavra-chave: ").strip().lower()
        if chave == "":
            print("Palavra vazia.")
            return
        encontrados = []
        for t in self.lista_textos:
            if chave in t.titulo.lower() or chave in t.corpo.lower():
                encontrados.append(t)
        if len(encontrados) == 0:
            print("Nenhum texto encontrado.")
        else:
            print("Textos encontrados:")
            for t in encontrados:
                print(t)

    def processar_texto(self):
        self.listar_textos()
        try:
            id_escolhido = int(input("ID do texto: "))
        except:
            print("ID inválido.")
            return
        texto = None
        for t in self.lista_textos:
            if t.id == id_escolhido:
                texto = t
                break
        if texto == None:
            print("Texto não encontrado.")
            return
        while True:
            print("\n--- GESTOR DE CONTEUDOS TEXTUAIS ---")
            print("Texto:")
            print(texto)
            print("1) Visualizar corpo")
            print("2) Ver tamanho do corpo")
            print("3) Listar palavras proibidas no texto")
            print("4) Realizar análise de sentimento")
            print("5) Criar relatório completo")
            print("6) Voltar ao menu inicial")
            opcao = input("Escolha uma opção: ")
            if opcao == "1":
                print("\nCorpo:")
                print(texto.corpo)
            elif opcao == "2":
                print("Tamanho do corpo: " + str(texto.tamanho) + " caracteres")
            elif opcao == "3":
                encontradas = self.lexico_proibidas.analisar_texto(texto)
                if len(encontradas) == 0:
                    print("Nenhuma palavra proibida encontrada.")
                else:
                    print("Palavras proibidas encontradas:")
                    for p, c in encontradas:
                        print(p + " : " + str(c) + " ocorrências")
            elif opcao == "4":
                resultado = self.lexico_sentimento.analisar(texto)
                print("Análise de sentimento: " + resultado)
            elif opcao == "5":
                self.criar_relatorio(texto)
            elif opcao == "6":
                break
            else:
                print("Opção inválida.")

    def criar_relatorio(self, texto):
        encontradas = self.lexico_proibidas.analisar_texto(texto)
        sentimento = self.lexico_sentimento.analisar(texto)
        conteudo = "Relatório do Texto\n"
        conteudo = conteudo + "Nome do ficheiro: " + texto.nome_ficheiro + "\n"
        conteudo = conteudo + "ID: " + str(texto.id) + "\n"
        conteudo = conteudo + "Título: " + texto.titulo + "\n"
        conteudo = conteudo + "Tamanho: " + str(texto.tamanho) + "\n"
        conteudo = conteudo + "Palavras proibidas:\n"
        if len(encontradas) == 0:
            conteudo = conteudo + "Nenhuma\n"
        else:
            for p, c in encontradas:
                conteudo = conteudo + p + " : " + str(c) + "\n"
        conteudo = conteudo + "Análise de sentimento: " + sentimento + "\n"
        nome_ficheiro = self.pasta_relatorios + "/relatorio_" + str(texto.id) + ".txt"
        try:
            with open(nome_ficheiro, "w", encoding="utf-8") as f:
                f.write(conteudo)
            print("Relatório guardado em " + nome_ficheiro)
            print(conteudo)
        except:
            print("Erro ao guardar relatório.")
            print(conteudo)

    def listar_palavras_proibidas(self):
        self.lexico_proibidas.listar()

    def adicionar_palavra_proibida(self):
        palavra = input("Nova palavra proibida: ")
        self.lexico_proibidas.adicionar_palavra(palavra, self.caminho_proibidas)

    def apagar_palavra_proibida(self):
        palavra = input("Palavra a apagar: ")
        self.lexico_proibidas.remover_palavra(palavra, self.caminho_proibidas)
