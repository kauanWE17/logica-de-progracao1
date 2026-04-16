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

import os

pecas = []

def cadastrar_peca():
    print("--- Cadastro de Peça ---")
    id_p = input("ID: ")
    peso = float(input("Peso (g): "))
    cor = input("Cor: ").lower()
    comp = float(input("Comprimento (cm): "))
    
    erros = []
    if not (95 <= peso <= 105): erros.append(f"Peso fora ({peso}g)")
    if cor not in ['azul', 'verde']: erros.append(f"Cor inválida ({cor})")
    if not (10 <= comp <= 20): erros.append(f"Comp. fora ({comp}cm)")
    
    aprovada = len(erros) == 0
    pecas.append({"id": id_p, "aprovada": aprovada, "motivo": ", ".join(erros)})
    print("Processado!")

    caixas = 0
def atualizar_caixas():
    global caixas
    aprovadas = [p for p in pecas if p['aprovada']]
    caixas = len(aprovadas) // 10
    if len(aprovadas) % 10 > 0:
        return caixas + 1
    return caixas