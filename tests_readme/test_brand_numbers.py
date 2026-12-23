# SPDX-License-Identifier: Apache-2.0
# Copyright 2026 Carlos Ulisses Flores (Codex Hash Ltda.)
"""The README art and the five README files carry the numbers the dossier's data support.

Purpose
-------
Locks four things: (1) ``assets/brand/facts.json`` and every picture are what
``assets/brand/make_brand.py`` produces from the data files today, and the numbers in
``facts.json`` agree with an independent count made here; (2) each of the five README files
prints the headline numbers formatted for its language; (3) the five files are structurally
equal (same numbers, link targets, sections, tables and pictures), so a translation cannot
drift from the English text; (4) none of this is sealed, so the seal printed in the README is
the one ``output/provenance.json`` holds.

How to run
----------
``python3 -m unittest discover -s tests_readme`` from the repository root. The folder sits
outside ``tests/`` on purpose: ``tests/*.py`` is part of the sealed tree, and the seal is not
changed by the README.

Status
------
Presentation checks; the dossier itself is locked by ``tests/``.

Author
------
Carlos Ulisses Flores, ORCID 0000-0002-6034-7765.
https://github.com/ulissesflores/ninguem-provou-meta-le-whatsapp
"""

from __future__ import annotations

import importlib.util
import json
import re
import sys
import unittest
from collections import Counter
from pathlib import Path
from unittest import mock

RAIZ = Path(__file__).resolve().parent.parent
BRAND = RAIZ / "assets" / "brand"
LANGS = {
    "en": "README.md",
    "pt-BR": "README.pt-BR.md",
    "es": "README.es.md",
    "it": "README.it.md",
    "he": "README.he.md",
}


def _load(name: str, path: Path):
    """Import a module from a file path without touching ``sys.path``."""
    spec = importlib.util.spec_from_file_location(name, path)
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


mb = _load("make_brand", BRAND / "make_brand.py")
prov = _load("make_provenance", RAIZ / "code" / "make_provenance.py")
sys.path.insert(0, str(RAIZ / "code"))
verificar = _load("verificar", RAIZ / "code" / "verificar.py")

NUM = re.compile(r"(?:(?<!\w)[−+-])?\d+(?:[.,]\d+)*")
ALVO = re.compile(r'(?:src|srcset|href)="([^"]+)"|\]\(([^)\s]+)\)')


def _jsonl(rel: str) -> list[dict]:
    """Read one JSON-lines file of the dossier."""
    lines = (RAIZ / rel).read_text(encoding="utf-8").splitlines()
    return [json.loads(line) for line in lines if line.strip()]


def _plain(texto: str) -> str:
    """Drop the left-to-right marks that the Hebrew number format adds."""
    return texto.replace("\u200e", "")


def _normaliza(tok: str) -> str:
    """One form for a number: no thousands separator, dot decimal, hyphen as the sign."""
    t = tok.replace("−", "-")
    if re.fullmatch(r"[-+]?\d{1,3}(?:[.,]\d{3})+", t):
        return re.sub(r"[.,]", "", t)
    return t.replace(",", ".")


def _alvo_canonico(alvo: str) -> str:
    """Map the two targets that differ by language on purpose to one form.

    The report has one edition per language, at ``/<lang>/artigos/...``, and the community
    guides have one translation per language, at ``docs/community/<name>.<lang>.md``.
    """
    alvo = re.sub(r"(ulissesflores\.com)/(?:en|es|it|he)/", r"\1/", alvo)
    return re.sub(
        r"docs/community/(CONTRIBUTING|CODE_OF_CONDUCT|CORRECTIONS)\.[\w-]+\.md", r"\1.md", alvo
    )


def _perfil(texto: str) -> tuple[Counter, Counter, Counter]:
    """Numbers, link targets and structure of a README, comparable across languages."""
    texto = _plain(texto)
    sem_link = ALVO.sub(" ", texto)
    sem_link = re.sub(r"https?://\S+", " ", sem_link)
    sem_link = re.sub(r"`[^`]*`", " ", sem_link)
    nums = Counter(_normaliza(t) for t in NUM.findall(sem_link))
    alvos = Counter(
        _alvo_canonico(a or b)
        for a, b in ALVO.findall(texto)
        if not re.fullmatch(r"README(\.[\w-]+)?\.md", a or b)
        and "img.shields.io" not in (a or b)
        and not re.search(r"assets/brand/(banner|cards|chart)-", a or b)
    )
    linhas = texto.split("\n")
    estrutura = Counter(
        {
            "sections": sum(ln.startswith("## ") for ln in linhas),
            "table rows": sum(ln.startswith("|") for ln in linhas),
            "pictures": texto.count("<picture>"),
            "code blocks": texto.count("```") // 2,
            "callouts": sum(ln.startswith("> [!") for ln in linhas),
        }
    )
    return nums, alvos, estrutura


