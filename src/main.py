"""Ponto de entrada do programa: menu principal do gestor de conteúdos textuais."""

from gestor import Gestor


class Main:
    """Controla o fluxo principal: mostra o menu, lê a opção e chama o Gestor."""

    def __init__(self):
        self.__gestor = Gestor()

    def mostrar_menu(self):
        """Mostra as opções do menu principal."""
        print("\n--- GESTOR DE CONTEUDOS TEXTUAIS ---")
        print()
        print("1) Listar textos")
        print("2) Pesquisar textos por palavra-chave")
        print("3) Processar texto")
        print("4) Listar palavras proibidas")
        print("5) Adicionar palavra proibida")
        print("6) Apagar palavra proibida")
        print("7) Editar palavra proibida")
        print("0) Sair")

    def executar_opcao(self, opcao):
        """Chama o método do Gestor que corresponde à opção escolhida."""
        if opcao == "1":
            self.__gestor.listar_textos()
        elif opcao == "2":
            self.__gestor.pesquisar_textos()
        elif opcao == "3":
            self.__gestor.processar_texto()
        elif opcao == "4":
            self.__gestor.listar_palavras_proibidas()
        elif opcao == "5":
            self.__gestor.adicionar_palavra_proibida()
        elif opcao == "6":
            self.__gestor.apagar_palavra_proibida()
        elif opcao == "7":
            self.__gestor.editar_palavras_proibidas()
        elif opcao == "0":
            print("A sair...")
        else:
            print("Opção inválida. Tente novamente.")

    def executar(self):
        """Carrega os dados e repete o menu até o utilizador escolher Sair."""
        if not self.__gestor.carregar_dados():
            return
        print(self.__gestor)
        opcao = ""
        while opcao != "0":
            self.mostrar_menu()
            opcao = input("Escolha uma opção: ").strip()
            self.executar_opcao(opcao)


if __name__ == "__main__":
    try:
        Main().executar()
    except (KeyboardInterrupt, EOFError):
        # Ctrl+C ou fim da entrada: termina sem mostrar um erro do Python
        print("\nPrograma interrompido.")
