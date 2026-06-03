"""
======================================================================
MÓDULO: fisica.py
======================================================================
Contiene todas las ecuaciones del movimiento parabólico y la
detección de colisión. Completamente independiente de la UI.

ECUACIONES IMPLEMENTADAS:
  x(t)  = x0 + v*cos(θ)*t
  y(t)  = y0 + v*sin(θ)*t - ½*g*t²
  vx(t) = v*cos(θ)
  vy(t) = v*sin(θ) - g*t
  d(t)  = √[(x1-x2)² + (y1-y2)²]
======================================================================
"""

import math


def calcular_posicion(x0: float, y0: float, v: float,
                      theta_deg: float, g: float, t: float) -> tuple:
    """
    Calcula la posición (x, y) de un objeto en el instante t.

    Parámetros:
        x0        : posición inicial en X (m)
        y0        : posición inicial en Y (m)
        v         : velocidad inicial (m/s)
        theta_deg : ángulo de lanzamiento en grados
        g         : aceleración gravitacional (m/s²)
        t         : tiempo (s)

    Retorna:
        (x, y) posición en metros
    """
    r = math.radians(theta_deg)
    x = x0 + v * math.cos(r) * t
    y = y0 + v * math.sin(r) * t - 0.5 * g * t * t
    return x, y


def calcular_velocidad(v: float, theta_deg: float,
                       g: float, t: float) -> tuple:
    """
    Calcula las componentes de velocidad (vx, vy) en el instante t.

    Parámetros:
        v         : velocidad inicial (m/s)
        theta_deg : ángulo de lanzamiento en grados
        g         : aceleración gravitacional (m/s²)
        t         : tiempo (s)

    Retorna:
        (vx, vy) velocidades en m/s
    """
    r = math.radians(theta_deg)
    vx = v * math.cos(r)
    vy = v * math.sin(r) - g * t
    return vx, vy


def calcular_distancia(p1: tuple, p2: tuple) -> float:
    """
    Calcula la distancia euclidiana entre dos puntos (x, y).

    d = √[(x1-x2)² + (y1-y2)²]

    Retorna:
        distancia en metros
    """
    return math.sqrt((p1[0] - p2[0]) ** 2 + (p1[1] - p2[1]) ** 2)


def detectar_choque(p1: tuple, p2: tuple, tolerancia_m: float) -> bool:
    """
    Determina si dos objetos han chocado comparando su distancia
    con la tolerancia dada.

    Parámetros:
        p1            : posición (x, y) del objeto 1
        p2            : posición (x, y) del objeto 2
        tolerancia_m  : distancia mínima para considerar choque (metros)

    Retorna:
        True si hay choque, False si no
    """
    return calcular_distancia(p1, p2) <= tolerancia_m


def generar_trayectoria(x0: float, y0: float, v: float,
                        theta_deg: float, g: float,
                        dt: float = 0.02) -> tuple:
    """
    Genera la trayectoria completa de un objeto desde t=0
    hasta que y < 0 (toca el suelo) o se alcanza t=30 s.

    Retorna:
        (lista_x, lista_y) con todos los puntos de la trayectoria
    """
    xs, ys = [x0], [y0]
    t = 0.0
    for _ in range(2000):
        t += dt
        x, y = calcular_posicion(x0, y0, v, theta_deg, g, t)
        xs.append(x)
        ys.append(y)
        if y < 0 and t > dt:
            break
    return xs, ys