class TestFatosDaArte(unittest.TestCase):
    """The pictures are generated from the data, never typed."""

    def test_facts_json_e_o_que_o_gerador_mede_hoje(self) -> None:
        """The committed ``facts.json`` equals a fresh measurement."""
        gravado = json.loads((BRAND / "facts.json").read_text(encoding="utf-8"))
        self.assertEqual(gravado, json.loads(json.dumps(mb.measure())))

    def test_fatos_batem_com_uma_contagem_independente(self) -> None:
        """Each headline number agrees with a count made here from the raw files."""
        f = mb.measure()
        citacoes = json.loads((RAIZ / "data" / "citacoes.json").read_text(encoding="utf-8"))
        custodia = _jsonl("data/custodia.jsonl")
        manifest = _jsonl("data/manifest.jsonl")
        embarcados = [p for p in (RAIZ / "docs" / "fontes-oficiais").rglob("*") if p.is_file()]
        selo = json.loads((RAIZ / "output" / "provenance.json").read_text(encoding="utf-8"))
        self.assertEqual(citacoes["total"], len(citacoes["citacoes"]))
        self.assertEqual((f["citations"], f["local"], f["hash_only"]), (25, 14, 11))
        self.assertEqual(len(custodia), len({c["arquivo"] for c in custodia}))
        self.assertEqual((f["inventory"], f["embedded"]), (549, 43))
        self.assertEqual(len(embarcados), 43)
        self.assertEqual(
            (f["embedded_text"], f["embedded_pdf"]),
            (
                sum(p.suffix == ".txt" for p in embarcados),
                sum(p.suffix == ".pdf" for p in embarcados),
            ),
        )
        self.assertEqual((f["embedded_text"], f["embedded_pdf"]), (24, 18))
        contagem = Counter(r["wayback_status"] for r in manifest)
        self.assertEqual(
            (
                f["rows"],
                f["rows_with_capture"],
                f["rows_archive_source"],
                f["rows_without_capture"],
            ),
            (361, 246, 16, 99),
        )
        self.assertEqual(
            contagem, Counter({"ok": 246, "sem-captura": 99, "fonte-ja-e-wayback": 16})
        )
        self.assertEqual((f["row_ids"], f["row_urls"]), (342, 338))
        self.assertEqual(f["rows_orphan"], sum(1 for r in manifest if r["orfa"]))
        self.assertEqual(f["rows_orphan"], 64)
        self.assertEqual(f["captures_after_collection"], 24)
        self.assertEqual({r["coletado_em"][:10] for r in manifest}, {"2026-08-25"})
        self.assertEqual(
            (f["sealed_files"], f["chain_hash"]), (selo["n_arquivos"], selo["chain_hash"])
        )
        self.assertEqual(f["sealed_files"], 55)

    def test_citacoes_sem_captura_sao_as_quatro_declaradas(self) -> None:
        """The four tier-``dossie`` quotations with no recorded capture are named in the README."""
        doc = json.loads((RAIZ / "data" / "citacoes.json").read_text(encoding="utf-8"))
        manifest = _jsonl("data/manifest.jsonl")
        capturadas = [r for r in manifest if r["wayback_status"] != "sem-captura"]
        urls = {r["url"] for r in capturadas}
        arquivos = {Path(r["custodia"]["arquivo"]).stem for r in capturadas if r["custodia"]}
        sem = []
        for c in doc["citacoes"]:
            if (RAIZ / "docs" / "fontes-oficiais" / c["arquivo"]).is_file():
                continue
            if c["url"] not in urls and Path(c["arquivo"]).stem not in arquivos:
                sem.append(c["id"].split("-")[0])
        self.assertEqual(sorted(sem), ["C01", "C03", "C19a", "C19b"])
        f = mb.measure()
        self.assertEqual((f["hash_only_with_capture"], f["hash_only_without_capture"]), (7, 4))

    def test_sete_capturas_sao_seis_exatas_e_uma_por_radical(self) -> None:
        """Six quotations match a capture by URL or file; C02 only by file stem (text vs HTML)."""
        doc = json.loads((RAIZ / "data" / "citacoes.json").read_text(encoding="utf-8"))
        manifest = _jsonl("data/manifest.jsonl")
        capturadas = [r for r in manifest if r["wayback_status"] != "sem-captura"]
        urls = {r["url"] for r in capturadas}
        arquivos = {r["custodia"]["arquivo"] for r in capturadas if r["custodia"]}
        radicais = {Path(a).stem for a in arquivos}
        sem_arquivo = [
            c
            for c in doc["citacoes"]
            if not (RAIZ / "docs" / "fontes-oficiais" / c["arquivo"]).is_file()
        ]
        exatas = [
            c["id"].split("-")[0]
            for c in sem_arquivo
            if c["url"] in urls or c["arquivo"] in arquivos
        ]
        por_radical = [
            c["id"].split("-")[0]
            for c in sem_arquivo
            if c["url"] not in urls
            and c["arquivo"] not in arquivos
            and Path(c["arquivo"]).stem in radicais
        ]
        self.assertEqual((len(exatas), por_radical), (6, ["C02"]))
        f = mb.measure()
        self.assertEqual((f["hash_only_with_exact_capture"], f["hash_only_with_capture"]), (6, 7))

    def test_dezesseis_linhas_ja_arquivadas_catorze_sao_urls_do_wayback(self) -> None:
        """16 rows are classified as already archived; only 14 of them are web.archive.org URLs."""
        manifest = _jsonl("data/manifest.jsonl")
        ja = [r for r in manifest if r["wayback_status"] == "fonte-ja-e-wayback"]
        self.assertEqual(len(ja), 16)
        self.assertEqual(sum(r["url"].startswith("https://web.archive.org/") for r in ja), 14)
        self.assertEqual(mb.measure()["rows_archive_url"], 14)

    def test_registro_das_citacoes_nomeia_as_capturas_que_o_readme_cita(self) -> None:
        """C19a/C19b carry a 2026-08-20 Wayback stamp; C08 and C09 name their capture dates."""
        doc = json.loads((RAIZ / "data" / "citacoes.json").read_text(encoding="utf-8"))
        por_id = {c["id"].split("-")[0]: c for c in doc["citacoes"]}
        for i in ("C19a", "C19b"):
            self.assertIn("wb20260820", por_id[i]["arquivo"])
        self.assertIn("20251111", por_id["C08"]["arquivo"])
        self.assertIn("20260513", por_id["C09"]["arquivo"])

    def test_sha256_declarado_e_hexadecimal_e_igual_ao_da_custodia(self) -> None:
        """Every quotation hash is 64 lowercase hex digits and equals its custody record."""
        doc = json.loads((RAIZ / "data" / "citacoes.json").read_text(encoding="utf-8"))
        custodia = {c["arquivo"]: c["sha256"] for c in _jsonl("data/custodia.jsonl")}
        hexa = re.compile(r"[0-9a-f]{64}")
        for c in doc["citacoes"]:
            self.assertRegex(c["sha256"], hexa, c["id"])
            self.assertEqual(custodia[c["arquivo"]], c["sha256"], c["id"])
        for arquivo, h in custodia.items():
            self.assertRegex(h, hexa, arquivo)

    def test_divergencias_sao_as_quatro_da_tabela(self) -> None:
        """The README table names exactly the quotations that carry a ``divergencia``."""
        doc = json.loads((RAIZ / "data" / "citacoes.json").read_text(encoding="utf-8"))
        ids = sorted(c["id"].split("-")[0] for c in doc["citacoes"] if c.get("divergencia"))
        self.assertEqual(ids, ["C01", "C02", "C10", "C16"])
        self.assertEqual(
            {c["corrigida_em"] for c in doc["citacoes"] if c.get("divergencia")}, {"2026-09-02"}
        )
        for nome in LANGS.values():
            texto = (RAIZ / nome).read_text(encoding="utf-8")
            for i in ids:
                self.assertIn(f"| {i} |", texto, f"{nome} lacks the row of {i}")

    def test_contagem_de_testes_e_versoes_de_python(self) -> None:
        """The badge counts the ``def test_`` of ``tests/`` and the Python versions of the CI."""
        n = sum(
            len(re.findall(r"^def test_", p.read_text(encoding="utf-8"), re.M))
            for p in (RAIZ / "tests").glob("test_*.py")
        )
        self.assertEqual(mb.measure()["tests"], n)
        ci = (RAIZ / ".github" / "workflows" / "ci.yml").read_text(encoding="utf-8")
        self.assertIn('python: ["3.11", "3.12"]', ci)
        for nome in LANGS.values():
            texto = (RAIZ / nome).read_text(encoding="utf-8")
            self.assertIn(f"-{n}_passing-", texto, nome)
            self.assertIn("python-3.11%20%7C%203.12", texto, nome)

    def test_toda_figura_existe_nos_cinco_idiomas_e_dois_temas(self) -> None:
        """Banner, cards and chart exist for each language and theme, with a title for readers."""
        for lang in LANGS:
            for tema in ("light", "dark"):
                for tipo in ("banner", "cards", "chart"):
                    arq = BRAND / f"{tipo}-{lang}-{tema}.svg"
                    self.assertTrue(arq.is_file(), arq.name)
                    self.assertIn("<title>", arq.read_text(encoding="utf-8"))

    def test_figuras_sao_as_que_o_gerador_escreveria(self) -> None:
        """Every SVG is byte for byte what the generator writes from the data today."""
        f = mb.measure()
        for lang in LANGS:
            for tema in ("light", "dark"):
                for tipo, fn in (("banner", mb.banner), ("cards", mb.cards), ("chart", mb.chart)):
                    self.assertEqual(
                        (BRAND / f"{tipo}-{lang}-{tema}.svg").read_text(encoding="utf-8"),
                        fn(mb.SPEC, lang, tema, f),
                        f"{tipo} {lang} {tema}",
                    )

    def test_numeros_nas_figuras(self) -> None:
        """The cards and the chart print the headline numbers in the language's number format."""
        f = mb.measure()
        for lang in LANGS:
            for tema in ("light", "dark"):
                cards = _plain((BRAND / f"cards-{lang}-{tema}.svg").read_text(encoding="utf-8"))
                for mostrado in ("14/25", "43/549", "246/361", "4"):
                    self.assertIn(f">{mostrado}<", cards)
                chart = _plain((BRAND / f"chart-{lang}-{tema}.svg").read_text(encoding="utf-8"))
                for chave in (
                    "inventory",
                    "rows",
                    "rows_with_capture",
                    "embedded",
                    "local",
                    "hash_only",
                ):
                    self.assertIn(f">{_plain(mb.fmt(f[chave], lang))}<", chart)

    def test_logo_escuro_e_o_claro_com_o_tracado_na_cor_do_tema(self) -> None:
        """The dark lockup keeps the alpha of the light one and draws it in the dark-theme ink."""
        _, _, claro = mb._decode_png((BRAND / "lab-lockup-light.png").read_bytes())
        _, _, escuro = mb._decode_png((BRAND / "lab-lockup-dark.png").read_bytes())
        ink = bytes.fromhex(mb.THEMES["dark"]["ink"].lstrip("#"))
        self.assertEqual(claro[3::4], escuro[3::4])
        self.assertTrue(all(escuro[i : i + 3] == ink for i in range(0, len(escuro), 4)))


