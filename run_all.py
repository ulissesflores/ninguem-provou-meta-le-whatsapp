"""Entry-point unico do dossie: verificacao -> testes -> proveniencia.

Nao ha "resultados" a derivar aqui: o produto deste repo e a VERIFICACAO. Rodar este arquivo
tem de terminar em ``provenance verified`` ou falhar dizendo em que arquivo o selo quebrou.
"""

import pathlib
import subprocess
import sys

RAIZ = pathlib.Path(__file__).resolve().parent


def passo(titulo, cmd):
    """Roda um passo e aborta com o codigo dele se falhar."""
    print(f"\n=== {titulo} ===", flush=True)
    r = subprocess.run(cmd, cwd=RAIZ)
    if r.returncode != 0:
        print(f"FALHA em: {titulo}")
        sys.exit(r.returncode)


def main():
    """Roda a corrente inteira."""
    passo("1/3 verificacao (hashes + ancoras verbatim)",
          [sys.executable, "code/verificar.py"])
    passo("2/3 testes", [sys.executable, "-m", "pytest", "-q"])
    passo("3/3 proveniencia", [sys.executable, "code/make_provenance.py"])
    passo("selo", [sys.executable, "code/make_provenance.py", "--verify"])
    print("\nOK — dossie verificado e selado.")


if __name__ == "__main__":
    main()
