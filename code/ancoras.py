"""Normalizacao declarada para comparacao de ancora verbatim.

A normalizacao e MINIMA e esta escrita aqui por inteiro, de proposito: e o unico ponto em que
o texto da fonte e o texto citado deixam de ser comparados byte a byte. Qualquer coisa alem
disto seria elastico bastante para deixar uma citacao errada passar.
"""

import re
import unicodedata

MAPA = {
    "\u201c": '"',
    "\u201d": '"',
    "\u201e": '"',
    "\u00ab": '"',
    "\u00bb": '"',
    "\u2018": "'",
    "\u2019": "'",
    "\u201a": "'",
    "\u2013": "-",
    "\u2014": "-",
    "\u2212": "-",
    "\u2011": "-",
    "\u00a0": " ",
    "\u2009": " ",
    "\u202f": " ",
    "\ufeff": "",
    "\u00ad": "",
}

# Peca judicial dos EUA traz a numeracao de linha da folha timbrada; o extrator de PDF a
# devolve como linhas contendo SO 1-2 digitos, no meio da frase citada. Remove-las e uma
# limpeza declarada, aplicada ao TEXTO DA FONTE (nunca a ancora) e registrada por citacao.
LINHA_JUDICIAL = re.compile(r"^[ \t]*\d{1,2}[ \t]*$", re.M)

LIMPEZAS = {
    "numeracao-de-linha-judicial": lambda s: LINHA_JUDICIAL.sub("", s),
}


def norm(s: str, limpeza: str | None = None) -> str:
    """Normaliza texto para comparacao de ancora.

    Parameters
    ----------
    s : str
        Texto bruto, da fonte ou da ancora.
    limpeza : str or None
        Nome de uma limpeza declarada em ``LIMPEZAS``, aplicada so ao texto da fonte.

    Returns
    -------
    str
        Texto normalizado.
    """
    s = unicodedata.normalize("NFC", s)
    for a, b in MAPA.items():
        s = s.replace(a, b)
    if limpeza:
        s = LIMPEZAS[limpeza](s)
    return re.sub(r"\s+", " ", s).strip()
