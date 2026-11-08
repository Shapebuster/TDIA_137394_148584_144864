def menu_principal():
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
            print("Opção em desenvolvimento.")
        elif opcao == "2":
            print("Opção em desenvolvimento.")
        elif opcao == "3":
            menu_processar_texto()
        elif opcao == "4":
            print("Opção em desenvolvimento.")
        elif opcao == "5":
            print("Opção em desenvolvimento.")
        elif opcao == "6":
            print("Opção em desenvolvimento.")
        elif opcao == "0":
            print("A sair...")
            break
        else:
            print("Opção inválida. Tente novamente.")

def menu_processar_texto():
    # Texto de exemplo só para as capturas de ecrã ficarem parecidas com o enunciado
    print("\n--- GESTOR DE CONTEUDOS TEXTUAIS ---")
    print("Texto:")
    print("1 | poesia_camoes.txt | Os Lusíadas")
    
    while True:
        print("\n1) Visualizar corpo")
        print("2) Ver tamanho do corpo")
        print("3) Listar palavras proibidas no texto")
        print("4) Realizar análise de sentimento")
        print("5) Criar relatório completo")
        print("6) Voltar ao menu inicial")
        
        opcao = input("Escolha uma opção: ")
        
        if opcao == "1":
            print("Opção em desenvolvimento.")
        elif opcao == "2":
            print("Opção em desenvolvimento.")
        elif opcao == "3":
            print("Opção em desenvolvimento.")
        elif opcao == "4":
            print("Opção em desenvolvimento.")
        elif opcao == "5":
            print("Opção em desenvolvimento.")
        elif opcao == "6":
            return  # volta ao menu principal
        else:
            print("Opção inválida. Tente novamente.")

# Inicia o programa
if __name__ == "__main__":
    menu_principal()
