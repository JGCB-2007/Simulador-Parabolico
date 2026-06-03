"""
======================================================================
MÓDULO: ui/panel_izquierdo.py
======================================================================
Panel izquierdo: parámetros de los objetos, configuración
y botones de control (Iniciar / Pausar / Detener).
======================================================================
"""

import tkinter as tk
from tema import (BG_DARK, BG_PANEL, BG_ENTRY, FG_GRAY,
                  ACCENT_BLUE, ACCENT_RED, ACCENT_GREEN,
                  ACCENT_YEL, BORDER, FONT_BOLD, FONT_SMALL)


class PanelIzquierdo(tk.Frame):
    """
    Frame izquierdo que contiene:
      - Parámetros del Proyectil (Objeto 1)
      - Parámetros del Objetivo  (Objeto 2)
      - Configuración general (g, Δt, tolerancia)
      - Botones INICIAR / PAUSAR / DETENER
    """

    def __init__(self, parent, on_iniciar, on_pausar, on_detener):
        super().__init__(parent, bg=BG_DARK, width=245)
        self.pack_propagate(False)

        self._on_iniciar = on_iniciar
        self._on_pausar  = on_pausar
        self._on_detener = on_detener

        self._build()

    # ─────────────────── CONSTRUCCIÓN ────────────────────

    def _build(self):
        self._sec("PARÁMETROS")

        s1 = self._fsec("PROYECTIL (OBJETO 1)", ACCENT_BLUE)
        self.vx1 = self._row(s1, "Posición X₁ (m)",    "0")
        self.vy1 = self._row(s1, "Posición Y₁ (m)",    "0")
        self.vv1 = self._row(s1, "Velocidad v₁ (m/s)", "25")
        self.va1 = self._row(s1, "Ángulo θ₁ (°)",      "60")

        s2 = self._fsec("OBJETIVO (OBJETO 2)", ACCENT_RED)
        self.vx2 = self._row(s2, "Posición X₂ (m)",    "35")
        self.vy2 = self._row(s2, "Posición Y₂ (m)",    "0")
        self.vv2 = self._row(s2, "Velocidad v₂ (m/s)", "21.65")
        self.va2 = self._row(s2, "Ángulo θ₂ (°)",      "90")

        sc = self._fsec("CONFIGURACIÓN", ACCENT_YEL)
        self.vg   = self._row(sc, "Gravedad g (m/s²)",      "9.81")
        self.vdt  = self._row(sc, "Δt (s)",                 "0.01")
        self.vtol = self._row(sc, "Tolerancia choque (mm)", "50")

        self._botones()

    def _botones(self):
        bf = tk.Frame(self, bg=BG_DARK)
        bf.pack(fill="x", pady=(8, 2))

        tk.Button(bf, text="▶  INICIAR",
            font=FONT_BOLD, bg="#1a5c1a", fg=ACCENT_GREEN,
            relief="flat", pady=8, cursor="hand2",
            command=self._on_iniciar
        ).pack(fill="x", pady=2)

        tk.Button(bf, text="⏸  PAUSAR",
            font=FONT_BOLD, bg="#3a3a1a", fg=ACCENT_YEL,
            relief="flat", pady=8, cursor="hand2",
            command=self._on_pausar
        ).pack(fill="x", pady=2)

        tk.Button(bf, text="■  DETENER / REINICIAR",
            font=FONT_BOLD, bg="#5c1a1a", fg=ACCENT_RED,
            relief="flat", pady=8, cursor="hand2",
            command=self._on_detener
        ).pack(fill="x", pady=2)

    # ─────────────────── LECTURA DE PARÁMETROS ───────────

    def get_params(self) -> dict:
        """
        Lee y retorna todos los parámetros ingresados por el usuario.
        Lanza ValueError si algún campo no es numérico.
        """
        return dict(
            x10 = float(self.vx1.get()),
            y10 = float(self.vy1.get()),
            v1  = float(self.vv1.get()),
            a1  = float(self.va1.get()),
            x20 = float(self.vx2.get()),
            y20 = float(self.vy2.get()),
            v2  = float(self.vv2.get()),
            a2  = float(self.va2.get()),
            g   = float(self.vg.get()),
            dt  = float(self.vdt.get()),
            tol = float(self.vtol.get()) / 1000.0,  # mm → metros
        )

    # ─────────────────── HELPERS UI ──────────────────────

    def _sec(self, texto):
        tk.Label(self, text=texto, font=("Courier New", 9, "bold"),
                 fg=ACCENT_YEL, bg=BG_DARK, anchor="w"
                 ).pack(fill="x", padx=4, pady=(8, 2))

    def _fsec(self, titulo, color):
        outer = tk.Frame(self, bg=BORDER, bd=1)
        outer.pack(fill="x", pady=2, padx=2)
        inner = tk.Frame(outer, bg=BG_PANEL, padx=6, pady=4)
        inner.pack(fill="x")
        tk.Label(inner, text=titulo, font=FONT_SMALL + ("bold",),
                 fg=color, bg=BG_PANEL, anchor="w"
                 ).pack(fill="x", pady=(0, 3))
        return inner

    def _row(self, parent, label, default):
        row = tk.Frame(parent, bg=BG_PANEL)
        row.pack(fill="x", pady=1)
        tk.Label(row, text=label, font=FONT_SMALL,
                 fg=FG_GRAY, bg=BG_PANEL, width=22, anchor="w"
                 ).pack(side="left")
        var = tk.StringVar(value=default)
        tk.Entry(row, textvariable=var, font=("Courier New", 9),
                 bg=BG_ENTRY, fg="#f0f0f0", insertbackground="#f0f0f0",
                 relief="flat", width=8, justify="right"
                 ).pack(side="right")
        return var
