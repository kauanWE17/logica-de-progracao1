import os

def limpar_tela():
    os.system('cls' if os.name == 'nt' else 'clear')

def menu():
    while True:
        limpar_tela()
        print("=== SISTEMA DE AUTOMAÇÃO INDUSTRIAL - UNIFECAF ===")
        print("1. Cadastrar nova peça")
        print("0. Sair")
        opcao = input("\nEscolha uma opção: ")
        if opcao == '0': break

if __name__ == "__main__":
    menu()