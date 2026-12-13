
import tkinter as tk

def mostrar_voce():

    nome = campo_nome.get()
    classe = campo_classe.get()

    mensagem.config(text=f"Herói: {nome} | Classe: {classe}", fg="blue")

janela = tk.Tk()
janela.title("Dungeon Crawler")
janela.geometry("950x540")

titulo = tk.Label(janela, text="Crachá Digital do Herói", font=("Arial", 16, "bold"))

botao = tk.Button(janela, text="Gerar Crachá", command=mostrar_voce)

mensagem = tk.Label(janela, text="", font=("Arial", 16, "bold"))

nome_titulo = tk.Label(janela, text="Digite seu nome", font=("Arial", 12, "bold"))
campo_nome = tk.Entry(janela, width=35, font=("Arial", 12, "bold"))

classe_titulo = tk.Label(janela, text="Digite sua classe", font=("Arial", 12, "bold"))
campo_classe = tk.Entry(janela, width=35, font=("Arial", 12, "bold"))


titulo.pack(pady=15)

nome_titulo.pack(pady=15)
campo_nome.pack(pady=12)

classe_titulo.pack(pady=15)
campo_classe.pack(pady=12)

botao.pack(pady=15)

mensagem.pack(pady=15)

janela.mainloop()