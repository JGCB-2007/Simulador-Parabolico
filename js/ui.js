/**
 * ============================================================
 * ui.js  –  THEBLACK SIMULATOR
 * ============================================================
 * Conecta el HTML con el Simulador. Lee los inputs del DOM,
 * actualiza labels y maneja los eventos de los botones.
 *
 * Equivale a ui/app.py + panel_derecho.py de la versión
 * de escritorio.
 * ============================================================
 */

const UI = (() => {

  // ── Referencias al DOM ──
  const barraChoque = document.getElementById("barra-choque");
  const msgChoque   = document.getElementById("msg-choque");

  const elPos1 = document.getElementById("pos1");
  const elVel1 = document.getElementById("vel1");
  const elPos2 = document.getElementById("pos2");
  const elVel2 = document.getElementById("vel2");

  const liT   = document.getElementById("li-t");
  const liD   = document.getElementById("li-d");
  const liEst = document.getElementById("li-est");
  const liDt  = document.getElementById("li-dt");

  // ── Leer parámetros del DOM ──
  function _getParams() {
    const v = (id) => parseFloat(document.getElementById(id).value);
    const params = {
      x10: v("x10"), y10: v("y10"), v1: v("v1"), a1: v("a1"),
      x20: v("x20"), y20: v("y20"), v2: v("v2"), a2: v("a2"),
      g:   v("g"),   dt:  v("dt"),
      tol: v("tol") / 1000,   // mm → metros
    };
    // Validar que no haya NaN
    for (const [k, val] of Object.entries(params)) {
      if (isNaN(val)) {
        alert(`El parámetro "${k}" no es un número válido.`);
        return null;
      }
    }
    return params;
  }

  // ── Actualizar labels de posición/velocidad ──
  function _actualizarLabels({ p1, p2, v1, v2, d, t }) {
    elPos1.textContent = `x: ${p1.x.toFixed(2)} m   y: ${p1.y.toFixed(2)} m`;
    elVel1.textContent = `vx: ${v1.vx.toFixed(2)}   vy: ${v1.vy.toFixed(2)} m/s`;
    elPos2.textContent = `x: ${p2.x.toFixed(2)} m   y: ${p2.y.toFixed(2)} m`;
    elVel2.textContent = `vx: ${v2.vx.toFixed(2)}   vy: ${v2.vy.toFixed(2)} m/s`;
    liT.textContent   = `${t.toFixed(3)} s`;
    liD.textContent   = `${(d * 1000).toFixed(1)} mm`;
  }

  // ── Barra de estado ──
  function _barraOff(msg = "Simulación lista — presiona INICIAR") {
    barraChoque.className = "barra-choque barra-off";
    msgChoque.textContent = msg;
  }

  function _barraSi(dMm, t) {
    barraChoque.className = "barra-choque barra-si";
    msgChoque.textContent =
      `¡CHOQUE DETECTADO!   Distancia: ${dMm.toFixed(1)} mm   Tiempo: ${t.toFixed(3)} s`;
  }

  function _barraNo() {
    barraChoque.className = "barra-choque barra-no";
    msgChoque.textContent = "Simulación finalizada — sin choque";
  }

  // ── Estado info ──
  function _setEstado(texto, color = "#f0f0f0") {
    liEst.textContent = texto;
    liEst.style.color = color;
  }

  // ════════════════════════════════════════════
  //  CONTROLES PÚBLICOS
  // ════════════════════════════════════════════

  /**
   * Inicia la simulación leyendo los parámetros actuales del DOM.
   */
  function iniciar() {
    const params = _getParams();
    if (!params) return;

    liDt.textContent = `${params.dt.toFixed(3)} s`;
    _barraOff("Simulando...");
    _setEstado("Corriendo", "#00e676");

    Simulador.iniciar(params, {

      // Se llama en cada frame con el estado actual
      onTick: (estado) => {
        _actualizarLabels(estado);
        if (!estado._hit) {
          liD.textContent = `${(estado.d * 1000).toFixed(1)} mm`;
        }
      },

      // Se llama una sola vez cuando se detecta choque
      onChoque: (dMm, t) => {
        _barraSi(dMm, t);
        _setEstado("¡CHOQUE!", "#00ff88");
        liD.textContent = `${dMm.toFixed(1)} mm`;
        liT.textContent = `${t.toFixed(3)} s`;
      },

      // Se llama cuando ambos objetos tocan el suelo
      onFin: (huboChoque) => {
        if (!huboChoque) _barraNo();
        _setEstado("Finalizado", "#ffcc00");
      },
    });
  }

  /**
   * Pausa la simulación sin resetear el estado.
   */
  function pausar() {
    Simulador.pausar();
    _setEstado("Pausado", "#ffcc00");
  }

  /**
   * Detiene y reinicia completamente la simulación.
   */
  function detener() {
    Simulador.detener();
    _barraOff();
    _setEstado("Detenido", "#999999");
    liT.textContent = "0.000 s";
    liD.textContent = "— mm";

    // Volver a mostrar preview
    const params = _getParams();
    if (params) {
      liDt.textContent = `${params.dt.toFixed(3)} s`;
      Simulador.preview(params);
    }

    // Resetear labels
    elPos1.textContent = "x: 0.00 m   y: 0.00 m";
    elVel1.textContent = "vx: 0.00   vy: 0.00 m/s";
    elPos2.textContent = "x: 0.00 m   y: 0.00 m";
    elVel2.textContent = "vx: 0.00   vy: 0.00 m/s";
  }

  /**
   * Redibuja el preview estático cuando cambian checkboxes o params.
   */
  function preview() {
    const params = _getParams();
    if (params) Simulador.preview(params);
  }

  // ── Inicializar preview al cargar ──
  window.addEventListener("load", () => {
    const params = _getParams();
    if (params) {
      liDt.textContent = `${params.dt.toFixed(3)} s`;
      Simulador.preview(params);
    }
  });

  // ── Redibujar preview al cambiar cualquier input ──
  document.querySelectorAll("input[type=number]").forEach((el) => {
    el.addEventListener("change", preview);
  });

  return { iniciar, pausar, detener, preview };

})();
