<div align="center">

# Ninguém provou que a Meta lê o seu WhatsApp — dossiê de verificação

**Cada citação literal da reportagem é uma asserção de teste: o texto publicado tem de estar,
verbatim e na língua original, dentro do arquivo cujo `sha256` está neste repositório.**

![licenças](https://img.shields.io/badge/licen%C3%A7as-Apache--2.0%20%2B%20CC--BY--4.0-blue)
![python](https://img.shields.io/badge/python-3.11%20%7C%203.12-blue)
![testes](https://img.shields.io/badge/tests-13_passing-brightgreen)
![proveniência](https://img.shields.io/badge/reproducible-SHA--256_chain-brightgreen)
[![OpenSSF Best Practices](https://www.bestpractices.dev/projects/18557/badge)](https://www.bestpractices.dev/projects/18557)

</div>

> [!IMPORTANT]
> **25 citações** literais verificadas · **549 arquivos** de dossiê inventariados por `sha256` ·
> **43 documentos** de tribunal, regulador e manuais da empresa reproduzidos integralmente ·
> **361 fontes** no manifest, cada uma com URL e, quando existe, a captura no Internet Archive.

Este repositório é o companion de verificação da reportagem
**"Não, ninguém provou que a Meta lê o seu WhatsApp. O que eu encontrei é pior"**
(https://ulissesflores.com/artigos/ninguem-provou-meta-le-whatsapp), publicada em cinco
idiomas. Ele não repete o argumento do texto: ele deixa qualquer pessoa conferir o texto.

## O que este repositório contribui

1. **Citação publicada = asserção de teste.** Toda frase que a reportagem põe entre aspas está
   em `data/citacoes.json` com a fonte, o `sha256` do arquivo e a **âncora verbatim no idioma
   original** — uma vez, não uma por tradução. O teste falha se a âncora não estiver no arquivo.
2. **Manifest com testemunha externa.** `data/manifest.jsonl` junta as 361 fontes do ledger de
   pesquisa com a custódia local e com a captura mais próxima da data de coleta no Internet
   Archive — nunca a mais recente, porque o que interessa é o que a página dizia quando foi lida.
3. **Divergência declarada, não escondida.** Onde o texto publicado se afasta da fonte — pessoa
   verbal trocada, vírgula suprimida, citação legal abreviada dentro das aspas — o campo
   `divergencia` registra a diferença medida. O dossiê aponta o próprio autor.

## De relance

| | |
|---|---|
| Citações verificadas | 25 (14 com o arquivo aqui dentro, 11 por hash + captura) |
| Arquivos do dossiê | 549, todos com `sha256` em `data/custodia.jsonl` |
| Reproduzidos integralmente | 43 (tribunal, regulador, manuais da própria empresa) |
| Fontes no manifest | 361 |
| Selo | `chain_hash` SHA-256 único, em `output/provenance.json` |

## Como rodar

```bash
pip install -r requirements.txt
python run_all.py
```

Saída esperada, ao fim:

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

## O que é e o que não é afirmado

**Afirmado.** Que cada citação literal da reportagem existe, verbatim, no documento indicado; que
o `sha256` de cada arquivo do dossiê é o declarado; que a captura no Internet Archive apontada
existe na data apontada.

**Não afirmado.** Que o dossiê esgota o assunto, nem que a captura de uma página prova o que a
página dizia antes dela. **Custódia não é leitura**: o hash certifica o arquivo, não a
interpretação que a reportagem faz dele — para isso existe a âncora verbatim, que é conferível.

**Congelado.** As páginas web capturadas são fotografias de um instante. A central de ajuda do
Instagram, em particular, mudou entre 05/05/2026 e 13/05/2026, e é essa mudança que a reportagem
descreve: a captura antiga não pode ser refeita hoje.

## Integridade

`chain_hash` = `7d72d1a5885b0d2bc9ddc0e548c2e4a6fe36f3487bf85ba1452a7c5e43c2f992` (55 arquivos selados)

```bash
python code/make_provenance.py --verify
```

Recomputa o `chain_hash` sobre código, testes, dados e fontes embarcadas e compara com o selo
commitado. Figuras, lockfile e plataforma ficam de fora, para o selo sobreviver à troca de máquina.

## Layout

```text
data/       citacoes.json · manifest.jsonl · custodia.jsonl · sources.jsonl
code/       ancoras.py (normalizacao) · verificar.py (dois tiers) · make_provenance.py
docs/       fontes-oficiais/ (43 documentos integrais) · metodo.md
tests/      citacoes · custodia · manifest · determinismo
output/     provenance.json · hash-chain.md
```

## Autor

Carlos Ulisses Flores — ORCID [0000-0002-6034-7765](https://orcid.org/0000-0002-6034-7765) ·
[ulissesflores.com](https://ulissesflores.com) ·
[Lattes](https://lattes.cnpq.br/6905246706890561)

## Como citar

```bibtex
@dataset{flores_2026_dossie_e2ee,
  author  = {Flores, Carlos Ulisses},
  title   = {Ninguém provou que a Meta lê o seu WhatsApp — dossiê de verificação},
  year    = {2026},
  version = {0.1.0},
  url     = {https://ulissesflores.com/artigos/ninguem-provou-meta-le-whatsapp}
}
```

Metadata legível por máquina em `CITATION.cff` e `codemeta.json`. **Este repositório não tem
DOI** e não é depositado no Zenodo: é dossiê de verificação de reportagem, não paper.

## Licença

Código em Apache-2.0, dados e documentação em CC-BY-4.0 (ver `LICENSE`). O conteúdo de
`docs/fontes-oficiais/` **não** está coberto por essas licenças — leia o `NOTICE`.
