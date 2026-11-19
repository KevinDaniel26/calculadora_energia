
"""MENU PRINCIPAL
Exibe as opções disponíveis no programa."""
def exibir_menu():
    print("\n" + "=" * 45)
    print("     CALCULADORA DA CONTA DE ENERGIA\n")
    print("     1. Cadastrar Aparelhos")
    print("     2. Listar Aparelhos Cadastrados")
    print("     3. Calcular Consumo de Energia")
    print("     4. Estimar valor da conta")
    print("     5. Comparar com a conta real")
    print("     6. Exibir ranking de consumo")
    print("     7. Alterar horas de utilização")
    print("     8. Simular economia de energia")
    print("     9. Executar testes")
    print("     0. Sair")
    print("=" * 45)
    return input("Escolha uma opção: ").strip()



#Aguarda o usuário pressionar Enter
def pausar():
    input("\nOpção inválida. Por favor, escolha uma opção válida.\nPressione Enter para continuar...")



#Controle de fluxo do menu principal
def main():
    while True:
       opcao = exibir_menu()
       
       if opcao == "1":
            print("Opção 1 selecionada: Cadastrar Aparelhos")
       elif opcao == "2":
            print("Opção 2 selecionada: Listar Aparelhos Cadastrados")  
       elif opcao == "3":
            print("Opção 3 selecionada: Calcular Consumo de Energia")   
       elif opcao == "4":
            print("Opção 4 selecionada: Estimar valor da conta")
       elif opcao == "5":
            print("Opção 5 selecionada: Comparar com a conta real")
       elif opcao == "6":
            print("Opção 6 selecionada: Exibir ranking de consumo")
       elif opcao == "7":
            print("Opção 7 selecionada: Alterar horas de utilização")
       elif opcao == "8":
            print("Opção 8 selecionada: Simular economia de energia")
       elif opcao == "9":
            print("Opção 9 selecionada: Executar testes")
       elif opcao == "0":
            print("Saindo do programa...")
            break 
       else:
            pausar()
            
if __name__ == "__main__":
    main()
