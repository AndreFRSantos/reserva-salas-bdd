import os
import sys

# Permite importar salas.py, que está na raiz do projeto
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from salas import SistemaReservas  # noqa: E402


def before_scenario(context, scenario):
    # Cada cenário começa com um sistema vazio
    context.sistema = SistemaReservas()
