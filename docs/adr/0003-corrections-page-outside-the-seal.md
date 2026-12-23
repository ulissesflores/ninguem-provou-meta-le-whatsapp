<!--
SPDX-License-Identifier: CC-BY-4.0
SPDX-FileCopyrightText: 2026 Carlos Ulisses Flores (Codex Hash Ltda.)
-->

# 3. Corrections to the report are published on a dated page, outside the seal

- Status: accepted
- Date: 2026-12-23

## Context

The report was corrected on 2026-12-22 and rewritten on 2026-12-23. Its closing note is short; this repository holds the
corrections, one by one. Two facts bear on this repository. Edition 10 of the WhatsApp whitepaper came out on 2026-10-30,
after the dossier was sealed with edition 9. And `REPRODUCIBILITY.md` said editions 3 to 8 were not in the Internet
Archive, which is wrong for editions 3, 7 and 8.

The seal covers `docs/fontes-oficiais/`, `data/`, `code/` and `tests/`. The rule of the repository is that a correction goes
in a dated erratum or a new version, never in place.

## Decision

1. The list goes in `CORRECTIONS.md`, with Portuguese (Brazil), Spanish, Italian and Hebrew editions in
   `docs/community/`. Each item says what the text said and what is right.
2. Editions 3, 7, 8 and 10 of the whitepaper are recorded by archived address and sha256. The files are not embedded.
3. The wrong sentence in `REPRODUCIBILITY.md` is replaced, and the replacement says it was wrong.
4. `tests_readme/test_corrections.py` locks the parity of the five editions and the hashes the dossier already holds.

## Alternatives considered

- Embed edition 10 in `docs/fontes-oficiais/`: rejected for now. It would change the seal, the counts printed in the five
  README files, the art and the recordings. It belongs in a new version of the dossier.
- Keep the list only on the site: rejected because the closing note of the report is limited to a few lines.

## Consequences

- `python code/make_provenance.py --verify` gives the same result before and after: 55 sealed files.
- `data/citacoes.json` still describes the text of 2026-09-02. The README says so.
