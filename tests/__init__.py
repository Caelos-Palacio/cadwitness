"""Pruebas de cadwitness. Todas trabajan sobre el proyecto de ejemplo (ejemplos/soporte_simple) o sobre copias temporales; ninguna escribe en el árbol del repositorio."""
import os, shutil, tempfile
from pathlib import Path

EJEMPLO = Path(__file__).resolve().parents[1] / 'ejemplos' / 'soporte_simple'
_TMP = Path(tempfile.mkdtemp(prefix='cadwitness-suite-'))
shutil.copytree(EJEMPLO, _TMP / 'proyecto', ignore=shutil.ignore_patterns('registro', 'trabajo', 'build', '__pycache__'))
os.environ['CADWITNESS_PROYECTO'] = str(_TMP / 'proyecto')      # copia desechable del ejemplo: la caché, el diario y el registro no tocan el repositorio
os.environ.setdefault('CADWITNESS_TRABAJO_DIR', str(_TMP / 'trabajo'))
os.environ.setdefault('CADWITNESS_REGISTRO_DIR', str(_TMP / 'registro'))
os.environ.setdefault('CADWITNESS_LOCK', str(_TMP / 'cola.lock'))
