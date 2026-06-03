/**
 * ============================================================
 * simulador.js  –  THEBLACK SIMULATOR
 * ============================================================
 * Gestiona el loop de animación y el dibujo en el Canvas.
 * Usa Fisica para los cálculos y expone métodos para que
 * ui.js pueda iniciar, pausar y detener la simulación.
 *
 * Equivale a la combinación de app.py + panel_central.py
 * de la versión de escritorio.
 * ============================================================
 */

const Simulador = (() => {

  // ── Estado interno ──
  let _corriendo = false;
  let _t         = 0;
  let _rafId     = null;
  let _lastTime  = null;

  let _p         = null;   // parámetros actuales
  let _hit       = false;
  let _hitT      = null;
  let _hitPos    = null;

  // Historial de trayectorias
  let _tx1 = [], _ty1 = [];
  let _tx2 = [], _ty2 = [];

  // Callback hacia ui.js para notificar eventos
  let _onTick   = null;   // (estado) → void
  let _onChoque = null;   // (dMm, t) → void
  let _onFin    = null;   // (hubochoque) → void

  // ── Canvas ──
  const canvas = document.getElementById("canvas");
  const ctx    = canvas.getContext("2d");

  // Ajustar resolución al tamaño real
  function _resizeCanvas() {
    canvas.width  = canvas.offsetWidth;
    canvas.height = canvas.offsetHeight;
  }
  window.addEventListener("resize", _resizeCanvas);

  // ── Coordenadas mundo → pantalla ──
  // El eje Y del canvas va hacia abajo; invertimos para que
  // la simulación tenga Y hacia arriba.
  function _escala(p, xmax) {
    const W = canvas.width;
    const H = canvas.height;
    const pad = { l: 50, r: 20, t: 20, b: 40 };
    const sx = (W - pad.l - pad.r) / xmax;
    const sy = (H - pad.t - pad.b) / 42;   // rango Y: -2 a 40
    return {
      px: pad.l + p.x * sx,
      py: H - pad.b - (p.y + 2) * sy,
      sx, sy, W, H, pad,
    };
  }

  // ════════════════════════════════════════════
  //  DIBUJO
  // ════════════════════════════════════════════

  function _dibujar(p1, p2, v1, v2) {
    _resizeCanvas();
    const W = canvas.width, H = canvas.height;
    const xmax = Math.max(_p.x10, _p.x20) * 1.4 + 10;
    const e = _escala({ x: 0, y: 0 }, xmax);

    // Fondo
    ctx.fillStyle = "#111111";
    ctx.fillRect(0, 0, W, H);

    // Rejilla opcional
    if (document.getElementById("ckg").checked) {
      _dibujarRejilla(xmax, W, H, e);
    }

    // Ejes
    _dibujarEjes(xmax, W, H, e);

    // Trayectorias historial
    if (document.getElementById("ck1").checked) {
      _dibujarPuntos(_tx1, _ty1, "#4da6ff", xmax);
    }
    if (document.getElementById("ck2").checked) {
      _dibujarPuntos(_tx2, _ty2, "#ff5555", xmax);
    }

    // Vectores de velocidad
    if (document.getElementById("ckv").checked) {
      _dibujarVector(p1, v1, "#4da6ff", xmax);
      _dibujarVector(p2, v2, "#ff5555", xmax);
    }

    // Marcador de choque
    if (_hitPos) {
      _dibujarMarcadorChoque(xmax);
    }

    // Objetos actuales
    _dibujarObjeto(p1, "#4da6ff", xmax);
    _dibujarObjeto(p2, "#ff5555", xmax);
  }

  function _dibujarPreview() {
    _resizeCanvas();
    const W = canvas.width, H = canvas.height;
    if (!_p) return;
    const xmax = Math.max(_p.x10, _p.x20) * 1.4 + 10;
    const e = _escala({ x: 0, y: 0 }, xmax);

    ctx.fillStyle = "#111111";
    ctx.fillRect(0, 0, W, H);

    if (document.getElementById("ckg").checked) {
      _dibujarRejilla(xmax, W, H, e);
    }
    _dibujarEjes(xmax, W, H, e);

    if (document.getElementById("ck1").checked) {
      const t1 = Fisica.generarTrayectoria(_p.x10, _p.y10, _p.v1, _p.a1, _p.g);
      _dibujarPuntos(t1.xs, t1.ys, "#4da6ff", xmax);
      _dibujarObjeto({ x: _p.x10, y: _p.y10 }, "#4da6ff", xmax);
    }
    if (document.getElementById("ck2").checked) {
      const t2 = Fisica.generarTrayectoria(_p.x20, _p.y20, _p.v2, _p.a2, _p.g);
      _dibujarPuntos(t2.xs, t2.ys, "#ff5555", xmax);
      _dibujarObjeto({ x: _p.x20, y: _p.y20 }, "#ff5555", xmax);
    }
  }

  function _dibujarRejilla(xmax, W, H, e) {
    ctx.strokeStyle = "#242424";
    ctx.lineWidth = 0.5;
    // Líneas verticales cada 10 m
    for (let x = 0; x <= xmax; x += 10) {
      const px = _escala({ x, y: 0 }, xmax).px;
      ctx.beginPath(); ctx.moveTo(px, e.pad.t); ctx.lineTo(px, H - e.pad.b); ctx.stroke();
    }
    // Líneas horizontales cada 5 m
    for (let y = 0; y <= 40; y += 5) {
      const py = _escala({ x: 0, y }, xmax).py;
      ctx.beginPath(); ctx.moveTo(e.pad.l, py); ctx.lineTo(W - e.pad.r, py); ctx.stroke();
    }
  }

  function _dibujarEjes(xmax, W, H, e) {
    // Suelo (y=0)
    const y0 = _escala({ x: 0, y: 0 }, xmax).py;
    ctx.strokeStyle = "#444444";
    ctx.lineWidth = 1.5;
    ctx.beginPath();
    ctx.moveTo(e.pad.l, y0);
    ctx.lineTo(W - e.pad.r, y0);
    ctx.stroke();

    // Labels eje X
    ctx.fillStyle = "#888888";
    ctx.font = "11px Courier New";
    ctx.textAlign = "center";
    for (let x = 0; x <= xmax; x += 10) {
      const px = _escala({ x, y: 0 }, xmax).px;
      ctx.fillText(x, px, H - e.pad.b + 14);
    }
    ctx.fillText("X (m)", W / 2, H - 4);

    // Labels eje Y
    ctx.textAlign = "right";
    for (let y = 0; y <= 40; y += 10) {
      const py = _escala({ x: 0, y }, xmax).py;
      ctx.fillText(y, e.pad.l - 6, py + 4);
    }
    ctx.save();
    ctx.translate(12, H / 2);
    ctx.rotate(-Math.PI / 2);
    ctx.textAlign = "center";
    ctx.fillText("Y (m)", 0, 0);
    ctx.restore();
  }

  function _dibujarPuntos(xs, ys, color, xmax) {
    ctx.fillStyle = color;
    ctx.globalAlpha = 0.6;
    for (let i = 0; i < xs.length; i++) {
      if (ys[i] < 0) continue;
      const e = _escala({ x: xs[i], y: ys[i] }, xmax);
      ctx.beginPath();
      ctx.arc(e.px, e.py, 3, 0, Math.PI * 2);
      ctx.fill();
    }
    ctx.globalAlpha = 1;
  }

  function _dibujarObjeto(p, color, xmax) {
    const e = _escala(p, xmax);
    ctx.beginPath();
    ctx.arc(e.px, e.py, 8, 0, Math.PI * 2);
    ctx.fillStyle = color;
    ctx.fill();
    ctx.strokeStyle = "#ffffff33";
    ctx.lineWidth = 1.5;
    ctx.stroke();
  }

  function _dibujarVector(p, v, color, xmax) {
    const scale = 0.4;
    const e0 = _escala(p, xmax);
    const e1 = _escala({ x: p.x + v.vx * scale, y: p.y + v.vy * scale }, xmax);
    ctx.strokeStyle = color;
    ctx.lineWidth = 1.8;
    ctx.beginPath();
    ctx.moveTo(e0.px, e0.py);
    ctx.lineTo(e1.px, e1.py);
    ctx.stroke();
    // Cabeza de flecha
    const angle = Math.atan2(e1.py - e0.py, e1.px - e0.px);
    ctx.beginPath();
    ctx.moveTo(e1.px, e1.py);
    ctx.lineTo(e1.px - 8 * Math.cos(angle - 0.4), e1.py - 8 * Math.sin(angle - 0.4));
    ctx.lineTo(e1.px - 8 * Math.cos(angle + 0.4), e1.py - 8 * Math.sin(angle + 0.4));
    ctx.closePath();
    ctx.fillStyle = color;
    ctx.fill();
  }

  function _dibujarMarcadorChoque(xmax) {
    const e = _escala(_hitPos, xmax);
    // Círculo verde
    ctx.beginPath();
    ctx.arc(e.px, e.py, 14, 0, Math.PI * 2);
    ctx.strokeStyle = "#00ff88";
    ctx.lineWidth = 2.5;
    ctx.stroke();
    // Etiqueta
    ctx.fillStyle = "#001a00";
    ctx.strokeStyle = "#00ff88";
    ctx.lineWidth = 1;
    const lx = e.px + 20, ly = e.py - 20;
    ctx.fillRect(lx, ly - 16, 90, 22);
    ctx.strokeRect(lx, ly - 16, 90, 22);
    ctx.fillStyle = "#00ff88";
    ctx.font = "bold 10px Courier New";
    ctx.textAlign = "left";
    ctx.fillText(`CHOQUE t=${_hitT.toFixed(2)}s`, lx + 4, ly - 1);
  }

  // ════════════════════════════════════════════
  //  LOOP DE ANIMACIÓN
  // ════════════════════════════════════════════

  /**
   * Loop principal usando requestAnimationFrame.
   * Acumula tiempo real para avanzar la física en pasos de _p.dt.
   */
  function _loop(timestamp) {
    if (!_corriendo) return;

    if (_lastTime === null) _lastTime = timestamp;
    const elapsed = (timestamp - _lastTime) / 1000; // segundos reales
    _lastTime = timestamp;

    // Avanzamos la física en pasos de dt
    let steps = Math.round(elapsed / _p.dt);
    steps = Math.max(1, Math.min(steps, 5)); // máx 5 pasos por frame

    let p1, p2, v1, v2, d;

    for (let s = 0; s < steps; s++) {
      _t += _p.dt;

      p1 = Fisica.calcularPosicion(_p.x10, _p.y10, _p.v1, _p.a1, _p.g, _t);
      p2 = Fisica.calcularPosicion(_p.x20, _p.y20, _p.v2, _p.a2, _p.g, _t);
      v1 = Fisica.calcularVelocidad(_p.v1, _p.a1, _p.g, _t);
      v2 = Fisica.calcularVelocidad(_p.v2, _p.a2, _p.g, _t);
      d  = Fisica.calcularDistancia(p1, p2);

      // Historial
      if (p1.y >= 0) { _tx1.push(p1.x); _ty1.push(p1.y); }
      if (p2.y >= 0) { _tx2.push(p2.x); _ty2.push(p2.y); }

      // Detección de choque
      if (!_hit && Fisica.detectarChoque(p1, p2, _p.tol)) {
        _hit    = true;
        _hitT   = _t;
        _hitPos = { ...p1 };
        if (_onChoque) _onChoque(d * 1000, _t);
      }
    }

    // Dibujar y notificar UI
    _dibujar(p1, p2, v1, v2);
    if (_onTick) _onTick({ p1, p2, v1, v2, d, t: _t });

    // Fin de simulación
    if (p1.y < -1 && p2.y < -1) {
      _corriendo = false;
      if (_onFin) _onFin(_hit);
      return;
    }

    _rafId = requestAnimationFrame(_loop);
  }

  // ════════════════════════════════════════════
  //  API PÚBLICA
  // ════════════════════════════════════════════

  function iniciar(params, { onTick, onChoque, onFin }) {
    if (_corriendo) return;
    _p        = params;
    _t        = 0;
    _hit      = false;
    _hitT     = null;
    _hitPos   = null;
    _tx1 = [params.x10]; _ty1 = [params.y10];
    _tx2 = [params.x20]; _ty2 = [params.y20];
    _lastTime = null;
    _onTick   = onTick;
    _onChoque = onChoque;
    _onFin    = onFin;
    _corriendo = true;
    _rafId = requestAnimationFrame(_loop);
  }

  function pausar() {
    _corriendo = false;
    if (_rafId) cancelAnimationFrame(_rafId);
  }

  function detener() {
    _corriendo = false;
    if (_rafId) cancelAnimationFrame(_rafId);
    _t = 0; _hit = false; _hitT = null; _hitPos = null;
    _tx1 = []; _ty1 = []; _tx2 = []; _ty2 = [];
    _p = null;
  }

  function preview(params) {
    _p = params;
    _dibujarPreview();
  }

  return { iniciar, pausar, detener, preview };

})();
