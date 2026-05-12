import tkinter as tk
from tkinter import messagebox

# Janela principal
janela = tk.Tk()
janela.title("Jogo da Velha")
janela.geometry("320x380")
janela.config(bg="#121212")

# Variáveis
jogador_atual = "X"
tabuleiro = [""] * 9

# Verificar vitória
def verificar_vitoria():
    combinacoes = [
        [0,1,2],
        [3,4,5],
        [6,7,8],
        [0,3,6],
        [1,4,7],
        [2,5,8],
        [0,4,8],
        [2,4,6]
    ]

    for combo in combinacoes:
        a, b, c = combo

        if tabuleiro[a] == tabuleiro[b] == tabuleiro[c] != "":
            return True

    return False

# Verificar empate
def verificar_empate():
    return "" not in tabuleiro

# Clique no botão
def clicar(posicao):
    global jogador_atual

    if tabuleiro[posicao] != "":
        return

    tabuleiro[posicao] = jogador_atual
    botoes[posicao]["text"] = jogador_atual

    if verificar_vitoria():
        messagebox.showinfo("Fim de jogo", f"Jogador {jogador_atual} venceu!")
        reiniciar()
        return

    if verificar_empate():
        messagebox.showinfo("Fim de jogo", "Empate!")
        reiniciar()
        return

    jogador_atual = "O" if jogador_atual == "X" else "X"
    label_status.config(text=f"Vez do jogador: {jogador_atual}")

# Reiniciar jogo
def reiniciar():
    global jogador_atual
    jogador_atual = "X"

    for i in range(9):
        tabuleiro[i] = ""
        botoes[i]["text"] = ""

    label_status.config(text=f"Vez do jogador: {jogador_atual}")

# Título
titulo = tk.Label(
    janela,
    text="Jogo da Velha",
    font=("Arial", 20, "bold"),
    bg="#121212",
    fg="white"
)

titulo.pack(pady=10)

# Status
label_status = tk.Label(
    janela,
    text=f"Vez do jogador: {jogador_atual}",
    font=("Arial", 14),
    bg="#121212",
    fg="white"
)

label_status.pack(pady=5)

# Frame do tabuleiro
frame = tk.Frame(janela, bg="#121212")
frame.pack()

# Botões do jogo
botoes = []

for i in range(9):
    botao = tk.Button(
        frame,
        text="",
        font=("Arial", 24, "bold"),
        width=5,
        height=2,
        bg="#1e1e1e",
        fg="white",
        activebackground="#333333",
        command=lambda i=i: clicar(i)
    )

    botao.grid(row=i // 3, column=i % 3, padx=5, pady=5)
    botoes.append(botao)

# Botão reiniciar
botao_reiniciar = tk.Button(
    janela,
    text="Reiniciar",
    font=("Arial", 14),
    bg="#00b894",
    fg="white",
    command=reiniciar
)

botao_reiniciar.pack(pady=20)

# Iniciar janela
janela.mainloop()