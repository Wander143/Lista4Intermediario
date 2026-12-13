
import tkinter as tk

def ataque_critico():

    global fila

    nome = campo_nome.get()
    fila.append(nome)

    campo_nome.delete(0, tk.END)

    mensagem.config(text=f"Existem {len(fila)} pessoas na fila, tem as pessoas {fila}.")

janela = tk.Tk()
janela.title("Fila do Lanche")
janela.geometry("950x540")

fila = []

t_nome = tk.Label(janela, text="Digite o nome da próxima pessoa na fila", font=("Arial", 16, "bold"))

campo_nome = tk.Entry(janela, width=20,font=("Arial", 12))

botao = tk.Button(janela, text="Entrar na fila", command=ataque_critico)

mensagem = tk.Label(janela, text="", font=("Arial", 20, "bold"))


t_nome.pack(pady=15)
campo_nome.pack(pady=12)

botao.pack(pady=15)

mensagem.pack(pady=15)

janela.mainloop()