import tkinter as tk
from tkinter import messagebox
import json
import os

ARQUIVO_DADOS = "dados.json"

atividades = [
    "Validações",
    "Renovações",
    "Alterações",
    "Checklist App",
    "Checklist Base",
    "Checklist Reprovado",
    "Cadastro BRK",
    "Cadastro Frota",
    "ET",
    "TDD",
    "ONB",
    "GRS"
]


def carregar_dados():

    if os.path.exists(ARQUIVO_DADOS):

        try:

            with open(
                ARQUIVO_DADOS,
                "r",
                encoding="utf-8"
            ) as arquivo:

                return json.load(arquivo)

        except:

            pass

    return {
        "operador": "",
        "contadores": {
            atividade: 0
            for atividade in atividades
        }
    }


def salvar_dados():

    dados = {
        "operador": entrada_operador.get(),
        "contadores": contadores
    }

    with open(
        ARQUIVO_DADOS,
        "w",
        encoding="utf-8"
    ) as arquivo:

        json.dump(
            dados,
            arquivo,
            indent=4,
            ensure_ascii=False
        )


def atualizar_total():

    total = sum(contadores.values())

    lbl_total.config(
        text=f"TOTAL: {total}"
    )


def adicionar(nome):

    contadores[nome] += 1

    labels[nome].config(
        text=str(contadores[nome])
    )

    atualizar_total()
    salvar_dados()


def remover(nome):

    if contadores[nome] > 0:

        contadores[nome] -= 1

        labels[nome].config(
            text=str(contadores[nome])
        )

        atualizar_total()
        salvar_dados()


def zerar_contadores():

    resposta = messagebox.askyesno(
        "Confirmação",
        "Deseja realmente zerar todos os contadores?"
    )

    if resposta:

        for atividade in atividades:

            contadores[atividade] = 0

            labels[atividade].config(
                text="0"
            )

        atualizar_total()
        salvar_dados()


# ==========================
# CARREGAR DADOS
# ==========================

dados = carregar_dados()

contadores = dados["contadores"]

# ==========================
# JANELA
# ==========================

janela = tk.Tk()

janela.title("Controle de Produção")
janela.geometry("700x700")
janela.resizable(False, False)

titulo = tk.Label(
    janela,
    text="CONTROLE DE PRODUÇÃO",
    font=("Arial", 16, "bold")
)

titulo.pack(pady=15)

# ==========================
# OPERADOR
# ==========================

frame_operador = tk.Frame(janela)

frame_operador.pack(
    pady=10
)

tk.Label(
    frame_operador,
    text="Operador:",
    font=("Arial", 10, "bold")
).pack(
    side="left"
)

entrada_operador = tk.Entry(
    frame_operador,
    width=35
)

entrada_operador.pack(
    side="left",
    padx=10
)

entrada_operador.insert(
    0,
    dados.get("operador", "")
)

entrada_operador.bind(
    "<KeyRelease>",
    lambda e: salvar_dados()
)

# ==========================
# CONTADORES
# ==========================

frame = tk.Frame(janela)

frame.pack(
    pady=10
)

labels = {}

for linha, atividade in enumerate(atividades):

    tk.Label(
        frame,
        text=atividade,
        width=25,
        anchor="w",
        font=("Arial", 10)
    ).grid(
        row=linha,
        column=0,
        padx=5,
        pady=5
    )

    tk.Button(
        frame,
        text="+",
        width=5,
        command=lambda a=atividade: adicionar(a)
    ).grid(
        row=linha,
        column=1
    )

    tk.Button(
        frame,
        text="-",
        width=5,
        command=lambda a=atividade: remover(a)
    ).grid(
        row=linha,
        column=2
    )

    lbl = tk.Label(
        frame,
        text=str(contadores[atividade]),
        width=8,
        font=("Arial", 10, "bold")
    )

    lbl.grid(
        row=linha,
        column=3
    )

    labels[atividade] = lbl

# ==========================
# TOTAL
# ==========================

lbl_total = tk.Label(
    janela,
    text="TOTAL: 0",
    font=("Arial", 14, "bold")
)

lbl_total.pack(
    pady=20
)

# ==========================
# BOTÃO ZERAR
# ==========================

btn_zerar = tk.Button(
    janela,
    text="ZERAR CONTADORES",
    width=25,
    bg="#d9534f",
    fg="white",
    font=("Arial", 10, "bold"),
    command=zerar_contadores
)

btn_zerar.pack(
    pady=10
)

atualizar_total()

janela.mainloop()