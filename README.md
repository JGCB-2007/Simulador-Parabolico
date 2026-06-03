# ☠ THEBLACK SIMULATOR — Movimiento Parabólico · Colisión

Simulador de movimiento parabólico con detección de colisión entre dos objetos.  
Disponible en **dos versiones**: aplicación de escritorio y web.

---

## 🌐 Ver la Web en vivo

👉 **[https://movimientoparabolico.netlify.app](https://movimientoparabolico.netlify.app)**

> Ábrelo en cualquier navegador, sin instalar nada.

---

## 💻 Descargar la App de Escritorio (Windows)

👉 **[Descargar TheBlackSimulator.exe](https://github.com/JGCB-2007/Simulador-Parabolico/releases/latest/download/TheBlackSimulator.exe)**

> Doble clic para abrir. No requiere Python ni ninguna instalación.

---

## 🌿 Ramas del repositorio

| Rama | Contenido |
|------|-----------|
| `main` | Código fuente de la app de escritorio (Python + Tkinter) |
| `web` | Código fuente de la web (HTML + CSS + JavaScript) |

---

## 🗂️ Estructura — Rama `main` (App escritorio)

```
simulador app/
├── main.py                  ← Punto de entrada
├── fisica.py                ← Ecuaciones físicas puras
├── tema.py                  ← Colores y fuentes
├── build_windows.bat        ← Genera el .exe automáticamente
└── ui/
    ├── app.py               ← Ventana principal + loop
    ├── panel_izquierdo.py   ← Parámetros y botones
    ├── panel_central.py     ← Gráfica + barra de choque
    └── panel_derecho.py     ← Ecuaciones + info
```

## 🗂️ Estructura — Rama `web`

```
theblack_web/
├── index.html               ← Estructura de la página
├── css/
│   └── tema.css             ← Estilos y colores
└── js/
    ├── fisica.js            ← Ecuaciones físicas
    ├── simulador.js         ← Loop de animación + Canvas
    └── ui.js                ← Conexión HTML con simulador
```

---

## ⚙️ Correr la app de escritorio desde el código fuente

Requiere Python 3.11 instalado.

```bash
# 1. Clonar el repositorio (rama main)
git clone https://github.com/JGCB-2007/Simulador-Parabolico.git
cd Simulador-Parabolico

# 2. Instalar dependencias
pip install matplotlib numpy

# 3. Ejecutar
python main.py
```

---

## ⚙️ Correr la web en local

```bash
# 1. Cambiar a la rama web
git checkout web

# 2. Correr el servidor
python server.py

# 3. Abrir en el navegador
http://localhost:8000
```

---

## 📐 Ecuaciones implementadas

```
x(t) = x0 + v·cos(θ)·t
y(t) = y0 + v·sin(θ)·t − ½·g·t²
vx(t) = v·cos(θ)
vy(t) = v·sin(θ) − g·t
d(t) = √[(x1−x2)² + (y1−y2)²]

Choque si: d(t) < tolerancia
```

---

## ✅ Ejemplo con choque garantizado

| Parámetro | Valor |
|-----------|-------|
| v₁ | 25 m/s |
| θ₁ | 60° |
| X₂ | 35 m |
| v₂ | 21.65 m/s |
| θ₂ | 90° |
| Tolerancia | 50 mm |

> **Fórmula del choque perfecto:** `v₂ = v₁ · sen(θ₁)`

---

## 🛠️ Tecnologías

| Versión | Tecnologías |
|---------|-------------|
| App escritorio | Python 3.11, Tkinter, Matplotlib |
| Web | HTML, CSS, JavaScript |
| Android *(próximamente)* | Kotlin, XML |
