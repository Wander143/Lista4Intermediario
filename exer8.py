
import tkinter as tk

def ver_resultado():

    nota1 = float(campo_nota1.get())    
    nota2 = float(campo_nota2.get())

    media = (nota1 + nota2) / 2

    if media >= 7:

        mensagem.config(text=f"Aprovado", fg="green")
    elif media >= 5:
        mensagem.config(text=f"Recuperação", fg="yellow")
    else:
        mensagem.config(text=f"Reprovado", fg="red")


janela = tk.Tk()
janela.title("Calculadora de nota")
janela.geometry("950x540")

t_nota1 = tk.Label(janela, text="Digite sua primeira nota", font=("Arial", 16, "bold"))
t_nota2 = tk.Label(janela, text="Digite sua segunda nota", font=("Arial", 16, "bold"))

campo_nota1 = tk.Entry(janela, width=20,font=("Arial", 12))
campo_nota2 = tk.Entry(janela, width=20,font=("Arial", 12))

botao = tk.Button(janela, text="Ver Resultado", command=ver_resultado)

mensagem = tk.Label(janela, text="", font=("Arial", 20, "bold"))


t_nota1.pack(pady=15)
campo_nota1.pack(pady=12)

t_nota2.pack(pady=15)
campo_nota2.pack(pady=12)

botao.pack(pady=15)

mensagem.pack(pady=15)

janela.mainloop()