class TestReadmes(unittest.TestCase):
    """The five README files print the same published numbers."""

    def test_manchetes_em_cada_idioma(self) -> None:
        """Each README prints the headline numbers of the dossier."""
        f = mb.measure()
        for lang, nome in LANGS.items():
            texto = _plain((RAIZ / nome).read_text(encoding="utf-8"))
            for chave in (
                "citations",
                "local",
                "hash_only",
                "hash_only_with_capture",
                "hash_only_without_capture",
                "inventory",
                "embedded",
                "embedded_text",
                "embedded_pdf",
                "rows",
                "row_ids",
                "row_urls",
                "rows_with_capture",
                "rows_archive_source",
                "rows_without_capture",
                "rows_orphan",
                "captures_after_collection",
                "divergences",
                "sealed_files",
            ):
                self.assertIn(_plain(mb.fmt(f[chave], lang)), texto, f"{nome} lacks {chave}")

    def test_selo_impresso_e_o_do_arquivo(self) -> None:
        """The ``chain_hash`` printed in each README is the one in ``output/provenance.json``."""
        selo = json.loads((RAIZ / "output" / "provenance.json").read_text(encoding="utf-8"))
        self.assertEqual(prov.construir()["chain_hash"], selo["chain_hash"])
        for nome in LANGS.values():
            self.assertIn(selo["chain_hash"], (RAIZ / nome).read_text(encoding="utf-8"), nome)

    def test_readme_e_arte_ficam_fora_do_selo(self) -> None:
        """Nothing this change adds is inside the sealed tree, so the seal does not move."""
        selados = [rel for rel, _ in prov.arquivos()]
        for rel in selados:
            self.assertFalse(rel.startswith(("assets/", "tests_readme/", "docs/adr/")), rel)
            self.assertFalse(re.fullmatch(r"README[\w.-]*\.md", rel), rel)
        self.assertEqual(len(selados), 55)

    def test_gate_de_completude_e_61_de_61_como_em_reproducibility(self) -> None:
        """The figure the README quotes for the out-of-repository gate is in REPRODUCIBILITY.md."""
        repro = (RAIZ / "REPRODUCIBILITY.md").read_text(encoding="utf-8")
        self.assertIn("**61 de 61** trechos classificados", repro)
        for nome in LANGS.values():
            self.assertIn("61", (RAIZ / nome).read_text(encoding="utf-8"), nome)

    def test_seletor_de_idiomas_e_destaque_do_corrente(self) -> None:
        """The selector links the four other editions and shows the current one in bold."""
        for lang, nome in LANGS.items():
            topo = (RAIZ / nome).read_text(encoding="utf-8").split("> [!IMPORTANT]")[0]
            for outro, arq in LANGS.items():
                if outro == lang:
                    self.assertNotIn(f"]({arq})", topo, nome)
                else:
                    self.assertIn(f"]({arq})", topo, nome)
            self.assertEqual(topo.count("**"), 2 + 2, nome)

    def test_paridade_com_o_ingles(self) -> None:
        """Numbers, link targets and structure of each translation equal the English text's."""
        n_en, a_en, e_en = _perfil((RAIZ / LANGS["en"]).read_text(encoding="utf-8"))
        for lang, nome in LANGS.items():
            if lang == "en":
                continue
            n, a, e = _perfil((RAIZ / nome).read_text(encoding="utf-8"))
            self.assertEqual(dict(n_en - n), {}, f"{nome}: numbers missing")
            self.assertEqual(dict(n - n_en), {}, f"{nome}: numbers added")
            # The project page is the same page in another language.
            for alvos in (a_en, a):
                for alvo in [x for x in alvos if "/repositorios/" in x]:
                    alvos["project page"] += alvos.pop(alvo)
            self.assertEqual(dict(a_en - a), {}, f"{nome}: link targets missing")
            self.assertEqual(dict(a - a_en), {}, f"{nome}: link targets added")
            self.assertEqual(dict(e_en), dict(e), f"{nome}: structure differs")

    def test_cada_readme_aponta_o_artigo_no_proprio_idioma_primeiro(self) -> None:
        """The first report link of each README is the edition in its own language."""
        esperado = {
            "en": "https://ulissesflores.com/en/artigos/",
            "pt-BR": "https://ulissesflores.com/artigos/",
            "es": "https://ulissesflores.com/es/artigos/",
            "it": "https://ulissesflores.com/it/artigos/",
            "he": "https://ulissesflores.com/he/artigos/",
        }
        for lang, nome in LANGS.items():
            texto = (RAIZ / nome).read_text(encoding="utf-8")
            primeiro = re.search(r"\]\((https://ulissesflores\.com/[^)]*artigos/[^)]*)\)", texto)
            self.assertTrue(primeiro.group(1).startswith(esperado[lang]), nome)

    def test_todo_arquivo_local_citado_existe(self) -> None:
        """Every local image, link or recording a README names exists in the tree."""
        for nome in LANGS.values():
            texto = (RAIZ / nome).read_text(encoding="utf-8")
            for a, b in ALVO.findall(texto):
                alvo = (a or b).split("#")[0]
                if not alvo or re.match(r"[a-z]+:", alvo):
                    continue
                self.assertTrue(
                    (RAIZ / alvo).exists(), f"{nome} names {alvo}, which does not exist"
                )


