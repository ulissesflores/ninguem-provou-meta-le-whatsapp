# Changelog

Formato: [Keep a Changelog](https://keepachangelog.com/pt-BR/1.1.0/) · versionamento SemVer.

## [0.1.0] - 2026-09-02

### Adicionado
- `data/citacoes.json` - 25 citacoes literais da reportagem, cada uma com fonte, hash e
  ancora verbatim no idioma original.
- `data/manifest.jsonl` - juncao das 361 fontes do ledger de pesquisa com a custodia local e
  a captura no Internet Archive.
- `data/custodia.jsonl` - sha256 dos 549 arquivos do dossie.
- `docs/fontes-oficiais/` - 43 documentos de tribunal, regulador e manuais da propria empresa,
  reproduzidos integralmente para conferencia.
- Verificacao em dois tiers (`code/verificar.py`), selo `chain_hash` (`code/make_provenance.py`)
  e suite de testes.

### Nota
Versao pre-DOI. A v0.1.0 e um pre-lancamento no GitHub, sem DOI e sem deposito no Zenodo.
