"""
======================================================================
server.py  –  THEBLACK SIMULATOR
======================================================================
Servidor HTTP simple con Python para servir la aplicación web.
No requiere instalar nada extra (usa la librería estándar).

Uso:
    python server.py

Luego abrir en el navegador:
    http://localhost:8000
======================================================================
"""

import http.server
import socketserver
import webbrowser
import os

# ── Configuración ──
PUERTO = 8000
DIRECTORIO = os.path.dirname(os.path.abspath(__file__))


class Handler(http.server.SimpleHTTPRequestHandler):
    """
    Sirve archivos estáticos desde el directorio del proyecto.
    Agrega los Content-Type correctos para JS y CSS.
    """

    def __init__(self, *args, **kwargs):
        super().__init__(*args, directory=DIRECTORIO, **kwargs)

    def log_message(self, format, *args):
        # Formato más limpio para los logs
        print(f"  [{self.address_string()}] {format % args}")


def iniciar_servidor():
    with socketserver.TCPServer(("", PUERTO), Handler) as httpd:
        url = f"http://localhost:{PUERTO}"
        print("=" * 50)
        print("  ☠ THEBLACK SIMULATOR — Servidor web")
        print("=" * 50)
        print(f"  Servidor corriendo en: {url}")
        print(f"  Directorio:            {DIRECTORIO}")
        print(f"  Presiona Ctrl+C para detener")
        print("=" * 50)

        # Abrir el navegador automáticamente
        webbrowser.open(url)

        try:
            httpd.serve_forever()
        except KeyboardInterrupt:
            print("\n  Servidor detenido.")


if __name__ == "__main__":
    iniciar_servidor()