class TestAConferenciaReprova(unittest.TestCase):
    """The check of a ``local`` quotation fails when the anchor or the hash is wrong."""

    def _falhas(self, **troca: str) -> list[str]:
        """Run the check with one ``local`` quotation changed in memory."""
        doc = json.loads((RAIZ / "data" / "citacoes.json").read_text(encoding="utf-8"))
        alvo = next(c for c in doc["citacoes"] if verificar.embarcado(c["arquivo"]))
        alvo.update(troca)
        with mock.patch.object(verificar, "carregar_citacoes", return_value=doc):
            return verificar.verificar_citacoes()["falhas"]

    def test_sem_mudanca_nao_ha_falha(self) -> None:
        """The control: the data as committed passes."""
        self.assertEqual(self._falhas(), [])

    def test_ancora_ausente_da_fonte_reprova(self) -> None:
        """A sentence that is not in the source is reported."""
        falhas = self._falhas(ancora="this sentence is not in the source")
        self.assertEqual(len(falhas), 1)
        self.assertIn("ancora nao encontrada", falhas[0])

    def test_hash_diferente_reprova(self) -> None:
        """A declared sha256 that is not the one of the file is reported."""
        falhas = self._falhas(sha256="0" * 64)
        self.assertEqual(len(falhas), 1)
        self.assertIn("sha256 nao bate", falhas[0])


if __name__ == "__main__":
    unittest.main()
