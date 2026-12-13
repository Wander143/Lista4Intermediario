

import tkinter as tk

def add():

    global pontos

    pontos += 1

    mensagem.config(text=f"Pontos de XP: {pontos}")



def sub():

    global pontos

    pontos -= 1

    mensagem.config( text=f"Pontos de XP: {pontos}")

janela = tk.Tk()
janela.title("Pontos XP")
janela.geometry("950x540")

pontos = 0

botao_a = tk.Button(janela, text="+", command=add)
botao_s = tk.Button(janela, text="-", command=sub)

mensagem = tk.Label(janela, text=f"Pontos de XP: {pontos}", font=("Arial", 20, "bold"))

mensagem.pack(pady=15)
botao_a.pack(padx=5, pady=15)
botao_s.pack(padx=10, pady=15)

janela.mainloop()