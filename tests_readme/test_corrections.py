# SPDX-License-Identifier: Apache-2.0
# Copyright 2026 Carlos Ulisses Flores (Codex Hash Ltda.)
"""The five editions of the corrections page say the same thing and stay outside the seal.

Purpose
-------
Locks three things: (1) the five files have the same dates, numbers, hashes, link targets and
structure; (2) the hashes of the whitepaper editions kept in the dossier are those of
``data/custodia.jsonl``; (3) no edition of the page is a sealed file.

How to run
----------
``python3 -m unittest discover -s tests_readme`` from the repository root.

Status
------
Presentation checks; the dossier itself is locked by ``tests/``. The archived copies of editions
3, 7, 8 and 10 are not downloaded here, so their hashes are declared, not recomputed.

Author
------
Carlos Ulisses Flores, ORCID 0000-0002-6034-7765.
https://github.com/ulissesflores/ninguem-provou-meta-le-whatsapp
"""

from __future__ import annotations

import json
import re
import sys
import unittest
from collections import Counter
from pathlib import Path

RAIZ = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(RAIZ / "code"))

import make_provenance as prov  # noqa: E402

EDICOES = {
    "en": "CORRECTIONS.md",
    "pt-BR": "docs/community/CORRECTIONS.pt-BR.md",
    "es": "docs/community/CORRECTIONS.es.md",
    "it": "docs/community/CORRECTIONS.it.md",
    "he": "docs/community/CORRECTIONS.he.md",
}
LINK = re.compile(r"\]\(([^)\s]+)\)")


def _perfil(texto: str) -> tuple[Counter, Counter, Counter]:
    """Numbers, external link targets and structure of one edition.

    The Hebrew edition writes dates with a left-to-right mark and non-breaking hyphens, so
    they read year first and a line never splits them.
    """
    texto = texto.replace("\u200e", "").replace("\u2011", "-")
    alvos = Counter(
        re.sub(r"(ulissesflores\.com)/(?:en|es|it|he)/", r"\1/", a)
        for a in LINK.findall(texto)
        if a.startswith("https://")
    )
    sem_milhar = re.sub(r"(?<=\b\d)[.,](?=\d{3}\b)", "", LINK.sub("]", texto))
    numeros = Counter(re.findall(r"\d{4}-\d{2}-\d{2}|[0-9a-f]{64}|\d+", sem_milhar))
    linhas = texto.splitlines()
    estrutura = Counter(
        {p: sum(ln.startswith(p) for ln in linhas) for p in ("# ", "## ", "- ", "| ")}
    )
    return numeros, alvos, estrutura


class TestCorrecoes(unittest.TestCase):
    """Parity, custody and seal of the corrections page."""

    def test_paridade_entre_os_cinco_idiomas(self) -> None:
        """Every edition carries the numbers, links and structure of the English one."""
        base = _perfil((RAIZ / EDICOES["en"]).read_text(encoding="utf-8"))
        for lang, nome in EDICOES.items():
            perfil = _perfil((RAIZ / nome).read_text(encoding="utf-8"))
            for esperado, achado in zip(base, perfil, strict=True):
                self.assertEqual(dict(esperado), dict(achado), lang)

    def test_links_locais_existem(self) -> None:
        """Every relative link resolves to a file of the tree."""
        for nome in EDICOES.values():
            pasta = (RAIZ / nome).parent
            for alvo in LINK.findall((RAIZ / nome).read_text(encoding="utf-8")):
                if not alvo.startswith("https://"):
                    self.assertTrue((pasta / alvo).is_file(), f"{nome}: {alvo}")

    def test_hashes_das_edicoes_do_dossie_sao_os_da_custodia(self) -> None:
        """Editions 1 and 9 print the sha256 recorded in the custody inventory."""
        linhas = (RAIZ / "data" / "custodia.jsonl").read_text(encoding="utf-8").splitlines()
        custodia = {r["arquivo"]: r["sha256"] for r in map(json.loads, filter(str.strip, linhas))}
        texto = (RAIZ / EDICOES["en"]).read_text(encoding="utf-8")
        linhas = re.findall(r"^([0-9a-f]{64})  edition-(\d+)\.pdf$", texto, re.M)
        por_edicao = {edicao: sha for sha, edicao in linhas}
        self.assertEqual(sorted(por_edicao, key=int), ["1", "3", "7", "8", "9", "10"])
        self.assertEqual(por_edicao["1"], custodia["wp-20160405210216.pdf"])
        self.assertEqual(por_edicao["9"], custodia["wp-current.pdf"])

    def test_fora_do_selo(self) -> None:
        """No edition of the page is inside the sealed tree."""
        selados = {rel for rel, _ in prov.arquivos()}
        self.assertFalse(selados & set(EDICOES.values()))


if __name__ == "__main__":
    unittest.main()
