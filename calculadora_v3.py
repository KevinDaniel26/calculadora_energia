import importlib
import sys
import tkinter as tk
from tkinter import ttk, messagebox, simpledialog

NOME_MODULO = "calculadora"   # <-- nome do arquivo do primeiro código (sem .py), na mesma pasta

try:
    ce = importlib.import_module(NOME_MODULO)
except ImportError:
    root = tk.Tk()
    root.withdraw()
    messagebox.showerror(
        "Módulo não encontrado",
        f"Não encontrei o arquivo '{NOME_MODULO}.py' na mesma pasta.\n\n"
        "Edite a variável NOME_MODULO no topo deste arquivo.",
    )
    sys.exit(1)


# ======================================================================
# INTERFACE GRÁFICA
# ======================================================================
COR_FUNDO = "#f4f6f8"
COR_DESTAQUE = "#1f6feb"
COR_BARRA = "#f5a623"


class App(tk.Tk):
    def __init__(self):
        super().__init__()
        self.title("Calculadora da Conta de Energia")
        self.geometry("800x600")
        self.minsize(760, 560)
        self.configure(bg=COR_FUNDO)

        self.aparelhos = ce.aparelhos_iniciais()

        estilo = ttk.Style(self)
        estilo.configure("TNotebook.Tab", padding=(14, 6))
        estilo.configure("Titulo.TLabel", font=("Segoe UI", 15, "bold"),
                         background=COR_FUNDO)

        ttk.Label(self, text="⚡ Calculadora da Conta de Energia",
                  style="Titulo.TLabel").pack(pady=(12, 6))

        self.abas = ttk.Notebook(self)
        self.abas.pack(fill="both", expand=True, padx=12, pady=(0, 12))

        self._montar_aba_aparelhos()
        self._montar_aba_conta()
        self._montar_aba_ranking()
        self._montar_aba_economia()

        self.abas.bind("<<NotebookTabChanged>>", lambda e: self.atualizar_tudo())
        self.atualizar_tudo()

    # ------------------------------------------------------------------
    # ABA 1 - APARELHOS (opções 1, 2 e 7)
    # ------------------------------------------------------------------
    def _montar_aba_aparelhos(self):
        aba = ttk.Frame(self.abas, padding=10)
        self.abas.add(aba, text="Aparelhos")

        # Formulário e botão ficam embaixo (empacotados primeiro) para nunca sumirem
        form = ttk.LabelFrame(aba, text="Cadastrar novo aparelho", padding=10)
        form.pack(side="bottom", fill="x", pady=(10, 0))

        barra = ttk.Frame(aba)
        barra.pack(side="bottom", fill="x", pady=(6, 0))
        ttk.Button(barra, text="Alterar horas do selecionado (duplo clique)",
                   command=self.alterar_horas).pack(side="left")

        colunas = ("nome", "potencia", "horas", "consumo")
        self.tabela = ttk.Treeview(aba, columns=colunas, show="headings", height=11)
        titulos = {"nome": "Aparelho", "potencia": "Potência (W)",
                   "horas": "Horas/dia", "consumo": "Consumo (kWh/mês)"}
        larguras = {"nome": 230, "potencia": 110, "horas": 90, "consumo": 150}
        for c in colunas:
            self.tabela.heading(c, text=titulos[c])
            self.tabela.column(c, width=larguras[c],
                               anchor="w" if c == "nome" else "center")
        self.tabela.pack(side="top", fill="both", expand=True)
        self.tabela.bind("<Double-1>", lambda e: self.alterar_horas())

        self.var_nome = tk.StringVar()
        self.var_pot = tk.StringVar()
        self.var_horas = tk.StringVar()

        ttk.Label(form, text="Nome:").grid(row=0, column=0, sticky="w")
        ttk.Entry(form, textvariable=self.var_nome, width=24).grid(row=0, column=1, padx=6)
        ttk.Label(form, text="Potência (W):").grid(row=0, column=2, sticky="w")
        ttk.Entry(form, textvariable=self.var_pot, width=10).grid(row=0, column=3, padx=6)
        ttk.Label(form, text="Horas/dia:").grid(row=0, column=4, sticky="w")
        ttk.Entry(form, textvariable=self.var_horas, width=8).grid(row=0, column=5, padx=6)
        ttk.Button(form, text="Cadastrar", command=self.cadastrar).grid(row=0, column=6, padx=6)

    def cadastrar(self):
        nome = self.var_nome.get().strip()
        if not nome:
            messagebox.showwarning("Atenção", "Digite o nome do aparelho.")
            return
        try:
            potencia = float(self.var_pot.get().replace(",", "."))
            horas = float(self.var_horas.get().replace(",", "."))
        except ValueError:
            messagebox.showerror("Erro", "Digite valores numéricos válidos para potência e horas.")
            return

        ok, motivo = ce.validar_aparelho(potencia, horas)
        if not ok:
            messagebox.showerror("Entrada inválida", motivo)
            return

        ce.cadastrar_aparelho(self.aparelhos, nome, potencia, horas)
        self.var_nome.set("")
        self.var_pot.set("")
        self.var_horas.set("")
        self.atualizar_tudo()

    def alterar_horas(self):
        selecao = self.tabela.selection()
        if not selecao:
            messagebox.showinfo("Alterar horas", "Selecione um aparelho na tabela.")
            return
        indice = self.tabela.index(selecao[0])
        ap = self.aparelhos[indice]

        nova = simpledialog.askfloat(
            "Alterar horas de utilização",
            f"{ap['nome']}\nHoras atuais: {ap['horas']:g}h\n\nNova quantidade de horas por dia:",
            parent=self,
        )
        if nova is None:
            return

        ok, motivo = ce.validar_aparelho(ap["potencia"], nova)
        if not ok:
            messagebox.showerror("Erro", motivo)
            return

        ap["horas"] = nova
        self.atualizar_tudo()

    # ------------------------------------------------------------------
    # ABA 2 - CONSUMO / CONTA (opções 3, 4 e 5)
    # ------------------------------------------------------------------
    def _montar_aba_conta(self):
        aba = ttk.Frame(self.abas, padding=20)
        self.abas.add(aba, text="Consumo e Conta")

        self.lbl_consumo = self._linha_resumo(aba, 0, "Consumo total estimado:")
        self.lbl_estimado = self._linha_resumo(aba, 1, "Valor estimado da conta:")

        ttk.Separator(aba).grid(row=2, column=0, columnspan=2, sticky="ew", pady=14)

        self.lbl_real_kwh = self._linha_resumo(aba, 3, "Consumo real (fatura):")
        self.lbl_real = self._linha_resumo(aba, 4, "Valor real da fatura:")
        self.lbl_tarifa = self._linha_resumo(aba, 5, "Tarifa da fatura:")

        ttk.Separator(aba).grid(row=6, column=0, columnspan=2, sticky="ew", pady=14)

        self.lbl_dif = self._linha_resumo(aba, 7, "Diferença percentual:")
        self.lbl_dif_texto = ttk.Label(aba, text="", font=("Segoe UI", 10, "italic"))
        self.lbl_dif_texto.grid(row=8, column=0, columnspan=2, sticky="w", pady=(6, 0))

        aba.columnconfigure(1, weight=1)

    def _linha_resumo(self, pai, linha, texto):
        ttk.Label(pai, text=texto, font=("Segoe UI", 11)).grid(
            row=linha, column=0, sticky="w", pady=4)
        valor = ttk.Label(pai, text="-", font=("Segoe UI", 12, "bold"))
        valor.grid(row=linha, column=1, sticky="e", pady=4)
        return valor

    def atualizar_conta(self):
        total_kwh = ce.consumo_total_kwh(self.aparelhos)
        estimativa = ce.valor_conta(total_kwh)
        dif = ce.diferenca_percentual(estimativa, ce.VALOR_REAL_FATURA)

        self.lbl_consumo.config(text=f"{total_kwh:.2f} kWh")
        self.lbl_estimado.config(text=f"R$ {estimativa:.2f}")
        self.lbl_real_kwh.config(text=f"{ce.CONSUMO_REAL_KWH:.2f} kWh")
        self.lbl_real.config(text=f"R$ {ce.VALOR_REAL_FATURA:.2f}")
        self.lbl_tarifa.config(text=f"R$ {ce.TARIFA_KWH:.4f} / kWh")
        self.lbl_dif.config(text=f"{dif:+.2f}%",
                            foreground="#c0392b" if dif > 0 else "#1e8449")

        if dif > 0:
            self.lbl_dif_texto.config(text="A estimativa ficou ACIMA do valor real da fatura.")
        elif dif < 0:
            self.lbl_dif_texto.config(text="A estimativa ficou ABAIXO do valor real da fatura.")
        else:
            self.lbl_dif_texto.config(text="A estimativa é igual ao valor real da fatura.")

    # ------------------------------------------------------------------
    # ABA 3 - RANKING (opção 6)
    # ------------------------------------------------------------------
    def _montar_aba_ranking(self):
        aba = ttk.Frame(self.abas, padding=10)
        self.abas.add(aba, text="Ranking")
        self.canvas = tk.Canvas(aba, bg="white", highlightthickness=1,
                                highlightbackground="#cccccc")
        self.canvas.pack(fill="both", expand=True)
        self.canvas.bind("<Configure>", lambda e: self.atualizar_ranking())

    def atualizar_ranking(self):
        c = self.canvas
        c.delete("all")
        ranking = sorted(
            ((ap["nome"], ce.consumo_mensal_kwh(ap)) for ap in self.aparelhos),
            key=lambda x: x[1], reverse=True,
        )
        if not ranking:
            c.create_text(20, 20, anchor="nw", text="Nenhum aparelho cadastrado.")
            return

        largura = max(c.winfo_width(), 400)
        x_nome, x_barra = 10, 200
        maximo = ranking[0][1] or 1
        espaco_barra = largura - x_barra - 110
        altura_linha = 30

        for i, (nome, consumo) in enumerate(ranking):
            y = 12 + i * altura_linha
            c.create_text(x_nome, y + 10, anchor="w", font=("Segoe UI", 10),
                          text=f"{i + 1}º  {nome}")
            comprimento = max(2, int(espaco_barra * consumo / maximo))
            c.create_rectangle(x_barra, y, x_barra + comprimento, y + 20,
                               fill=COR_DESTAQUE if i == 0 else COR_BARRA, outline="")
            c.create_text(x_barra + comprimento + 6, y + 10, anchor="w",
                          font=("Segoe UI", 10, "bold"), text=f"{consumo:.2f} kWh")

    # ------------------------------------------------------------------
    # ABA 4 - SIMULAR ECONOMIA (opção 8)
    # ------------------------------------------------------------------
    def _montar_aba_economia(self):
        aba = ttk.Frame(self.abas, padding=20)
        self.abas.add(aba, text="Simular Economia")

        self.lbl_maior = ttk.Label(aba, text="", font=("Segoe UI", 12, "bold"))
        self.lbl_maior.grid(row=0, column=0, columnspan=3, sticky="w", pady=(0, 14))

        self.horas_sugeridas = (ce.K % 3) + 1
        ttk.Label(aba, text=f"Redução de uso diária em horas (sugestão {self.horas_sugeridas}h):"
                  ).grid(row=1, column=0, sticky="w")
        self.var_reducao = tk.StringVar(value=str(self.horas_sugeridas))
        ttk.Entry(aba, textvariable=self.var_reducao, width=8).grid(row=1, column=1, padx=8)
        ttk.Button(aba, text="Simular", command=self.simular).grid(row=1, column=2)

        self.lbl_resultado = ttk.Label(aba, text="", font=("Segoe UI", 12), justify="left")
        self.lbl_resultado.grid(row=2, column=0, columnspan=3, sticky="w", pady=20)

    def _aparelho_maior_consumo(self):
        if not self.aparelhos:
            return None
        return max(self.aparelhos, key=ce.consumo_mensal_kwh)

    def atualizar_economia(self):
        ap = self._aparelho_maior_consumo()
        if ap is None:
            self.lbl_maior.config(text="Nenhum aparelho cadastrado.")
        else:
            self.lbl_maior.config(
                text=f"Aparelho de maior consumo: {ap['nome']} "
                     f"({ce.consumo_mensal_kwh(ap):.2f} kWh/mês)")

    def simular(self):
        ap = self._aparelho_maior_consumo()
        if ap is None:
            messagebox.showinfo("Simulação", "Nenhum aparelho cadastrado.")
            return
        try:
            reducao = float(self.var_reducao.get().replace(",", "."))
        except ValueError:
            messagebox.showerror("Erro", "Digite apenas números (ex.: 2 ou 2.5).")
            self.lbl_resultado.config(text="")
            return

        if reducao <= 0:
            messagebox.showerror("Erro", "A redução deve ser maior que 0.")
            return
        if reducao > ap["horas"]:
            messagebox.showwarning(
                "Atenção",
                f"{ap['nome']} é usado {ap['horas']:g}h por dia. "
                "A redução não pode ser maior que isso.")
            return

        economia_diaria = (ap["potencia"] * reducao) / 1000
        economia_mensal = economia_diaria * ce.DIAS_MES
        economia_reais = economia_mensal * ce.TARIFA_KWH

        self.lbl_resultado.config(
            text=f"Reduzindo {reducao:g}h/dia de uso de {ap['nome']}:\n\n"
                 f"   Economia mensal: {economia_mensal:.2f} kWh\n"
                 f"   Economia estimada: R$ {economia_reais:.2f}")

    # ------------------------------------------------------------------
    def atualizar_tabela(self):
        self.tabela.delete(*self.tabela.get_children())
        for ap in self.aparelhos:
            self.tabela.insert("", "end", values=(
                ap["nome"], f"{ap['potencia']:g}", f"{ap['horas']:g}",
                f"{ce.consumo_mensal_kwh(ap):.2f}"))

    def atualizar_tudo(self):
        self.atualizar_tabela()
        self.atualizar_conta()
        self.atualizar_ranking()
        self.atualizar_economia()


if __name__ == "__main__":
    App().mainloop()
