"""Coloca ``code/`` no path para os testes importarem os modulos do dossie."""

import pathlib
import sys

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent.parent / "code"))
