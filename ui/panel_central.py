"""
======================================================================
MÓDULO: ui/panel_central.py
======================================================================
Panel central: barra de estado de choque, info de posiciones en
tiempo real y la gráfica Matplotlib embebida con las trayectorias.
======================================================================
"""

import tkinter as tk
import matplotlib
matplotlib.use("TkAgg")
from matplotlib.backends.backend_tkagg import FigureCanvasTkAgg
from matplotlib.figure import Figure
import matplotlib.patches as mpatches

from tema import (BG_DARK, BG_PANEL2, BG_PLOT, FG_GRAY, FG_WHITE,
                  ACCENT_GREEN, ACCENT_YEL, COLOR_OBJ1, COLOR_OBJ2,
                  BORDER, BG_CHOQUE_SI, FG_CHOQUE_SI,
                  BG_CHOQUE_NO, FG_CHOQUE_NO,
                  BG_CHOQUE_OFF, FG_CHOQUE_OFF)


class PanelCentral(tk.Frame):
    """
    Frame central que contiene:
      - Barra de estado de choque (siempre visible)
      - Fila con posición y velocidad de ambos objetos
      - Gráfica Matplotlib con trayectorias animadas
      - Checkboxes de opciones visuales
    """

    def __init__(self, parent, on_toggle):
        super().__init__(parent, bg=BG_DARK)
        self._on_toggle = on_toggle
        self._build()

    # ─────────────────── CONSTRUCCIÓN ────────────────────

    def _build(self):
        self._barra_choque()
        self._fila_info()
        self._grafica()
        self._checkboxes()

    def _barra_choque(self):
        """Barra de estado siempre visible que muestra si hubo choque."""
        self.frm_status = tk.Frame(self, bg=BG_CHOQUE_OFF, height=52)
        self.frm_status.pack(fill="x", pady=(0, 4))
        self.frm_status.pack_propagate(False)

        self.lbl_choque = tk.Label(
            self.frm_status,
            text="Simulación lista  —  presiona INICIAR",
            font=("Courier New", 11, "bold"),
            fg=FG_CHOQUE_OFF,
            bg=BG_CHOQUE_OFF
        )
        self.lbl_choque.place(relx=0.5, rely=0.5, anchor="center")

    def _fila_info(self):
        """Fila con posición y velocidad actual de cada objeto."""
        info = tk.Frame(self, bg=BG_PANEL2)
        info.pack(fill="x", pady=(0, 4))

        # Objeto 1
        fo1 = tk.Frame(info, bg=BG_PANEL2)
        fo1.pack(side="left", padx=16, pady=4)
        tk.Label(fo1, text="● Proyectil (Objeto 1)",
                 font=("Courier New", 8, "bold"),
                 fg=COLOR_OBJ1, bg=BG_PANEL2).pack(anchor="w")
        self.lpos1 = tk.Label(fo1, text="x: 0.00 m   y: 0.00 m",
                               font=("Courier New", 8),
                               fg=FG_WHITE, bg=BG_PANEL2)
        self.lpos1.pack(anchor="w")
        self.lvel1 = tk.Label(fo1, text="vx: 0.00   vy: 0.00 m/s",
                               font=("Courier New", 8),
                               fg=FG_GRAY, bg=BG_PANEL2)
        self.lvel1.pack(anchor="w")

        # Objeto 2
        fo2 = tk.Frame(info, bg=BG_PANEL2)
        fo2.pack(side="right", padx=16, pady=4)
        tk.Label(fo2, text="● Objetivo (Objeto 2)",
                 font=("Courier New", 8, "bold"),
                 fg=COLOR_OBJ2, bg=BG_PANEL2).pack(anchor="e")
        self.lpos2 = tk.Label(fo2, text="x: 0.00 m   y: 0.00 m",
                               font=("Courier New", 8),
                               fg=FG_WHITE, bg=BG_PANEL2)
        self.lpos2.pack(anchor="e")
        self.lvel2 = tk.Label(fo2, text="vx: 0.00   vy: 0.00 m/s",
                               font=("Courier New", 8),
                               fg=FG_GRAY, bg=BG_PANEL2)
        self.lvel2.pack(anchor="e")

    def _grafica(self):
        """Crea la figura Matplotlib embebida."""
        self.fig = Figure(figsize=(7, 5), dpi=96, facecolor=BG_PLOT)
        self.ax  = self.fig.add_subplot(111)
        self._estilo_ax()
        self.canvas = FigureCanvasTkAgg(self.fig, master=self)
        self.canvas.get_tk_widget().pack(fill="both", expand=True)

    def _checkboxes(self):
        """Checkboxes de opciones de visualización."""
        bot = tk.Frame(self, bg=BG_PANEL2, pady=3)
        bot.pack(fill="x")
        tk.Label(bot, text="GRÁFICAS:", font=("Courier New", 8, "bold"),
                 fg=ACCENT_YEL, bg=BG_PANEL2).pack(side="left", padx=8)

        self.ck1 = self._ck(bot, "Trayectoria Obj 1", COLOR_OBJ1, True)
        self.ck2 = self._ck(bot, "Trayectoria Obj 2", COLOR_OBJ2, True)
        self.ckv = self._ck(bot, "Vectores velocidad", FG_GRAY,   False)
        self.ckg = self._ck(bot, "Rejilla",            FG_GRAY,   False)

    # ─────────────────── ACTUALIZACIÓN ───────────────────

    def actualizar_labels(self, p1, p2, v1, v2):
        """Actualiza los textos de posición y velocidad."""
        self.lpos1.config(text=f"x: {p1[0]:.2f} m   y: {p1[1]:.2f} m")
        self.lvel1.config(text=f"vx: {v1[0]:.2f}   vy: {v1[1]:.2f} m/s")
        self.lpos2.config(text=f"x: {p2[0]:.2f} m   y: {p2[1]:.2f} m")
        self.lvel2.config(text=f"vx: {v2[0]:.2f}   vy: {v2[1]:.2f} m/s")

    def mostrar_choque(self, d_mm: float, t: float):
        """Activa la barra verde de choque detectado."""
        self.frm_status.config(bg=BG_CHOQUE_SI)
        self.lbl_choque.config(
            text=f"¡CHOQUE DETECTADO!   Distancia: {d_mm:.1f} mm   Tiempo: {t:.3f} s",
            fg=FG_CHOQUE_SI, bg=BG_CHOQUE_SI,
            font=("Courier New", 12, "bold")
        )
        self.frm_status.update()
        self.lbl_choque.update()

    def mostrar_sin_choque(self):
        """Activa la barra roja de simulación finalizada sin choque."""
        self.frm_status.config(bg=BG_CHOQUE_NO)
        self.lbl_choque.config(
            text="Simulación finalizada — sin choque",
            fg=FG_CHOQUE_NO, bg=BG_CHOQUE_NO,
            font=("Courier New", 11, "bold")
        )

    def resetear_barra(self):
        """Vuelve la barra al estado inicial."""
        self.frm_status.config(bg=BG_CHOQUE_OFF)
        self.lbl_choque.config(
            text="Simulación lista  —  presiona INICIAR",
            fg=FG_CHOQUE_OFF, bg=BG_CHOQUE_OFF,
            font=("Courier New", 11, "bold")
        )

    def mostrar_simulando(self):
        self.frm_status.config(bg=BG_CHOQUE_OFF)
        self.lbl_choque.config(
            text="Simulando...",
            fg=FG_GRAY, bg=BG_CHOQUE_OFF,
            font=("Courier New", 11, "bold")
        )

    # ─────────────────── DIBUJO ──────────────────────────

    def dibujar(self, traj1_x, traj1_y, traj2_x, traj2_y,
                p1, p2, v1, v2,
                hit_pos, hit_t,
                xmax: float):
        """
        Redibuja la gráfica completa en cada tick de la simulación.

        Parámetros:
            traj1_x/y  : historial de posiciones del objeto 1
            traj2_x/y  : historial de posiciones del objeto 2
            p1, p2     : posición actual de cada objeto
            v1, v2     : velocidad actual de cada objeto
            hit_pos    : posición donde ocurrió el choque (o None)
            hit_t      : tiempo del choque (o None)
            xmax       : límite derecho del eje X
        """
        ax = self.ax
        ax.cla()
        self._estilo_ax()

        if self.ckg.get():
            ax.grid(True, color="#242424", lw=0.5, zorder=0)

        ax.axhline(0, color=BORDER, lw=1.5, zorder=1)

        if self.ck1.get() and traj1_x:
            ax.scatter(traj1_x, traj1_y, s=6,
                       color=COLOR_OBJ1, alpha=0.6, zorder=3)

        if self.ck2.get() and traj2_x:
            ax.scatter(traj2_x, traj2_y, s=6,
                       color=COLOR_OBJ2, alpha=0.6, zorder=3)

        # Posición actual
        ax.plot(*p1, "o", color=COLOR_OBJ1, ms=12, zorder=6)
        ax.plot(*p2, "o", color=COLOR_OBJ2, ms=12, zorder=6)

        # Vectores de velocidad
        if self.ckv.get():
            sc = 0.35
            ax.annotate("", xy=(p1[0]+v1[0]*sc, p1[1]+v1[1]*sc),
                        xytext=p1,
                        arrowprops=dict(arrowstyle="->",
                                        color=COLOR_OBJ1, lw=1.5))
            ax.annotate("", xy=(p2[0]+v2[0]*sc, p2[1]+v2[1]*sc),
                        xytext=p2,
                        arrowprops=dict(arrowstyle="->",
                                        color=COLOR_OBJ2, lw=1.5))

        # Marcador de choque en la gráfica
        if hit_pos:
            circ = mpatches.Circle(hit_pos, 1.0, color=ACCENT_GREEN,
                                   fill=False, lw=2.5, zorder=7)
            ax.add_patch(circ)
            ax.annotate(
                f"CHOQUE\nt={hit_t:.3f}s",
                xy=hit_pos,
                xytext=(hit_pos[0]+4, hit_pos[1]+4),
                fontsize=8, color=ACCENT_GREEN,
                arrowprops=dict(arrowstyle="->",
                                color=ACCENT_GREEN, lw=1.2),
                bbox=dict(boxstyle="round,pad=0.3",
                          fc="#001a00", ec=ACCENT_GREEN)
            )

        ax.set_xlim(0, xmax)
        ax.set_ylim(-2, 40)
        self.canvas.draw_idle()

    def dibujar_preview(self, traj1, traj2, p_ini1, p_ini2, xmax):
        """
        Dibuja la vista previa estática de las trayectorias
        antes de iniciar la simulación.
        """
        ax = self.ax
        ax.cla()
        self._estilo_ax()
        ax.axhline(0, color=BORDER, lw=1.5, zorder=1)

        if self.ckg.get():
            ax.grid(True, color="#242424", lw=0.5, zorder=0)

        if self.ck1.get() and traj1:
            ax.scatter(traj1[0], traj1[1], s=5,
                       color=COLOR_OBJ1, alpha=0.6, zorder=3)
            ax.plot(*p_ini1, "o", color=COLOR_OBJ1, ms=10, zorder=5)

        if self.ck2.get() and traj2:
            ax.scatter(traj2[0], traj2[1], s=5,
                       color=COLOR_OBJ2, alpha=0.6, zorder=3)
            ax.plot(*p_ini2, "o", color=COLOR_OBJ2, ms=10, zorder=5)

        ax.set_xlim(0, xmax)
        ax.set_ylim(-2, 40)
        self.canvas.draw_idle()

    # ─────────────────── HELPERS ─────────────────────────

    def _estilo_ax(self):
        ax = self.ax
        ax.set_facecolor(BG_PLOT)
        for sp in ax.spines.values():
            sp.set_color(BORDER)
        ax.tick_params(colors=FG_GRAY, labelsize=8)
        ax.xaxis.label.set_color(FG_GRAY)
        ax.yaxis.label.set_color(FG_GRAY)
        ax.set_xlabel("X (m)", fontsize=9)
        ax.set_ylabel("Y (m)", fontsize=9)
        self.fig.tight_layout(pad=1.2)

    def _ck(self, parent, text, color, default):
        var = tk.BooleanVar(value=default)
        tk.Checkbutton(
            parent, text=text, variable=var,
            font=("Courier New", 8), fg=color,
            bg=BG_PANEL2, selectcolor=BG_DARK,
            activebackground=BG_PANEL2, relief="flat",
            cursor="hand2",
            command=self._on_toggle
        ).pack(side="left", padx=5)
        return var
