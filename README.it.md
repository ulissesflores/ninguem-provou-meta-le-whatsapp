<div align="center">

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/brand/banner-it-dark.svg">
  <img alt="ninguem-provou-meta-le-whatsapp: 25 citazioni, ciascuna con lo sha256 della fonte: 14 individuate dal codice nel testo incluso a ogni esecuzione, 11 solo per hash." src="assets/brand/banner-it-light.svg" width="100%">
</picture>

**Il dossier di verifica di un'inchiesta sulla crittografia end-to-end in WhatsApp e Instagram: ogni citazione letterale che registra reca la fonte, lo sha256 del file e un'ancora letterale, e il codice ricontrolla ciò che il repository può ricontrollare.**

[English](README.md) · [Português (Brasil)](README.pt-BR.md) · [Español](README.es.md) · **Italiano** · [עברית](README.he.md)

![licenze: Apache-2.0 e CC-BY-4.0](https://img.shields.io/badge/licenses-Apache--2.0%20%2B%20CC--BY--4.0-blue)
![python 3.11 | 3.12](https://img.shields.io/badge/python-3.11%20%7C%203.12-blue)
![test: 13 superati](https://img.shields.io/badge/tests-13_passing-brightgreen)
![riproducibile: catena SHA-256](https://img.shields.io/badge/reproducible-SHA--256_chain-brightgreen)
[![OpenSSF Best Practices](https://www.bestpractices.dev/projects/18557/badge)](https://www.bestpractices.dev/projects/18557)

</div>

> [!IMPORTANT]
> **Risultato.** Il dossier registra **25** citazioni letterali. Per **14** di esse il codice trova l'ancora alla lettera in un file
> di fonte incluso in questo repository, dopo una normalizzazione dichiarata di virgolette, trattini e spazi. Le altre 11 si
> reggono solo sullo sha256 dichiarato, quindi il loro testo non è verificato qui. **4** citazioni differivano dalla fonte nella
> prima formulazione pubblicata; ogni differenza è dichiarata in `data/citacoes.json`.

Inchiesta: [Non ho trovato prove che Meta legga il tuo WhatsApp. Quello che ho trovato mi sembra peggio](https://ulissesflores.com/it/artigos/ninguem-provou-meta-le-whatsapp)
(edizione italiana, 2026-08-26, riscritta il 2026-12-23) · anche in [English](https://ulissesflores.com/en/artigos/ninguem-provou-meta-le-whatsapp) ·
[Português (Brasil)](https://ulissesflores.com/artigos/ninguem-provou-meta-le-whatsapp) ·
[Español](https://ulissesflores.com/es/artigos/ninguem-provou-meta-le-whatsapp) ·
[עברית](https://ulissesflores.com/he/artigos/ninguem-provou-meta-le-whatsapp). Il dossier non ripete l'argomentazione
dell'inchiesta: permette a chiunque di verificarne le citazioni. Lingua di riferimento dei dati: portoghese (Brasile); le
ancore restano nella lingua della fonte.

**Correzioni.** Ciò che era sbagliato nell'inchiesta, e il documento tecnico archiviato fino all'edizione 10: [CORRECTIONS.it.md](docs/community/CORRECTIONS.it.md). Le citazioni di `data/citacoes.json` sono quelle del testo del 2026-09-02; il testo del 2026-12-23 è più breve e rimanda alle proprie fonti con link.

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/brand/cards-it-dark.svg">
  <img alt="14/25 citazioni la cui ancora il codice trova in una fonte inclusa; 43/549 file inclusi, con hash ricalcolato a ogni esecuzione, su 549 inventariati; 246/361 righe del manifest registrano una cattura su Internet Archive; 99 non ne registrano; 4 citazioni la cui prima formulazione pubblicata differiva dalla fonte" src="assets/brand/cards-it-light.svg" width="100%">
</picture>

## Cosa apporta questo repository

1. **Per 14 delle 25 citazioni, l'ancora è un'asserzione di test.** Ogni frase di `data/citacoes.json` ha la sua fonte, lo `sha256` del file
   e l'**ancora letterale nella lingua originale**, una volta, non una per traduzione. Per le 14 citazioni il cui file di fonte
   è incluso, il test fallisce se l'ancora non è nel file o se l'hash differisce. La formulazione pubblicata e la sua
   traduzione stanno accanto all'ancora e il codice non le confronta.
2. **Un manifest con un testimone esterno.** `data/manifest.jsonl` unisce il registro della ricerca (`data/sources.jsonl`) con
   l'inventario di custodia locale e con la cattura di Internet Archive trovata per ogni fonte, quando esiste. Il metodo
   documentato (`docs/metodo.md`) è prendere la cattura più vicina alla data di raccolta, non la più recente; questo
   repository non rifà quella selezione.
3. **Divergenza dichiarata, non nascosta.** Dove il testo pubblicato si è discostato dalla fonte, il campo `divergencia`
   registra la differenza. Quattro citazioni ne portano una (tabella sotto).

## In sintesi

| | |
|---|---|
| Citazioni | 25: 14 la cui ancora il codice trova nel testo incluso (livello `local`), 11 solo per lo sha256 dichiarato (livello `dossie`) |
| File con sha256 | 549 in `data/custodia.jsonl`, 43 inclusi in `docs/fontes-oficiais/` (24 file di testo, 18 PDF, 1 pagina HTML di errore) |
| Manifest | 361 righe, 342 id distinti, 338 URL distinti; tutte raccolte il 2026-08-25 |
| Internet Archive | 246 righe registrano una cattura, 16 righe sono classificate come già archiviate (14 di esse sono URL di web.archive.org), 99 non ne registrano nessuna (64 di esse senza nemmeno un record di custodia nel manifest) |
| Divergenze dichiarate | 4 (C01, C02, C10, C16) |
| Sigillo | un `chain_hash` SHA-256 su 55 file |
| Test | 13, eseguiti con `pytest` |

## Guardalo in azione

<p align="center">
<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/demo/verify-dark.gif">
  <img alt="Registrazione del terminale: python3 -I code/make_provenance.py --verify ricalcola il sigillo e stampa provenance verified, poi python3 -I code/verificar.py ricontrolla le 25 citazioni e la custodia dei 43 file inclusi" src="assets/demo/verify-light.gif" width="760">
</picture>
</p>

## Avvio rapido

```bash
git clone https://github.com/ulissesflores/ninguem-provou-meta-le-whatsapp.git
cd ninguem-provou-meta-le-whatsapp
pip install -r requirements.txt
python code/make_provenance.py --verify   # prima: questo albero corrisponde al sigillo registrato?
python run_all.py                         # poi: controllare le citazioni, eseguire i test, rifare il sigillo
```

`run_all.py` rifà `output/` (sigillo compreso) prima di verificarlo, quindi replica la pipeline ma non è un controllo di
integrità: il controllo di integrità è `--verify`, eseguito per primo sull'albero così come è stato clonato, come fa la CI.
Output atteso di `run_all.py`, alla fine:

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

## Risultati

Ciò che il dossier conserva e ciò che il codice ricontrolla a ogni esecuzione. Le barre contano unità diverse (file, righe,
citazioni) e ciascuna dice quale.

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/brand/chart-it-dark.svg">
  <img alt="Cosa conserva il dossier e cosa il codice ricontrolla (conteggi, unità diverse): File inventariati con sha256 549; Righe del manifest (fonti) 361; Righe del manifest con cattura registrata 246; File inclusi, hash ricalcolato 43; Citazioni la cui ancora il codice trova 14; Citazioni solo per sha256 11" src="assets/brand/chart-it-light.svg" width="100%">
</picture>

| Livello | Citazioni | Cosa controlla il repository |
|---|---|---|
| `local` | 14 | lo sha256 del file incluso e l'ancora letterale dentro il suo testo |
| `dossie` | 11 | che sia dichiarato uno sha256 di 64 caratteri (`tests_readme/` controlla anche che sia esadecimale e uguale al suo record di custodia); il file della fonte non è incluso, quindi il suo contenuto non viene letto qui |

Delle 11 del livello `dossie`, 7 hanno una cattura di Internet Archive registrata nel manifest: 6 per lo stesso URL o lo stesso
file, e C02 per la cattura HTML del file di testo citato. 4 (C01, C03, C19a, C19b) non ne hanno nessuna nel manifest; per C19a e
C19b il record stesso della citazione nomina una cattura di Wayback datata 2026-08-20, che il manifest non elenca. Delle 246
righe del manifest con cattura registrata, 24 sono datate dopo il giorno della raccolta, 2026-08-25.

**Divergenze dichiarate dall'autore** (ciascuna riguarda la prima formulazione pubblicata ed è stata corretta il 2026-09-02; quella prima versione non è in questo repository):

| Citazione | Cosa differiva nella prima formulazione pubblicata |
|---|---|
| C01 | ha portato la citazione alla terza persona e ha soppresso una parola dentro le virgolette |
| C02 | ha soppresso una virgola che sta dentro la frase della fonte |
| C10 | ha attribuito la frase all'edizione pt-BR di una pagina di cui il dossier non registra cattura; il testo ora cita l'edizione inglese |
| C16 | ha abbreviato il testo di legge dentro le virgolette, senza puntini di sospensione |

## Cosa è e cosa non è affermato

| Affermato (e testato) | Non affermato |
|---|---|
| Ciascuna delle 14 ancore `local` è presente alla lettera, dopo l'unica normalizzazione dichiarata in `code/ancoras.py` (virgolette, trattini, spazi), nel file incluso il cui sha256 è uguale a quello dichiarato | Che le 11 citazioni `dossie` coincidano con le fonti: il codice controlla solo che sia dichiarato uno sha256 di 64 caratteri, e i file non sono inclusi |
| Lo sha256 di ciascuno dei 43 file inclusi è uguale al valore di `data/custodia.jsonl`, e ogni file che una citazione cita è nell'inventario di 549 | Che una cattura mostri ciò che una pagina diceva quando fu letta: 24 delle righe del manifest con cattura sono datate dopo il giorno della raccolta. Né che la cattura abbia lo stesso contenuto del file |
| Il sigillo si ricalcola: un `chain_hash` su 55 file | Che esista una cattura di Internet Archive nella data che il manifest registra, o che sia la più vicina: entrambe sono registrate, e questo repository né interroga l'archivio né rifà la selezione |
| Il manifest ha i campi del suo contratto, nessuna riga resta in sospeso, e le 64 righe senza cattura e senza record di custodia sono segnate con `orfa` | Che il dossier sia esaustivo, o che ogni passo citato dell'inchiesta sia in `data/citacoes.json`: il controllo di completezza gira fuori da questo repository, contro il testo dell'inchiesta, e non viene rifatto qui (ultimo passaggio registrato in `REPRODUCIBILITY.md`: 61 passi su 61 classificati) |
| | Che la lettura che l'inchiesta fa di un documento sia corretta: la custodia certifica il file, non l'interpretazione. L'ancora rende verificabile la citazione; non giudica la conclusione che se ne trae |
| | Che il testo dentro i file sigillati sia esatto quanto questa tabella: `tests/test_citacoes.py`, `code/verificar.py` e il campo `principio` di `data/citacoes.json` dicono più di quanto il codice verifichi. Vale ciò che dice questa tabella |

**Congelato.** Le pagine web sono fotografie e non si possono catturare di nuovo. La pagina del centro assistenza di Instagram
è un caso che il dossier mette in evidenza: `REPRODUCIBILITY.md` registra che è cambiata tra le catture del 2026-05-05 e del
2026-05-13. L'inventario conserva gli hash di entrambe; l'ancora C08 è dichiarata contro la cattura del 2025-11-11 e l'ancora
C09 contro la cattura del 2026-05-13. Quelle pagine non sono incluse, quindi questo repository non può rileggerle.

## Integrità

`chain_hash` = `661e1ca803addff3e8b765e6de47d4f4e17564a602fe5ec23a72ced0c15e8836` (55 file sigillati)

```bash
python code/make_provenance.py --verify
```

Il sigillo si ricalcola su codice, test, dati e fonti incluse, e confronta il risultato con il file `output/provenance.json`
registrato; la CI lo esegue prima che qualcosa rifaccia `output/`. Figure, lockfile, `run_all.py`, README e piattaforma restano fuori, perché il sigillo sopravviva al cambio di macchina. La grafica
in `assets/`, i test del README in `tests_readme/` e le registrazioni in `assets/demo/` restano anch'esse fuori dal sigillo (le
registrazioni lo stampano).

## Struttura

```text
data/          citacoes.json · manifest.jsonl · custodia.jsonl · sources.jsonl
code/          ancoras.py (normalizzazione) · verificar.py (due livelli) · make_provenance.py
docs/          fontes-oficiais/ (43 file inclusi) · metodo.md · adr/ · community/ (guide e correzioni tradotte)
tests/         citacoes · custodia · manifest · determinismo
tests_readme/  numeri del README e parità delle cinque lingue
assets/        brand/ (banner, schede, grafico; disegnati da codice) · demo/ (registrazione del terminale)
output/        provenance.json · hash-chain.md
```

## Contribuire, sicurezza, licenza

[CONTRIBUTING](docs/community/CONTRIBUTING.it.md) · [CODE_OF_CONDUCT](docs/community/CODE_OF_CONDUCT.it.md) · [SECURITY.md](SECURITY.md)
(segnala le vulnerabilità in privato). Codice sotto [Apache-2.0](LICENSES/Apache-2.0.txt); dati e documentazione sotto
[CC-BY-4.0](LICENSES/CC-BY-4.0.txt). Il contenuto di `docs/fontes-oficiais/` **non** è coperto da queste licenze, né lo è il
marchio del laboratorio: leggi il [`NOTICE`](NOTICE). Il file di citazione e i metadati del deposito descrivono il dossier (dati e documentazione) e indicano CC-BY-4.0; `codemeta.json` elenca entrambe le licenze; le risposte OpenSSF descrivono il codice, Apache-2.0.

## Autore

**Carlos Ulisses Flores**, Codex Hash Research Laboratory

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/brand/lab-lockup-dark.png">
  <img src="assets/brand/lab-lockup-light.png" width="300" alt="Codex Hash Research Laboratory">
</picture>

[![ORCID](https://img.shields.io/badge/ORCID-0000--0002--6034--7765-a6ce39.svg)](https://orcid.org/0000-0002-6034-7765)
[![Website](https://img.shields.io/badge/web-ulissesflores.com-informational.svg)](https://ulissesflores.com)
[![Lattes](https://img.shields.io/badge/Lattes-6905246706890561-informational.svg)](https://lattes.cnpq.br/6905246706890561)

[Pagina del progetto](https://ulissesflores.com/it/repositorios/ninguem-provou-meta-le-whatsapp)

## Come citare

```bibtex
@dataset{flores_2026_dossie_e2ee,
  author  = {Flores, Carlos Ulisses},
  title   = {Não achei prova de que a Meta lê o seu WhatsApp — dossiê de verificação},
  year    = {2026},
  version = {0.1.0},
  url     = {https://ulissesflores.com/artigos/ninguem-provou-meta-le-whatsapp}
}
```

Metadati leggibili dalle macchine in [`CITATION.cff`](CITATION.cff) e [`codemeta.json`](codemeta.json). **Questo repository non ha
DOI** e non è depositato su Zenodo: è il dossier di verifica di un'inchiesta, non un articolo scientifico.

## Riferimenti

- NIST (2015). *Secure Hash Standard (SHS)*, FIPS 180-4. <https://csrc.nist.gov/pubs/fips/180-4/upd1/final>
- Unicode Consortium. *Unicode Normalization Forms*, UAX #15 (la forma NFC applicata prima di confrontare il testo).
  <https://www.unicode.org/reports/tr15/>
- Internet Archive. *Wayback Machine*, il testimone esterno del manifest. <https://archive.org/web/>
