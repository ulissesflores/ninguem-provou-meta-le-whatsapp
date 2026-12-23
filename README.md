<div align="center">

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/brand/banner-en-dark.svg">
  <img alt="ninguem-provou-meta-le-whatsapp: 25 quotations, each with the sha256 of its source: 14 located by the code in the embedded text on every run, 11 by hash alone." src="assets/brand/banner-en-light.svg" width="100%">
</picture>

**The verification dossier of a report on end-to-end encryption in WhatsApp and Instagram: each literal quotation it records carries its source, the sha256 of the file and a verbatim anchor, and the code re-checks what the repository can re-check.**

**English** · [Português (Brasil)](README.pt-BR.md) · [Español](README.es.md) · [Italiano](README.it.md) · [עברית](README.he.md)

![licenses: Apache-2.0 and CC-BY-4.0](https://img.shields.io/badge/licenses-Apache--2.0%20%2B%20CC--BY--4.0-blue)
![python 3.11 | 3.12](https://img.shields.io/badge/python-3.11%20%7C%203.12-blue)
![tests: 13 passing](https://img.shields.io/badge/tests-13_passing-brightgreen)
![reproducible: SHA-256 chain](https://img.shields.io/badge/reproducible-SHA--256_chain-brightgreen)
[![OpenSSF Best Practices](https://www.bestpractices.dev/projects/18557/badge)](https://www.bestpractices.dev/projects/18557)

</div>

> [!IMPORTANT]
> **Finding.** The dossier records **25** literal quotations. For **14** of them the code finds the anchor verbatim in a source
> file embedded in this repository, after one declared normalization of quotation marks, dashes and spaces. The other 11 rest on
> their declared sha256 alone, so their text is not checked here. **4** quotations differed from their source in the first
> published wording; each difference is declared in `data/citacoes.json`.

Report: [I found no proof that Meta reads your WhatsApp. What I found seems worse to me](https://ulissesflores.com/en/artigos/ninguem-provou-meta-le-whatsapp)
(English edition, 2026-08-26, rewritten 2026-12-23) · also in [Português (Brasil)](https://ulissesflores.com/artigos/ninguem-provou-meta-le-whatsapp) ·
[Español](https://ulissesflores.com/es/artigos/ninguem-provou-meta-le-whatsapp) ·
[Italiano](https://ulissesflores.com/it/artigos/ninguem-provou-meta-le-whatsapp) ·
[עברית](https://ulissesflores.com/he/artigos/ninguem-provou-meta-le-whatsapp). The dossier does not repeat the argument of
the report: it lets anyone check its quotations. Reference language of the data: Portuguese (Brazil); anchors are kept in the
language of the source.

**Corrections.** What was wrong in the report, and the archived whitepaper up to edition 10: [CORRECTIONS.md](CORRECTIONS.md). The quotations in `data/citacoes.json` are those of the text of 2026-09-02; the text of 2026-12-23 is shorter and links its own sources.

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/brand/cards-en-dark.svg">
  <img alt="14/25 quotations whose anchor the code finds in an embedded source; 43/549 files embedded and re-hashed on every run, of 549 inventoried; 246/361 manifest rows record an Internet Archive capture; 99 record none; 4 quotations whose first published wording differed from the source" src="assets/brand/cards-en-light.svg" width="100%">
</picture>

## What this contributes

1. **For 14 of the 25 quotations, the anchor is a test assertion.** Every phrase in `data/citacoes.json` has its source, the `sha256` of the file
   and the **verbatim anchor in the original language**, once, not once per translation. For the 14 quotations whose source
   file is embedded, the test fails if the anchor is not in the file or the hash differs. The published wording and its
   translation sit beside the anchor and are not compared by code.
2. **A manifest with an external witness.** `data/manifest.jsonl` joins the research ledger (`data/sources.jsonl`) with the
   local custody inventory and with the Internet Archive capture found for each source, where there is one. The documented
   method (`docs/metodo.md`) is to take the capture nearest to the collection date, not the latest; this repository does not
   re-run that selection.
3. **Divergence declared, not hidden.** Where the published text departed from its source, the field `divergencia` records the
   difference. Four quotations carry one (table below).

## At a glance

| | |
|---|---|
| Quotations | 25: 14 whose anchor the code finds in the embedded text (tier `local`), 11 by declared sha256 only (tier `dossie`) |
| Files with a sha256 | 549 in `data/custodia.jsonl`, 43 embedded in `docs/fontes-oficiais/` (24 text files, 18 PDF, 1 HTML error page) |
| Manifest | 361 rows, 342 distinct ids, 338 distinct URLs; every row collected on 2026-08-25 |
| Internet Archive | 246 rows record a capture, 16 rows are classified as already archived (14 of them are web.archive.org URLs), 99 record none (64 of them have no custody record in the manifest either) |
| Declared divergences | 4 (C01, C02, C10, C16) |
| Seal | one `chain_hash` SHA-256 over 55 files |
| Tests | 13, run with `pytest` |

## See it work

<p align="center">
<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/demo/verify-dark.gif">
  <img alt="Terminal recording: python3 -I code/make_provenance.py --verify recomputes the seal and prints provenance verified, then python3 -I code/verificar.py re-checks the 25 quotations and the custody of the 43 embedded files" src="assets/demo/verify-light.gif" width="760">
</picture>
</p>

## Quick start

```bash
git clone https://github.com/ulissesflores/ninguem-provou-meta-le-whatsapp.git
cd ninguem-provou-meta-le-whatsapp
pip install -r requirements.txt
python code/make_provenance.py --verify   # first: does this tree match the committed seal?
python run_all.py                         # then: verify quotations, run the tests, rebuild the seal
```

`run_all.py` rebuilds `output/` (the seal included) before it verifies it, so it replicates the pipeline but is not an
integrity check: the integrity check is `--verify`, run first on the tree as cloned, as the CI does. Expected output of
`run_all.py`, at the end:

```text
=== 1/3 verificacao (hashes + ancoras verbatim) ===
citacoes: 25  (tier local: 14, tier dossie: 11)
custodia: 549 declarados, 43 conferidos no repo
=== 2/3 testes ===
13 passed
=== 3/3 proveniencia ===
provenance verified: <chain_hash>

OK — dossie verificado e selado.
```

## Results

What the dossier holds, and what the code re-checks on every run. The bars count different units (files, rows, quotations) and
each one says which.

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/brand/chart-en-dark.svg">
  <img alt="What the dossier holds and what the code re-checks (counts, different units): Files inventoried with a sha256 549; Manifest rows (sources) 361; Manifest rows with a capture recorded 246; Files embedded and re-hashed 43; Quotations whose anchor the code finds 14; Quotations held by sha256 only 11" src="assets/brand/chart-en-light.svg" width="100%">
</picture>

| Tier | Quotations | What the repository checks |
|---|---|---|
| `local` | 14 | the sha256 of the embedded file, and the verbatim anchor inside its text |
| `dossie` | 11 | that a 64-character sha256 is declared (`tests_readme/` also checks that it is hexadecimal and equals its custody record); the source file is not embedded, so its content is not read here |

Of the 11 in tier `dossie`, 7 have an Internet Archive capture recorded in the manifest: 6 for the same URL or file, and
C02 for the HTML capture of the quoted text file. 4 (C01, C03, C19a, C19b) have none in the manifest; for C19a and C19b the
quotation record itself names a Wayback capture dated 2026-08-20, which the manifest does not list. Of the 246 manifest
rows with a recorded capture, 24 are dated after the collection day, 2026-08-25.

**Divergences declared by the author** (each concerns the first published wording and was corrected 2026-09-02; that first version is not in this repository):

| Quotation | What differed in the first published wording |
|---|---|
| C01 | moved the quotation to the third person and dropped one word inside the quotation marks |
| C02 | dropped a comma that is inside the source phrase |
| C10 | attributed the sentence to the pt-BR edition of a page for which the dossier records no capture; the text now cites the English edition |
| C16 | abbreviated the legal text inside the quotation marks, without an ellipsis |

## What is and is not claimed

| Claimed (and tested) | Not claimed |
|---|---|
| Each of the 14 `local` anchors is present verbatim, after the one normalization declared in `code/ancoras.py` (quotation marks, dashes, spaces), in the embedded file whose sha256 equals the declared one | That the 11 `dossie` quotations match their sources: the code checks only that a 64-character sha256 is declared, and the files are not embedded |
| The sha256 of each of the 43 embedded files equals the value in `data/custodia.jsonl`, and every file a quotation cites is in the inventory of 549 | That a capture shows what a page said when it was read: 24 of the manifest rows with a capture are dated after the collection day. Nor that a capture holds the same content as the file |
| The seal recomputes: one `chain_hash` over 55 files | That an Internet Archive capture exists on the date the manifest records, or that it is the nearest one: both are recorded, and this repository neither queries the archive nor re-runs the selection |
| The manifest has the fields of its contract, no row is left pending, and the 64 rows with neither a capture nor a custody record are flagged `orfa` | That the dossier is exhaustive, or that every quoted passage of the report is in `data/citacoes.json`: the completeness gate runs outside this repository, against the text of the report, and is not re-run here (last pass recorded in `REPRODUCIBILITY.md`: 61 of 61 passages classified) |
| | That the reading the report makes of a document is correct: custody certifies the file, not the interpretation. The anchor makes the quotation checkable; it does not judge the conclusion drawn from it |
| | That the wording inside sealed files is as exact as this table: `tests/test_citacoes.py`, `code/verificar.py` and the `principio` field of `data/citacoes.json` say more than the code tests. This table is the correct statement |

**Frozen.** Web pages are snapshots and cannot be captured again. The Instagram help-centre page is a case the dossier
singles out: `REPRODUCIBILITY.md` records that it changed between the captures of 2026-05-05 and 2026-05-13. The inventory holds
the hashes of both; anchor C08 is declared against the capture of 2025-11-11 and anchor C09 against the capture of
2026-05-13. Those pages are not embedded, so this repository cannot re-read them.

## Integrity

`chain_hash` = `661e1ca803addff3e8b765e6de47d4f4e17564a602fe5ec23a72ced0c15e8836` (55 sealed files)

```bash
python code/make_provenance.py --verify
```

The seal recomputes over the code, the tests, the data and the embedded sources, and compares the result with the committed
`output/provenance.json`; the CI runs it before anything rebuilds `output/`. Figures, lockfile, `run_all.py`, README and platform stay outside it, so the seal survives a change of machine. The
art in `assets/`, the README tests in `tests_readme/` and the recordings in `assets/demo/` are outside the seal as well (the
recordings print it).

## Layout

```text
data/          citacoes.json · manifest.jsonl · custodia.jsonl · sources.jsonl
code/          ancoras.py (normalization) · verificar.py (two tiers) · make_provenance.py
docs/          fontes-oficiais/ (43 embedded files) · metodo.md · adr/ · community/ (translated guides and corrections)
tests/         citacoes · custodia · manifest · determinismo
tests_readme/  README numbers and the five-language parity
assets/        brand/ (banner, cards, chart; drawn by code) · demo/ (terminal recording)
output/        provenance.json · hash-chain.md
```

## Contributing, security, license

[CONTRIBUTING.md](CONTRIBUTING.md) · [CODE_OF_CONDUCT.md](CODE_OF_CONDUCT.md) · [SECURITY.md](SECURITY.md) (report
vulnerabilities privately). Code under [Apache-2.0](LICENSES/Apache-2.0.txt); data and documentation under
[CC-BY-4.0](LICENSES/CC-BY-4.0.txt). The content of `docs/fontes-oficiais/` is **not** covered by these licenses, and neither is
the laboratory mark: read the [`NOTICE`](NOTICE). The citation file and the deposit metadata describe the dossier (data and documentation) and name CC-BY-4.0; `codemeta.json` lists both licenses; the OpenSSF answers describe the code, Apache-2.0.

## Author

**Carlos Ulisses Flores**, Codex Hash Research Laboratory

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/brand/lab-lockup-dark.png">
  <img src="assets/brand/lab-lockup-light.png" width="300" alt="Codex Hash Research Laboratory">
</picture>

[![ORCID](https://img.shields.io/badge/ORCID-0000--0002--6034--7765-a6ce39.svg)](https://orcid.org/0000-0002-6034-7765)
[![Website](https://img.shields.io/badge/web-ulissesflores.com-informational.svg)](https://ulissesflores.com)
[![Lattes](https://img.shields.io/badge/Lattes-6905246706890561-informational.svg)](https://lattes.cnpq.br/6905246706890561)

[Project page](https://ulissesflores.com/en/repositorios/ninguem-provou-meta-le-whatsapp)

## Citation

```bibtex
@dataset{flores_2026_dossie_e2ee,
  author  = {Flores, Carlos Ulisses},
  title   = {Não achei prova de que a Meta lê o seu WhatsApp — dossiê de verificação},
  year    = {2026},
  version = {0.1.0},
  url     = {https://ulissesflores.com/artigos/ninguem-provou-meta-le-whatsapp}
}
```

Machine-readable metadata in [`CITATION.cff`](CITATION.cff) and [`codemeta.json`](codemeta.json). **This repository has no DOI**
and is not deposited at Zenodo: it is the verification dossier of a report, not a paper.

## References

- NIST (2015). *Secure Hash Standard (SHS)*, FIPS 180-4. <https://csrc.nist.gov/pubs/fips/180-4/upd1/final>
- Unicode Consortium. *Unicode Normalization Forms*, UAX #15 (the NFC form applied before comparing text).
  <https://www.unicode.org/reports/tr15/>
- Internet Archive. *Wayback Machine*, the external witness of the manifest. <https://archive.org/web/>
