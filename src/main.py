from gestor import Gestor

def menu_principal():
    gestor = Gestor()
    if not gestor.carregar_dados():
        return
    while True:
        print("\n--- GESTOR DE CONTEUDOS TEXTUAIS ---")
        print("1) Listar textos")
        print("2) Pesquisar textos por palavra-chave")
        print("3) Processar texto")
        print("4) Listar palavras proibidas")
        print("5) Adicionar palavra proibida")
        print("6) Apagar palavra proibida")
        print("0) Sair")
        opcao = input("Escolha uma opção: ")
        if opcao == "1":
            gestor.listar_textos()
        elif opcao == "2":
            gestor.pesquisar_textos()
        elif opcao == "3":
            gestor.processar_texto()
        elif opcao == "4":
            gestor.listar_palavras_proibidas()
        elif opcao == "5":
            gestor.adicionar_palavra_proibida()
        elif opcao == "6":
            gestor.apagar_palavra_proibida()
        elif opcao == "0":
            print("A sair...")
            break
        else:
            print("Opção inválida. Tente novamente.")

if __name__ == "__main__":
    menu_principal()
