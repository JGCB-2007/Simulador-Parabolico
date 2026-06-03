"""
======================================================================
MÓDULO: ui/panel_derecho.py
======================================================================
Panel derecho: ecuaciones utilizadas, información en tiempo real
y ejemplo con choque precargado.
======================================================================
"""

import tkinter as tk
from tema import (BG_DARK, BG_PANEL, FG_WHITE, FG_GRAY,
                  ACCENT_BLUE, ACCENT_RED, ACCENT_GREEN,
                  ACCENT_YEL, FONT_SMALL)


class PanelDerecho(tk.Frame):
    """
    Frame derecho que contiene:
      - Ecuaciones del movimiento parabólico
      - Panel de información en tiempo real
      - Ejemplo de parámetros con choque garantizado
    """

    def __init__(self, parent):
        super().__init__(parent, bg=BG_DARK, width=275)
        self.pack_propagate(False)
        self._build()

    # ─────────────────── CONSTRUCCIÓN ────────────────────

    def _build(self):
        self._sec("ECUACIONES UTILIZADAS")
        self._ecuaciones()

        self._sec("INFORMACIÓN")
        self._info()

        self._sec("EJEMPLO CON CHOQUE")
        self._ejemplo()

    def _ecuaciones(self):
        ef = tk.Frame(self, bg=BG_PANEL)
        ef.pack(fill="x", padx=4, pady=(0, 8))

        self._esub(ef, "Movimiento parabólico (Obj 1)", ACCENT_BLUE)
        for e in ["x₁(t) = x₁₀ + v₁·cos(θ₁)·t",
                  "y₁(t) = y₁₀ + v₁·sen(θ₁)·t − ½g·t²",
                  "vx₁(t) = v₁·cos(θ₁)",
                  "vy₁(t) = v₁·sen(θ₁) − g·t"]:
            tk.Label(ef, text=e, font=FONT_SMALL,
                     fg=FG_WHITE, bg=BG_PANEL, anchor="w"
                     ).pack(fill="x", padx=10)

        self._esub(ef, "Movimiento parabólico (Obj 2)", ACCENT_RED)
        for e in ["x₂(t) = x₂₀ + v₂·cos(θ₂)·t",
                  "y₂(t) = y₂₀ + v₂·sen(θ₂)·t − ½g·t²",
                  "vx₂(t) = v₂·cos(θ₂)",
                  "vy₂(t) = v₂·sen(θ₂) − g·t"]:
            tk.Label(ef, text=e, font=FONT_SMALL,
                     fg=FG_WHITE, bg=BG_PANEL, anchor="w"
                     ).pack(fill="x", padx=10)

        self._esub(ef, "Distancia y condición de choque", ACCENT_YEL)
        for e in ["d(t) = √[(x₁−x₂)² + (y₁−y₂)²]",
                  "Choque si: d(t) < tolerancia"]:
            tk.Label(ef, text=e, font=FONT_SMALL,
                     fg=FG_WHITE, bg=BG_PANEL, anchor="w"
                     ).pack(fill="x", padx=10)
        tk.Frame(ef, bg=BG_PANEL, height=4).pack()

    def _info(self):
        inf = tk.Frame(self, bg=BG_PANEL)
        inf.pack(fill="x", padx=4, pady=(0, 8))

        self.li_t   = self._irow(inf, "Tiempo actual",      "0.000 s")
        self.li_d   = self._irow(inf, "Distancia objetos",  "— mm")
        self.li_est = self._irow(inf, "Estado",             "Detenido", FG_GRAY)
        self.li_dt  = self._irow(inf, "Paso de tiempo",     "0.01 s")

    def _ejemplo(self):
        ex = tk.Frame(self, bg=BG_PANEL)
        ex.pack(fill="x", padx=4, pady=(0, 4))

        datos = [
            ("v₁",   "25 m/s"),  ("θ₁",  "60°"),
            ("X₁",   "0 m"),     ("Y₁",  "0 m"),
            ("v₂",   "21.65 m/s"), ("θ₂", "90°"),
            ("X₂",   "35 m"),    ("Y₂",  "0 m"),
            ("Tol.", "50 mm"),
        ]
        for k, v in datos:
            row = tk.Frame(ex, bg=BG_PANEL)
            row.pack(fill="x", padx=8, pady=1)
            tk.Label(row, text=k, font=FONT_SMALL, fg=FG_GRAY,
                     bg=BG_PANEL, width=6, anchor="w").pack(side="left")
            tk.Label(row, text=v, font=FONT_SMALL + ("bold",),
                     fg=ACCENT_GREEN, bg=BG_PANEL, anchor="e").pack(side="right")

        tk.Label(self, text="Fórmula: v₂ = v₁·sen(θ₁)",
                 font=("Courier New", 8, "italic"),
                 fg=ACCENT_YEL, bg=BG_DARK
                 ).pack(padx=4, pady=(2, 0), anchor="w")

    # ─────────────────── ACTUALIZACIÓN ───────────────────

    def actualizar(self, t: float, d_mm: float, estado: str, dt: float):
        """Actualiza los valores del panel de información."""
        self.li_t.set(f"{t:.3f} s")
        self.li_d.set(f"{d_mm:.1f} mm")
        self.li_est.set(estado)
        self.li_dt.set(f"{dt:.3f} s")

    # ─────────────────── HELPERS UI ──────────────────────

    def _sec(self, texto):
        tk.Label(self, text=texto, font=("Courier New", 9, "bold"),
                 fg=ACCENT_YEL, bg=BG_DARK, anchor="w"
                 ).pack(fill="x", padx=4, pady=(8, 2))

    def _esub(self, parent, texto, color):
        tk.Label(parent, text=texto, font=FONT_SMALL + ("bold",),
                 fg=color, bg=BG_PANEL, anchor="w"
                 ).pack(fill="x", padx=6, pady=(5, 1))

    def _irow(self, parent, label, val, vc=FG_WHITE):
        row = tk.Frame(parent, bg=BG_PANEL)
        row.pack(fill="x", padx=6, pady=1)
        tk.Label(row, text=label, font=FONT_SMALL,
                 fg=FG_GRAY, bg=BG_PANEL, anchor="w").pack(side="left")
        var = tk.StringVar(value=val)
        tk.Label(row, textvariable=var, font=("Courier New", 9, "bold"),
                 fg=vc, bg=BG_PANEL, anchor="e").pack(side="right")
        return var
