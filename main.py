def print_tabuleiro(tabuleiro):
    for i in range(3):
        print(" | ".join(tabuleiro[i]))
        if i < 2:
            print("-" * 5)

def verificar_vitoria(tabuleiro, jogador):
    # Verifica linhas
    for linha in tabuleiro:
        if all(celula == jogador for celula in linha):
            return True
    # Verifica colunas
    for col in range(3):
        if all(tabuleiro[linha][col] == jogador for linha in range(3)):
            return True
    # Verifica diagonais
    if all(tabuleiro[i][i] == jogador for i in range(3)):
        return True
    if all(tabuleiro[i][2-i] == jogador for i in range(3)):
        return True
    return False

def jogo_da_velha():
    tabuleiro = [[" " for _ in range(3)] for _ in range(3)]
    jogador_atual = "X"

    for _ in range(9):
        print_tabuleiro(tabuleiro)
        print(f"Vez do jogador {jogador_atual}")
        
        linha = int(input("Escolha a linha (0-2): "))
        coluna = int(input("Escolha a coluna (0-2): "))

        if tabuleiro[linha][coluna] != " ":
            print("Posição já ocupada, tente de novo!")
            continue

        tabuleiro[linha][coluna] = jogador_atual

        if verificar_vitoria(tabuleiro, jogador_atual):
            print_tabuleiro(tabuleiro)
            print(f"Jogador {jogador_atual} venceu!")
            return

        jogador_atual = "O" if jogador_atual == "X" else "X"

    print_tabuleiro(tabuleiro)
    print("Empate!")

if __name__ == "__main__":
    jogo_da_velha()
