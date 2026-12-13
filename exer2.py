
import tkinter as tk

def dobrar_tesouro():

    moedas = int(campo_moedas.get()) * 2

    mensagem.config(text=f"Seu tesouro agora é {moedas}!", fg="blue")


janela = tk.Tk()
janela.title("Dobrador de Tesouro")
janela.geometry("950x540")


titulo = tk.Label(janela, text="Digite sua moedas para serem dobradas", font=("Arial", 16, "bold"))

campo_moedas = tk.Entry(janela, width=35, font=("Arial", 10, "bold"))
botao = tk.Button(janela, text="Dobrar Tesouro", command=dobrar_tesouro)

mensagem = tk.Label(janela, text="", font=("Arial", 16, "bold"))

titulo.pack(pady=15)
campo_moedas.pack(pady=15)
botao.pack(pady=15)
mensagem.pack(pady=15)

janela.mainloop()
