from tkinter import *
from tkinter import ttk
from tkinter import messagebox

#janela principal
janela = Tk()
janela.title("cadastro de cliente")
janela.geometry("700x400")

## notebook (abas)
abas = ttk.Notebook(janela)
abas.pack(fill="both", expand=True)

#aba01 - cadastro
aba1 = Frame(abas)
abas.add(aba1, text="cadastro")

#aba02 - tabela 
aba2 = Frame(abas)
abas.add(aba2, text="clientes cadastrados")
 
#função cadastrar
def cadastrar():
    nome = entry_nome.get()
    email = entry_email.get()
    telefone = entry_telefone.get()
    cidade = entry_cidade.get()

    if nome == "" or email == "" or telefone == "" or cidade == "":
        messagebox.showwarning("Erro", "preencha todos os campos!")
    else:
        tabela.insert("", END, values=(npme,email,telefone,cidade))
        entry_nome.delete(0, END)
        entry_email.delete(0, END)
        entry_telefone.delete(0, END)
        entry_cidade.delete(0, END)

        messagebox.showinfo("sucesso", "cliente cadastrado!")


 # aba cadastro
Label(aba1, text="nome").pack(pady=5)
entry_nome = Entry(aba1, width=40)
entry_nome.pack()

Label(aba1, text="email").pack(pady=5)
entry_email = Entry(aba1, width=40)
entry_email.pack()

Label(aba1, text="telefone").pack(pady=5)
entry_telefone = Entry(aba1, width=40)
entry_telefone.pack()

Label(aba1, text="cidade").pack(pady=5)
entry_cidade = Entry(aba1, width=40)
entry_cidade.pack()

Button(
    aba1,
    text="cadastrar",
    bg="green",
    fg="white",
    width=20,
    command=cadastrar 
).pack(pady=20)

## aba tabela
colunas = ("nome", "email", "telefone", "cidade")

tabela = ttk.Treeview(
    aba2,
    columns=colunas,
    show= "headings"
)
for col in colunas:
    tabela.heading(col, text=col)
    tabela.column(col, width=50)


tabela.pack(fill="both", expand=True, pady=20)












janela.mainloop() 

