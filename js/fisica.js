/**
 * ============================================================
 * fisica.js  –  THEBLACK SIMULATOR
 * ============================================================
 * Motor de física puro. No toca el DOM ni el Canvas.
 * Equivale a fisica.py de la versión de escritorio.
 *
 * ECUACIONES IMPLEMENTADAS:
 *   x(t)  = x0 + v·cos(θ)·t
 *   y(t)  = y0 + v·sin(θ)·t − ½·g·t²
 *   vx(t) = v·cos(θ)
 *   vy(t) = v·sin(θ) − g·t
 *   d(t)  = √[(x1−x2)² + (y1−y2)²]
 * ============================================================
 */

const Fisica = (() => {

  /**
   * Calcula la posición (x, y) de un objeto en el instante t.
   *
   * @param {number} x0        Posición inicial X (m)
   * @param {number} y0        Posición inicial Y (m)
   * @param {number} v         Velocidad inicial (m/s)
   * @param {number} thetaDeg  Ángulo de lanzamiento (°)
   * @param {number} g         Gravedad (m/s²)
   * @param {number} t         Tiempo (s)
   * @returns {{ x: number, y: number }}
   */
  function calcularPosicion(x0, y0, v, thetaDeg, g, t) {
    const r = (thetaDeg * Math.PI) / 180;
    return {
      x: x0 + v * Math.cos(r) * t,
      y: y0 + v * Math.sin(r) * t - 0.5 * g * t * t,
    };
  }

  /**
   * Calcula las componentes de velocidad (vx, vy) en el instante t.
   *
   * @param {number} v         Velocidad inicial (m/s)
   * @param {number} thetaDeg  Ángulo de lanzamiento (°)
   * @param {number} g         Gravedad (m/s²)
   * @param {number} t         Tiempo (s)
   * @returns {{ vx: number, vy: number }}
   */
  function calcularVelocidad(v, thetaDeg, g, t) {
    const r = (thetaDeg * Math.PI) / 180;
    return {
      vx: v * Math.cos(r),
      vy: v * Math.sin(r) - g * t,
    };
  }

  /**
   * Calcula la distancia euclidiana entre dos puntos.
   *
   * d = √[(x1−x2)² + (y1−y2)²]
   *
   * @param {{ x, y }} p1
   * @param {{ x, y }} p2
   * @returns {number} distancia en metros
   */
  function calcularDistancia(p1, p2) {
    return Math.sqrt((p1.x - p2.x) ** 2 + (p1.y - p2.y) ** 2);
  }

  /**
   * Determina si dos objetos han chocado.
   *
   * @param {{ x, y }} p1
   * @param {{ x, y }} p2
   * @param {number} toleranciaM  Distancia mínima en metros
   * @returns {boolean}
   */
  function detectarChoque(p1, p2, toleranciaM) {
    return calcularDistancia(p1, p2) <= toleranciaM;
  }

  /**
   * Genera la trayectoria completa de un objeto desde t=0
   * hasta que y < 0 o se alcanzan 30 s.
   *
   * @returns {{ xs: number[], ys: number[] }}
   */
  function generarTrayectoria(x0, y0, v, thetaDeg, g, dt = 0.05) {
    const xs = [x0], ys = [y0];
    let t = 0;
    for (let i = 0; i < 2000; i++) {
      t += dt;
      const p = calcularPosicion(x0, y0, v, thetaDeg, g, t);
      xs.push(p.x);
      ys.push(p.y);
      if (p.y < 0 && t > dt) break;
    }
    return { xs, ys };
  }

  // API pública
  return {
    calcularPosicion,
    calcularVelocidad,
    calcularDistancia,
    detectarChoque,
    generarTrayectoria,
  };

})();
