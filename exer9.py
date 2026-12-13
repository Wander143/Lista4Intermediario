
import tkinter as tk

ouro = 40

def calcular_ouro():

    global ouro

    nome = campo_nome.get()
    preco = int(campo_preco.get())

    if ouro >= preco:
        mensagem.config(text=f"O item {nome} foi comprado, ouro restante: {ouro - preco}", fg="green")
    else:
        mensagem.config(text="Ouro insuficiente", fg="red")
    
    ouro -= preco


janela = tk.Tk()
janela.title("Taverna")
janela.geometry("950x540")

t_nome = tk.Label(janela, text="Digite o nome do item", font=("Arial", 16, "bold"))
t_preco = tk.Label(janela, text="Digite o preco", font=("Arial", 16, "bold"))

campo_nome = tk.Entry(janela, width=20,font=("Arial", 12))
campo_preco = tk.Entry(janela, width=20,font=("Arial", 12))

botao = tk.Button(janela, text="Comprar item", command=calcular_ouro)

mensagem = tk.Label(janela, text="", font=("Arial", 20, "bold"))


t_nome.pack(pady=15)
campo_nome.pack(pady=12)

t_preco.pack(pady=15)
campo_preco.pack(pady=12)

botao.pack(pady=15)

mensagem.pack(pady=15)

janela.mainloop()