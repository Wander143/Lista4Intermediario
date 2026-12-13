
import tkinter as tk

def idade_dias():

    nome = campo_nome.get()
    idade = int(campo_idade.get())

    idade_dias = idade*365

    mensagem.config(text=f"{nome} você ja viveu aproximadamente {idade_dias} dias!")

janela = tk.Tk()
janela.title("Dias vividos")
janela.geometry("950x540")

t_nome = tk.Label(janela, text="Digite seu nome", font=("Arial", 16, "bold"))
t_idade = tk.Label(janela, text="Digite sua idade", font=("Arial", 16, "bold"))

campo_nome = tk.Entry(janela, width=20,font=("Arial", 12))
campo_idade = tk.Entry(janela, width=20,font=("Arial", 12))

botao = tk.Button(janela, text="Calcular dias", command=idade_dias)

mensagem = tk.Label(janela, text="", font=("Arial", 20, "bold"))


t_nome.pack(pady=15)
campo_nome.pack(pady=12)

t_idade.pack(pady=15)
campo_idade.pack(pady=12)

botao.pack(pady=15)

mensagem.pack(pady=15)

janela.mainloop()