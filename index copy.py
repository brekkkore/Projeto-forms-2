from tkinter import *
from tkinter import ttk
from tkinter import messagebox

# janela principal 
janela = Tk()
janela.title("Cadastro de Paciente")
janela.geometry("900x600")

# notebooks (abas)
abas = ttk.Notebook(janela)
abas.pack(fill="both", expand=True)

# aba1 - (cadastro)
aba1 = Frame(abas)
abas.add(aba1, text="Cadastro")

# aba2 - (tabela)

aba2 = Frame(abas)
abas.add(aba2, text="Pacientes cadastrados")
# Função Cadastrar
def cadastrar():
    nome =entry_nome.get()
    telefone =  entry_telefone.get()
    email = entry_email.get() 
    data = entry_data.get()
    cpf = entry_data.get()
    convenio = entry_convenio.get()
    contato = entry_contato.get()

    if nome == "" or telefone == "" or email == "" or data == "" or data =="" or cpf == "" or convenio == "" or contato == "":
        messagebox.showwarning("erro", "Preencha todos os campos!")
    else:
        tabela.insert("",END, values=(nome,telefone,email,data,cpf,convenio,contato) )
        entry_nome.delete(0,END)
        entry_telefone.delete(0,END)
        entry_email.delete(0,END)
        entry_data.delete(0,END)
        entry_cpf.delete(0,END)
        entry_convenio.delete(0,END)
        entry_contato.delete(0,END)

        messagebox.showinfo("sucesso", "Cliente cadastrado")


# aba1 (cadastro Nomes) 
Label(aba1, text="Nome completo").pack(pady=5)
entry_nome = Entry(aba1, width=40)
entry_nome.pack()

Label(aba1, text="Telefone").pack(pady=5)
entry_telefone = Entry(aba1, width=40)
entry_telefone.pack()

Label(aba1, text="Email").pack(pady=5)
entry_email = Entry(aba1, width=40)
entry_email.pack()

Label(aba1, text="Data de nascimento").pack(pady=6)
entry_data = Entry(aba1, width=40)
entry_data.pack()

Label(aba1, text="CPF").pack(pady=5)
entry_cpf = Entry(aba1, width=40)
entry_cpf.pack()

Label(aba1, text="Convênio/SUS").pack(pady=5)
entry_convenio = Entry(aba1, width=40)
entry_convenio.pack()

Label(aba1, text="Contato de emergência").pack(pady=5)
entry_contato = Entry(aba1, width=40)
entry_contato.pack()

Button(
        aba1,
       text= "Cadastrar",
       bg="green",
       fg="white",
       width=20,
       command=cadastrar
).pack(pady=20)
 
 #aba (tabela)

colunas = ("Nome completo", "Telefone" , "Email", "Data de nascimento", "Convênio/SUS", "Contato de emergência", "CPF")

tabela=ttk.Treeview( 
        aba2,
        columns=colunas,
        show= "headings",
)

for col in colunas:
    tabela.heading(col, text=col) 
    tabela.column(col, width=150) 

tabela.pack(fill="both",expand=True, pady=20)





















janela.mainloop()
