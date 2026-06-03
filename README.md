# ☠ THEBLACK SIMULATOR – Estructura modular

## Instalación

```bash
pip install matplotlib
```

## Ejecución

```bash
cd theblack_simulator
python main.py
```

## Estructura del proyecto

```
theblack_simulator/
│
├── main.py              # Punto de entrada — solo lanza la app
├── fisica.py            # Motor de física (ecuaciones puras)
├── tema.py              # Colores, fuentes y constantes visuales
│
└── ui/
    ├── __init__.py
    ├── app.py           # Ventana principal — conecta todo
    ├── panel_izquierdo.py  # Parámetros + botones
    ├── panel_central.py    # Gráfica Matplotlib + barra de choque
    └── panel_derecho.py    # Ecuaciones + info en tiempo real
```

## Responsabilidad de cada módulo

| Módulo | Qué hace |
|--------|----------|
| `main.py` | Solo instancia `App` y llama `mainloop()` |
| `fisica.py` | Toda la matemática: posición, velocidad, distancia, choque. Sin ningún import de Tkinter |
| `tema.py` | Todos los colores y fuentes en un solo lugar |
| `ui/app.py` | Loop de simulación con `after()`, conecta paneles con física |
| `ui/panel_izquierdo.py` | Entradas de parámetros y botones. Expone `get_params()` |
| `ui/panel_central.py` | Gráfica, barra de choque, labels. Expone `dibujar()`, `mostrar_choque()` |
| `ui/panel_derecho.py` | Ecuaciones estáticas + info dinámica. Expone `actualizar()` |

## Ejemplo con choque garantizado

```
v₁ = 25 m/s    θ₁ = 60°    X₁ = 0    Y₁ = 0
v₂ = 21.65 m/s θ₂ = 90°    X₂ = 35   Y₂ = 0
Tolerancia = 50 mm
```

Fórmula del choque perfecto: **v₂ = v₁ · sen(θ₁)**
