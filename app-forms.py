import tkinter as tk
from tkinter import messagebox
import sqlite3

# Criar conexão com o banco de dados
conexao = sqlite3.connect("clientes.db")
cursor = conexao.cursor()

# Criar tabela de clientes
cursor.execute("""
CREATE TABLE IF NOT EXISTS clientes (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    nome TEXT NOT NULL,
    email TEXT NOT NULL,
    telefone TEXT NOT NULL
)
""")

conexao.commit()


# Função para salvar cliente
def salvar_cliente():
    nome = entrada_nome.get().strip()
    email = entrada_email.get().strip()
    telefone = entrada_telefone.get().strip()

    # Validar campos
    if not nome or not email or not telefone:
        messagebox.showwarning(
            "Atenção",
            "Preencha todos os campos antes de salvar!"
        )
        return

    # Inserir dados no banco
    cursor.execute(
        "INSERT INTO clientes (nome, email, telefone) VALUES (?, ?, ?)",
        (nome, email, telefone)
    )

    conexao.commit()

    messagebox.showinfo(
        "Sucesso",
        "Cliente cadastrado com sucesso!"
    )

    limpar_formulario()


# Função para limpar formulário
def limpar_formulario():
    entrada_nome.delete(0, tk.END)
    entrada_email.delete(0, tk.END)
    entrada_telefone.delete(0, tk.END)
    entrada_nome.focus()


# Criar janela principal
janela = tk.Tk()
janela.title("Cadastro de Clientes")
janela.geometry("400x350")
janela.resizable(False, False)
janela.configure(bg="#EAF2F8")


# Título
titulo = tk.Label(
    janela,
    text="CADASTRO DE CLIENTES",
    font=("Arial", 16, "bold"),
    bg="#EAF2F8",
    fg="#154360"
)
titulo.pack(pady=20)


# Campo Nome
tk.Label(
    janela,
    text="Nome:",
    font=("Arial", 11),
    bg="#EAF2F8"
).pack()

entrada_nome = tk.Entry(janela, width=40)
entrada_nome.pack(pady=5)


# Campo E-mail
tk.Label(
    janela,
    text="E-mail:",
    font=("Arial", 11),
    bg="#EAF2F8"
).pack()

entrada_email = tk.Entry(janela, width=40)
entrada_email.pack(pady=5)


# Campo Telefone
tk.Label(
    janela,
    text="Telefone:",
    font=("Arial", 11),
    bg="#EAF2F8"
).pack()

entrada_telefone = tk.Entry(janela, width=40)
entrada_telefone.pack(pady=5)


# Botão Salvar
botao_salvar = tk.Button(
    janela,
    text="Salvar Cliente",
    width=20,
    bg="#28A745",
    fg="white",
    font=("Arial", 10, "bold"),
    command=salvar_cliente
)
botao_salvar.pack(pady=12)


# Botão Limpar
botao_limpar = tk.Button(
    janela,
    text="Limpar Formulário",
    width=20,
    bg="#2874A6",
    fg="white",
    font=("Arial", 10, "bold"),
    command=limpar_formulario
)
botao_limpar.pack(pady=5)


# Executar programa
janela.mainloop()

# Fechar conexão ao encerrar
conexao.close()
