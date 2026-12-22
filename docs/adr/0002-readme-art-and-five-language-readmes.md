<!--
SPDX-License-Identifier: CC-BY-4.0
SPDX-FileCopyrightText: 2026 Carlos Ulisses Flores (Codex Hash Ltda.)
-->

# 2. README art and five-language README drawn from the data; numbers locked by tests

- Status: accepted
- Date: 2026-12-22

## Context

The repository is a verification dossier: its value is that a reader can check what it says. Its README was a single
Portuguese file with no figure and no recording, and six of its statements needed a closer reading than the text gave them
(25 quotations "verified" are 14 matched by code and 11 held by hash; "hash plus capture" holds for 7 of those 11; 43
"documents" are 43 files, many of them PDF and text pairs of the same document; 361 "sources" are 361 manifest rows, 342
distinct ids; "the capture exists on the date pointed" is recorded, not checked; the declared divergences are four, of four
kinds, not three). A README that prints a number must print one the data support, in every language it is written in.

The seal covers `code/*.py`, `tests/*.py`, `data/*.json*` and `docs/fontes-oficiais/`. The README, the lockfile and the
figures are listed as informational, and the seal is printed in the README and in the recordings.

## Decision

1. The README is written in English (`README.md`) with Portuguese (Brazil), Spanish, Italian and Hebrew editions, each with
   the same selector, numbers, link targets, sections, tables and pictures. Each edition links the report in its own
   language first; the five editions of the report exist on the site.
2. The banner, four finding cards and one chart are drawn by `assets/brand/make_brand.py` in five languages and two themes.
   Every figure on them is read from `data/citacoes.json`, `data/custodia.jsonl`, `data/manifest.jsonl` and
   `output/provenance.json`, and written to `assets/brand/facts.json`. The chart mixes units on purpose and each bar names
   its unit; no picture carries a number the data do not hold.
3. The numbers are locked by `tests_readme/test_brand_numbers.py`: `facts.json` against a fresh measurement and against an
   independent count, every SVG byte for byte, the headline numbers in each of the five README files formatted for its
   language, the printed seal against `output/provenance.json`, and the structural parity of the five files.
4. The test lives in `tests_readme/`, not in `tests/`, because `tests/*.py` is sealed: a new file there would change the
   `chain_hash` that the report and the recordings print. A test in `tests_readme/` asserts that nothing added by this change
   is inside the sealed tree. The CI runs it as one more step of the `verify` job.
5. The terminal recordings in `assets/demo/` run `code/make_provenance.py --verify` and `code/verificar.py`, which only read
   the repository. They print the seal, so they stay outside it.
6. The README states claims only as far as the data go. A retrospective count is labelled with its date; what the repository
   does not check (the content of the 11 quotations held by hash alone, the existence of an archive capture on the date the
   manifest records, the completeness gate that runs against the unpublished text of the report) is listed as not claimed.

## Alternatives considered

- Put the test in `tests/`: rejected, it would change the sealed tree and require a new seal and a new number in the report.
- Keep one language: rejected, the report is published in five languages and the dossier is meant to be checked by readers of
  each one.
- Draw the figures by hand or with a chart service: rejected, a figure that is not generated from the data cannot be locked.
- Reseal after the README: not needed, the README is outside the seal.

## Consequences

- `python3 -I code/make_provenance.py --verify` gives the same result before and after this change: 55 sealed files.
- A change in the data that moves a number fails `tests_readme/` until the art and the five README files are regenerated and
  edited together, which is the point.
- Six statements of the previous README were corrected (see the pull request); none of them touches a sealed file.
