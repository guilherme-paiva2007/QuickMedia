import tkinter as tk
from tkinter import ttk
from tkinter.filedialog import askopenfilename, asksaveasfilename
import pandas as pd

def abrir_csv():
    return pd.read_csv(askopenfilename(
        title="Escolha um arquivo CSV",
        filetypes=(
            ("Arquivos CSV", "*.csv"),
        ),
    ))

def salvar_csv():
    try:
        global dados
        global filtro

        filtrar = filtro != None

        dados_salvar = None

        if filtrar:
            lista = []
            for index, row in dados.iterrows():
                if row["nota"] >= filtro:
                    lista.append(row)
            dados_salvar = pd.DataFrame(lista)
        else:
            dados_salvar = dados

        arquivo = asksaveasfilename(
            title="Salvar arquivo CSV",
            defaultextension=".csv",
            filetypes=(
                ("Arquivos CSV", "*.csv"),
            ),
        )

        if arquivo:
            dados_salvar.to_csv(arquivo, index=False, encoding="utf-8")
    except Exception as e:
        print(e)

dados = pd.DataFrame(columns=["nome", "idade", "curso", "nota"])

window = tk.Tk()
window.title("Gerenciamento de notas")

tabela = None
filtro = None

def carregar_csv_botao():
    try:
        global dados
        dados = pd.concat([dados, abrir_csv()], ignore_index=True)
    except Exception as e:
        print(e)
    atualizar_tabela()

def definir_filtro():
    global filtroInput
    global filtro

    filtro = float(filtroInput.get())
    atualizar_tabela()

def limpar_filtro():
    global filtro
    global filtroInput

    filtro = None
    atualizar_tabela()
    filtroInput.delete(0, tk.END)
    filtroInput.insert(0, "0")

def limpar_tabela():
    global dados
    dados = pd.DataFrame(columns=["nome", "idade", "curso", "nota"])
    atualizar_tabela()

nomeLabel = tk.Label(text="Nome:")
nomeLabel.grid(row=1, column=0, pady=8)

idadeLabel = tk.Label(text="Idade:")
idadeLabel.grid(row=1, column=1, pady=8)

cursoLabel = tk.Label(text="Curso:")
cursoLabel.grid(row=3, column=0, pady=8)

notaLabel = tk.Label(text="Nota:")
notaLabel.grid(row=3, column=1, pady=8)

nomeInput = tk.Entry(window)
nomeInput.grid(row=2, column=0, padx=8)

idadeInput = tk.Spinbox(window, from_=0, to=150)
idadeInput.grid(row=2, column=1, padx=8)

cursoInput = tk.Entry(window)
cursoInput.grid(row=4, column=0, padx=8)

notaInput = tk.Spinbox(window, from_=0, to=10)
notaInput.grid(row=4, column=1, padx=8)


filtroLabel = tk.Label(window, text="Nota mínima:")
filtroLabel.grid(row=1, column=2)

filtroInput = tk.Spinbox(window, from_=0, to=10)
filtroInput.grid(row=1, column=3)

def cadastrar_aluno():
    global dados

    nome = nomeInput.get()
    idade = int(idadeInput.get())
    curso = cursoInput.get()
    nota = float(notaInput.get())

    if nome != "" and curso != "" and idade > 0 and nota >= 0 and nota <= 10:
        novo_aluno = {"nome": nome, "idade": idade, "curso": curso, "nota": nota}
        dados = pd.concat([dados, pd.DataFrame([novo_aluno])], ignore_index=True)
        atualizar_tabela()
        nomeInput.delete(0, tk.END)
        idadeInput.delete(0, tk.END)
        idadeInput.insert(0, "0")
        cursoInput.delete(0, tk.END)
        notaInput.delete(0, tk.END)
        notaInput.insert(0, "0")

button1 = tk.Button(window, text="Abrir CSV", command=carregar_csv_botao)
button1.grid(row=0, column=0)

button2 = tk.Button(window, text="Salvar CSV", command=salvar_csv)
button2.grid(row=0, column=1)

button3 = tk.Button(window, text="Cadastrar aluno", command=cadastrar_aluno)
button3.grid(row=0, column=2)

button4 = tk.Button(window, text="Filtrar", command=definir_filtro)
button4.grid(row=0, column=3)

button5 = tk.Button(window, text="Limpar tabela", command=limpar_tabela)
button5.grid(row=4, column=3)

button6 = tk.Button(window, text="Limpar filtro", command=limpar_filtro)
button6.grid(row=2, column=3)

def atualizar_tabela():
    global tabela
    if tabela is not None:
        for item in tabela.get_children():
            tabela.delete(item)
        
        # Adicionar novos dados
        if len(dados) > 0:
            global filtro
            filtrar = filtro != None
            for index, row in dados.iterrows():
                valores = row.tolist()
                if filtrar and row['nota'] < filtro:
                    continue
                tabela.insert("", "end", values=valores)


def criar_tabela():
    global tabela
    global dados

    frame_tabela = tk.Frame(window)
    frame_tabela.grid(column=0, row=5, columnspan=4, padx=10, pady=10)
    
    colunas = ("Nome", "Idade", "Curso", "Nota")
    tabela = ttk.Treeview(frame_tabela, columns=colunas, show="headings", height=8)
    
    for col in colunas:
        tabela.heading(col, text=col)
        tabela.column(col, width=140, anchor="center")
    
    if (len(dados) > 0):
        global filtro
        filtrar = filtro != None
        for item in dados:
            if filtrar and item['nota'] < filtro:
                continue
            tabela.insert("", "end", values=item)
    
    scrollbar = ttk.Scrollbar(frame_tabela, orient="vertical", command=tabela.yview)
    tabela.configure(yscrollcommand=scrollbar.set)
    
    tabela.grid(column=0, row=0, sticky="nsew")
    scrollbar.grid(column=1, row=0, sticky="ns")

criar_tabela()

window.mainloop()