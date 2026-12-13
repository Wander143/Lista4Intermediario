import tkinter as tk

def checar_troco():

    dinheiro = float(campo_dinheiro.get())
    preco = float(campo_preco.get())

    troco = dinheiro - preco

    mensagem.config(text=f"O seu troco é de R${troco}")

    


janela = tk.Tk()
janela.title("Calculador Troco")
janela.geometry("950x540")

t_dinheiro = tk.Label(janela, text="Digite seu dinheiro", font=("Arial", 16, "bold"))
t_preco = tk.Label(janela, text="Digite o preço do lanche", font=("Arial", 16, "bold"))

campo_dinheiro = tk.Entry(janela, width=20,font=("Arial", 12))
campo_preco = tk.Entry(janela, width=20, font=("Arial", 12))

botao = tk.Button(janela, text="Checar troco", command=checar_troco)

mensagem = tk.Label(janela, text="", font=("Arial", 20, "bold"))


t_dinheiro.pack(pady=15)
campo_dinheiro.pack(pady=12)

t_preco.pack(pady=15)
campo_preco.pack(pady=12)

botao.pack(pady=15)

mensagem.pack(pady=15)

janela.mainloop()