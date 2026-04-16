import os

pecas = []
caixas_fechadas = []
LIMITE_CAIXA = 10

def limpar_tela():
    os.system('cls' if os.name == 'nt' else 'clear')

def cadastrar_peca():
    limpar_tela()
    print("--- Cadastro de Peça ---")
    id_p = input("ID da Peça: ")
    peso = float(input("Peso (g): "))
    cor = input("Cor: ").lower()
    comp = float(input("Comprimento (cm): "))
    
    erros = []
    if not (95 <= peso <= 105): erros.append(f"Peso fora ({peso}g)")
    if cor not in ['azul', 'verde']: erros.append(f"Cor inválida ({cor})")
    if not (10 <= comp <= 20): erros.append(f"Comp. fora ({comp}cm)")
    
    aprovada = len(erros) == 0
    nova_peca = {"id": id_p, "aprovada": aprovada, "motivo": ", ".join(erros) if not aprovada else "N/A"}
    pecas.append(nova_peca)
    
    # Lógica de Caixas
    aprovadas_total = [p for p in pecas if p['aprovada']]
    if len(aprovadas_total) > 0 and len(aprovadas_total) % LIMITE_CAIXA == 0:
        caixas_fechadas.append(f"Caixa {len(caixas_fechadas) + 1} fechada com 10 peças.")
    
    print("\nPeça processada!")
    input("Aperte Enter para voltar...")

def listar_pecas():
    limpar_tela()
    print("--- Listagem Geral ---")
    for p in pecas:
        status = "APROVADA" if p['aprovada'] else f"REPROVADA ({p['motivo']})"
        print(f"ID: {p['id']} | Status: {status}")
    input("\nAperte Enter para voltar...")

def remover_peca():
    limpar_tela()
    id_rem = input("Digite o ID para remover: ")
    global pecas
    pecas = [p for p in pecas if p['id'] != id_rem]
    print("Remoção concluída.")
    input("\nAperte Enter para voltar...")

def gerar_relatorio():
    limpar_tela()
    aprovadas = [p for p in pecas if p['aprovada']]
    reprovadas = [p for p in pecas if not p['aprovada']]
    print("--- RELATÓRIO FINAL ---")
    print(f"Total Aprovadas: {len(aprovadas)}")
    print(f"Total Reprovadas: {len(reprovadas)}")
    print(f"Caixas Utilizadas: {len(caixas_fechadas) + (1 if len(aprovadas) % 10 > 0 else 0)}")
    if reprovadas:
        print("\nMotivos de Reprovação:")
        for r in reprovadas:
            print(f"- ID {r['id']}: {r['motivo']}")
    input("\nAperte Enter para voltar...")

def menu():
    while True:
        limpar_tela()
        print("=== SISTEMA DE AUTOMAÇÃO INDUSTRIAL ===")
        print("1. Cadastrar nova peça")
        print("2. Listar peças aprovadas/reprovadas")
        print("3. Remover peça cadastrada")
        print("4. Listar caixas fechadas")
        print("5. Gerar relatório final")
        print("0. Sair")
        op = input("\nEscolha: ")
        if op == '1': cadastrar_peca()
        elif op == '2': listar_pecas()
        elif op == '3': remover_peca()
        elif op == '4':
            limpar_tela()
            for c in caixas_fechadas: print(c)
            input("\nAperte Enter...")
        elif op == '5': gerar_relatorio()
        elif op == '0': break

if __name__ == "__main__":
    menu()

# Sistema de Automação Industrial - Finalizado para Entrega UniFECAF