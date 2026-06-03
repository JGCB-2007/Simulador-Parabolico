# ☠ THEBLACK SIMULATOR — Versión Web

## Cómo correr

```bash
cd theblack_web
python server.py
```

Se abre automáticamente en `http://localhost:8000`

---

## Estructura del proyecto

```
theblack_web/
│
├── index.html          ← Estructura HTML de la página
├── server.py           ← Servidor Python (librería estándar)
│
├── css/
│   └── tema.css        ← Todos los estilos, colores y fuentes
│
└── js/
    ├── fisica.js       ← Ecuaciones físicas puras (sin DOM)
    ├── simulador.js    ← Loop de animación + dibujo en Canvas
    └── ui.js           ← Lee inputs, actualiza labels, maneja botones
```

## Responsabilidad de cada archivo

| Archivo | Tecnología | Qué hace |
|---------|-----------|----------|
| `index.html` | HTML | Estructura y layout de los 3 paneles |
| `css/tema.css` | CSS | Colores, fuentes, grid, animaciones |
| `js/fisica.js` | JavaScript | Ecuaciones: posición, velocidad, distancia, choque |
| `js/simulador.js` | JavaScript | `requestAnimationFrame` loop + dibuja en Canvas |
| `js/ui.js` | JavaScript | Conecta HTML con Simulador, actualiza el DOM |
| `server.py` | Python | Sirve los archivos estáticos en `localhost:8000` |

## Tecnologías usadas

- **HTML** — estructura
- **CSS** — estilos y tema oscuro
- **JavaScript** — física, animación y lógica
- **Python** — servidor HTTP (sin librerías externas)

## Ejemplo con choque garantizado

```
v₁ = 25 m/s    θ₁ = 60°    X₂ = 35 m
v₂ = 21.65 m/s θ₂ = 90°    Tolerancia = 50 mm
```

**Fórmula del choque perfecto:** `v₂ = v₁ · sen(θ₁)`
