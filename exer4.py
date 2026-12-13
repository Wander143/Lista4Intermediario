
import tkinter as tk

def ataque_critico():

    nome = campo_nome.get()
    ataque = int(campo_ataque.get())

    ataque_cr = ataque*3

    mensagem.config(text=f"O golpe {nome} deu {ataque_cr} de dano crítico!")

janela = tk.Tk()
janela.title("Dano Crítico")
janela.geometry("950x540")

t_nome = tk.Label(janela, text="Digite o nome do ataque", font=("Arial", 16, "bold"))
t_ataque = tk.Label(janela, text="Digite o valor de poder do ataque", font=("Arial", 16, "bold"))

campo_nome = tk.Entry(janela, width=20,font=("Arial", 12))
campo_ataque = tk.Entry(janela, width=20,font=("Arial", 12))

botao = tk.Button(janela, text="Atacar Chefão", command=ataque_critico)

mensagem = tk.Label(janela, text="", font=("Arial", 20, "bold"))


t_nome.pack(pady=15)
campo_nome.pack(pady=12)

t_ataque.pack(pady=15)
campo_ataque.pack(pady=12)

botao.pack(pady=15)

mensagem.pack(pady=15)

janela.mainloop()