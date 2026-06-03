"""
======================================================================
MÓDULO: ui/app.py
======================================================================
Ventana principal de la aplicación. Conecta los tres paneles con
el motor de física y gestiona el loop de simulación.

Responsabilidades:
  - Crear y organizar los tres paneles (izquierdo, central, derecho)
  - Controlar el loop de animación con after()
  - Llamar a fisica.py en cada tick
  - Pasar los resultados a los paneles para que se actualicen
======================================================================
"""

import tkinter as tk
from tkinter import messagebox

import fisica
from tema import BG_DARK, ACCENT_YEL, FG_WHITE, FG_GRAY
from ui.panel_izquierdo import PanelIzquierdo
from ui.panel_central   import PanelCentral
from ui.panel_derecho   import PanelDerecho


class App(tk.Tk):
    """
    Ventana principal del simulador.

    Flujo:
      1. El usuario ajusta parámetros en PanelIzquierdo
      2. Presiona INICIAR  → _iniciar() arranca el loop _tick()
      3. Cada tick calcula posiciones con fisica.py
      4. Pasa resultados a PanelCentral (gráfica) y PanelDerecho (info)
      5. Si detecta choque → notifica a PanelCentral
      6. PAUSAR detiene el loop sin resetear; DETENER resetea todo
    """

    def __init__(self):
        super().__init__()
        self.title("THEBLACK SIMULATOR – Movimiento Parabólico · Colisión")
        self.configure(bg=BG_DARK)
        self.minsize(1150, 700)

        # ── Estado interno ──
        self._run    = False
        self._t      = 0.0
        self._hit    = False
        self._hit_t  = None
        self._hit_p  = None
        self._aid    = None
        self._p      = None
        self._tx1, self._ty1 = [], []
        self._tx2, self._ty2 = [], []

        self._build_ui()
        self._preview()

    # ─────────────────── CONSTRUCCIÓN UI ─────────────────

    def _build_ui(self):
        self._header()

        main = tk.Frame(self, bg=BG_DARK)
        main.pack(fill="both", expand=True, padx=6, pady=(0, 6))

        # Panel izquierdo — parámetros y botones
        self.izq = PanelIzquierdo(
            main,
            on_iniciar=self._iniciar,
            on_pausar =self._pausar,
            on_detener=self._detener
        )
        self.izq.pack(side="left", fill="y", padx=(0, 5))

        # Panel central — gráfica
        self.centro = PanelCentral(main, on_toggle=self._preview)
        self.centro.pack(side="left", fill="both", expand=True)

        # Panel derecho — ecuaciones e info
        self.der = PanelDerecho(main)
        self.der.pack(side="right", fill="y", padx=(5, 0))

    def _header(self):
        h = tk.Frame(self, bg="#080808", pady=7)
        h.pack(fill="x")
        tk.Label(h, text="☠ THEBLACK SIMULATOR",
                 font=("Courier New", 14, "bold"),
                 fg=FG_WHITE, bg="#080808").pack(side="left", padx=12)
        tk.Label(h, text="MOVIMIENTO PARABÓLICO – COLISIÓN",
                 font=("Courier New", 13, "bold"),
                 fg=FG_WHITE, bg="#080808").pack(side="left", expand=True)
        tk.Label(h, text="Choque si d(t) < tolerancia",
                 font=("Courier New", 8),
                 fg=FG_GRAY, bg="#080808").pack(side="right", padx=12)

    # ─────────────────── PREVIEW ESTÁTICO ────────────────

    def _preview(self):
        """Muestra las trayectorias completas antes de iniciar."""
        p = self._get_params()
        if not p:
            return

        t1 = fisica.generar_trayectoria(p["x10"], p["y10"], p["v1"], p["a1"], p["g"])
        t2 = fisica.generar_trayectoria(p["x20"], p["y20"], p["v2"], p["a2"], p["g"])
        xmax = max(p["x10"], p["x20"]) * 1.4 + 10

        self.centro.dibujar_preview(
            traj1   = t1,
            traj2   = t2,
            p_ini1  = (p["x10"], p["y10"]),
            p_ini2  = (p["x20"], p["y20"]),
            xmax    = xmax
        )

    # ─────────────────── CONTROLES ───────────────────────

    def _iniciar(self):
        if self._run:
            return
        p = self._get_params()
        if not p:
            return

        self._p   = p
        self._t   = 0.0
        self._hit = False
        self._hit_t = None
        self._hit_p = None
        self._tx1, self._ty1 = [p["x10"]], [p["y10"]]
        self._tx2, self._ty2 = [p["x20"]], [p["y20"]]

        self.centro.mostrar_simulando()
        self.der.actualizar(0.0, 0.0, "Corriendo", p["dt"])
        self._run = True
        self._tick()

    def _pausar(self):
        self._run = False
        if self._aid:
            self.after_cancel(self._aid)
        self.der.actualizar(self._t,
                            fisica.calcular_distancia(
                                fisica.calcular_posicion(*self._pos_args(1), self._t),
                                fisica.calcular_posicion(*self._pos_args(2), self._t)
                            ) * 1000 if self._p else 0,
                            "Pausado",
                            self._p["dt"] if self._p else 0.01)

    def _detener(self):
        self._run = False
        if self._aid:
            self.after_cancel(self._aid)
        self._t   = 0.0
        self._hit = False
        self._hit_t = None
        self._hit_p = None
        self._tx1, self._ty1 = [], []
        self._tx2, self._ty2 = [], []
        self.centro.resetear_barra()
        self.der.actualizar(0.0, 0.0, "Detenido", 0.01)
        self._preview()

    # ─────────────────── LOOP PRINCIPAL ──────────────────

    def _tick(self):
        """
        Ciclo principal de la simulación.
        Se llama a sí mismo con after() cada ~dt ms.

        En cada paso:
          1. Avanza el tiempo
          2. Calcula posiciones y velocidades con fisica.py
          3. Detecta choque
          4. Actualiza paneles
          5. Programa el siguiente tick
        """
        if not self._run:
            return

        p = self._p
        self._t += p["dt"]

        # 1. Física
        p1 = fisica.calcular_posicion(p["x10"], p["y10"], p["v1"], p["a1"], p["g"], self._t)
        p2 = fisica.calcular_posicion(p["x20"], p["y20"], p["v2"], p["a2"], p["g"], self._t)
        v1 = fisica.calcular_velocidad(p["v1"], p["a1"], p["g"], self._t)
        v2 = fisica.calcular_velocidad(p["v2"], p["a2"], p["g"], self._t)
        d  = fisica.calcular_distancia(p1, p2)

        # 2. Historial de trayectorias
        if p1[1] >= 0:
            self._tx1.append(p1[0]); self._ty1.append(p1[1])
        if p2[1] >= 0:
            self._tx2.append(p2[0]); self._ty2.append(p2[1])

        # 3. Detección de choque
        if not self._hit and fisica.detectar_choque(p1, p2, p["tol"]):
            self._hit   = True
            self._hit_t = self._t
            self._hit_p = p1
            self.centro.mostrar_choque(d * 1000, self._t)
            self.der.actualizar(self._t, d * 1000, "¡CHOQUE!", p["dt"])

        # 4. Actualizar paneles
        self.centro.actualizar_labels(p1, p2, v1, v2)
        self.centro.dibujar(
            self._tx1, self._ty1, self._tx2, self._ty2,
            p1, p2, v1, v2,
            self._hit_p, self._hit_t,
            xmax=max(p["x10"], p["x20"]) * 1.4 + 10
        )

        if not self._hit:
            self.der.actualizar(self._t, d * 1000, "Corriendo", p["dt"])

        # 5. Fin de simulación
        if p1[1] < -1 and p2[1] < -1:
            self._run = False
            if not self._hit:
                self.centro.mostrar_sin_choque()
                self.der.actualizar(self._t, d * 1000, "Finalizado", p["dt"])
            else:
                self.der.actualizar(self._t, d * 1000, "Finalizado", p["dt"])
            return

        delay = max(10, int(p["dt"] * 1000))
        self._aid = self.after(delay, self._tick)

    # ─────────────────── HELPERS ─────────────────────────

    def _get_params(self) -> dict | None:
        try:
            return self.izq.get_params()
        except ValueError:
            messagebox.showerror(
                "Error de parámetros",
                "Todos los campos deben ser numéricos."
            )
            return None

    def _pos_args(self, obj: int):
        """Retorna los args de posición para calcular_posicion()."""
        p = self._p
        if obj == 1:
            return p["x10"], p["y10"], p["v1"], p["a1"], p["g"]
        return p["x20"], p["y20"], p["v2"], p["a2"], p["g"]
