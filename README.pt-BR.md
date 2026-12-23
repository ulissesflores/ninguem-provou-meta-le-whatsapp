<div align="center">

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/brand/banner-pt-BR-dark.svg">
  <img alt="ninguem-provou-meta-le-whatsapp: 25 citações, cada uma com o sha256 da fonte: 14 localizadas pelo código no texto embarcado a cada execução, 11 só por hash." src="assets/brand/banner-pt-BR-light.svg" width="100%">
</picture>

**O dossiê de verificação de uma reportagem sobre criptografia de ponta a ponta no WhatsApp e no Instagram: cada citação literal que ele registra traz a fonte, o sha256 do arquivo e uma âncora verbatim, e o código reconfere o que o repositório consegue reconferir.**

[English](README.md) · **Português (Brasil)** · [Español](README.es.md) · [Italiano](README.it.md) · [עברית](README.he.md)

![licenças: Apache-2.0 e CC-BY-4.0](https://img.shields.io/badge/licenses-Apache--2.0%20%2B%20CC--BY--4.0-blue)
![python 3.11 | 3.12](https://img.shields.io/badge/python-3.11%20%7C%203.12-blue)
![testes: 13 passando](https://img.shields.io/badge/tests-13_passing-brightgreen)
![reprodutível: cadeia SHA-256](https://img.shields.io/badge/reproducible-SHA--256_chain-brightgreen)
[![OpenSSF Best Practices](https://www.bestpractices.dev/projects/18557/badge)](https://www.bestpractices.dev/projects/18557)

</div>

> [!IMPORTANT]
> **Achado.** O dossiê registra **25** citações literais. Para **14** delas o código encontra a âncora verbatim em um arquivo de
> fonte embarcado neste repositório, depois de uma normalização declarada de aspas, travessões e espaços. As outras 11 se apoiam
> só no sha256 declarado, então o texto delas não é conferido aqui. **4** citações diferiam da fonte na primeira redação
> publicada; cada diferença está declarada em `data/citacoes.json`.

Reportagem: [Não achei prova de que a Meta lê o seu WhatsApp. O que achei me parece pior](https://ulissesflores.com/artigos/ninguem-provou-meta-le-whatsapp)
(edição em português, 2026-08-26, reescrita em 2026-12-23) · também em [English](https://ulissesflores.com/en/artigos/ninguem-provou-meta-le-whatsapp) ·
[Español](https://ulissesflores.com/es/artigos/ninguem-provou-meta-le-whatsapp) ·
[Italiano](https://ulissesflores.com/it/artigos/ninguem-provou-meta-le-whatsapp) ·
[עברית](https://ulissesflores.com/he/artigos/ninguem-provou-meta-le-whatsapp). O dossiê não repete o argumento da
reportagem: ele deixa qualquer pessoa conferir as citações. Idioma de referência dos dados: português (Brasil); as âncoras ficam
no idioma da fonte.

**Correções.** O que estava errado na reportagem, e o manual técnico arquivado até a edição 10: [CORRECTIONS.pt-BR.md](docs/community/CORRECTIONS.pt-BR.md). As citações de `data/citacoes.json` são as do texto de 2026-09-02; o texto de 2026-12-23 é mais curto e traz links para as próprias fontes.

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/brand/cards-pt-BR-dark.svg">
  <img alt="14/25 citações cuja âncora o código encontra em uma fonte embarcada; 43/549 arquivos embarcados e re-hasheados a cada execução, dos 549 inventariados; 246/361 linhas do manifest registram uma captura no Internet Archive; 99 não registram; 4 citações cuja redação publicada pela primeira vez diferia da fonte" src="assets/brand/cards-pt-BR-light.svg" width="100%">
</picture>

## O que este repositório contribui

1. **Em 14 das 25 citações, a âncora é uma asserção de teste.** Toda frase de `data/citacoes.json` tem a fonte, o `sha256` do arquivo e a
   **âncora verbatim no idioma original**, uma vez, não uma por tradução. Para as 14 citações cujo arquivo de fonte está
   embarcado, o teste falha se a âncora não estiver no arquivo ou se o hash divergir. A redação publicada e a tradução ficam
   ao lado da âncora e não são comparadas pelo código.
2. **Manifest com testemunha externa.** `data/manifest.jsonl` junta o ledger de pesquisa (`data/sources.jsonl`) com o inventário
   de custódia local e com a captura do Internet Archive encontrada para cada fonte, quando existe. O método documentado
   (`docs/metodo.md`) é usar a captura mais próxima da data de coleta, não a mais recente; este repositório não refaz essa
   seleção.
3. **Divergência declarada, não escondida.** Onde o texto publicado se afastou da fonte, o campo `divergencia` registra a
   diferença. Quatro citações carregam uma (tabela abaixo).

## De relance

| | |
|---|---|
| Citações | 25: 14 cuja âncora o código encontra no texto embarcado (tier `local`), 11 só pelo sha256 declarado (tier `dossie`) |
| Arquivos com sha256 | 549 em `data/custodia.jsonl`, 43 embarcados em `docs/fontes-oficiais/` (24 arquivos de texto, 18 PDF, 1 página HTML de erro) |
| Manifest | 361 linhas, 342 ids distintos, 338 URLs distintas; todas coletadas em 2026-08-25 |
| Internet Archive | 246 linhas registram uma captura, 16 linhas estão classificadas como já arquivadas (14 delas são URLs de web.archive.org), 99 não registram nenhuma (64 delas também sem registro de custódia no manifest) |
| Divergências declaradas | 4 (C01, C02, C10, C16) |
| Selo | um `chain_hash` SHA-256 sobre 55 arquivos |
| Testes | 13, rodados com `pytest` |

## Veja funcionando

<p align="center">
<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/demo/verify-dark.gif">
  <img alt="Gravação de terminal: python3 -I code/make_provenance.py --verify recalcula o selo e imprime provenance verified, depois python3 -I code/verificar.py reconfere as 25 citações e a custódia dos 43 arquivos embarcados" src="assets/demo/verify-light.gif" width="760">
</picture>
</p>

## Como rodar

```bash
git clone https://github.com/ulissesflores/ninguem-provou-meta-le-whatsapp.git
cd ninguem-provou-meta-le-whatsapp
pip install -r requirements.txt
python code/make_provenance.py --verify   # primeiro: esta árvore bate com o selo commitado?
python run_all.py                         # depois: conferir as citações, rodar os testes, refazer o selo
```

O `run_all.py` refaz `output/` (o selo inclusive) antes de verificá-lo, então ele replica o pipeline, mas não é uma checagem de
integridade: a checagem de integridade é o `--verify`, rodado primeiro sobre a árvore como foi clonada, como faz o CI. Saída
esperada do `run_all.py`, ao fim:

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

## Resultados

O que o dossiê guarda e o que o código reconfere a cada execução. As barras contam unidades diferentes (arquivos, linhas,
citações) e cada uma diz qual.

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/brand/chart-pt-BR-dark.svg">
  <img alt="O que o dossiê guarda e o que o código reconfere (contagens, unidades diferentes): Arquivos inventariados com sha256 549; Linhas do manifest (fontes) 361; Linhas do manifest com captura registrada 246; Arquivos embarcados e re-hasheados 43; Citações cuja âncora o código encontra 14; Citações só por sha256 11" src="assets/brand/chart-pt-BR-light.svg" width="100%">
</picture>

| Tier | Citações | O que o repositório confere |
|---|---|---|
| `local` | 14 | o sha256 do arquivo embarcado e a âncora verbatim dentro do texto dele |
| `dossie` | 11 | que há um sha256 declarado de 64 caracteres (`tests_readme/` confere também que é hexadecimal e igual ao registro de custódia); o arquivo da fonte não está embarcado, então o conteúdo dele não é lido aqui |

Das 11 do tier `dossie`, 7 têm uma captura do Internet Archive registrada no manifest: 6 para a mesma URL ou o mesmo arquivo, e
C02 para a captura em HTML do arquivo de texto citado. 4 (C01, C03, C19a, C19b) não têm nenhuma no manifest; para C19a e C19b o
próprio registro da citação nomeia uma captura do Wayback datada de 2026-08-20, que o manifest não lista. Das 246 linhas do
manifest com captura registrada, 24 são datadas depois do dia da coleta, 2026-08-25.

**Divergências declaradas pelo autor** (cada uma diz respeito à primeira redação publicada e foi corrigida em 2026-09-02; essa primeira versão não está neste repositório):

| Citação | O que diferia na primeira redação publicada |
|---|---|
| C01 | passou a citação para a terceira pessoa e suprimiu uma palavra dentro das aspas |
| C02 | suprimiu uma vírgula que está dentro da frase da fonte |
| C10 | atribuiu a frase à edição pt-BR de uma página da qual o dossiê não registra captura; o texto agora cita a edição em inglês |
| C16 | abreviou o texto legal dentro das aspas, sem reticências |

## O que é e o que não é afirmado

| Afirmado (e testado) | Não afirmado |
|---|---|
| Cada uma das 14 âncoras `local` está presente verbatim, depois da única normalização declarada em `code/ancoras.py` (aspas, travessões, espaços), no arquivo embarcado cujo sha256 é igual ao declarado | Que as 11 citações `dossie` coincidam com as fontes: o código só confere que há um sha256 declarado de 64 caracteres, e os arquivos não estão embarcados |
| O sha256 de cada um dos 43 arquivos embarcados é igual ao valor de `data/custodia.jsonl`, e todo arquivo que uma citação cita está no inventário de 549 | Que uma captura mostre o que a página dizia quando foi lida: 24 das linhas do manifest com captura são datadas depois do dia da coleta. Nem que a captura tenha o mesmo conteúdo do arquivo |
| O selo recomputa: um `chain_hash` sobre 55 arquivos | Que exista uma captura do Internet Archive na data que o manifest registra, ou que ela seja a mais próxima: ambas estão registradas, e este repositório nem consulta o arquivo nem refaz a seleção |
| O manifest tem os campos do seu contrato, nenhuma linha fica pendente, e as 64 linhas sem captura e sem registro de custódia estão marcadas com `orfa` | Que o dossiê seja exaustivo, ou que todo trecho citado da reportagem esteja em `data/citacoes.json`: o gate de completude roda fora deste repositório, contra o texto da reportagem, e não é refeito aqui (última passagem registrada em `REPRODUCIBILITY.md`: 61 de 61 trechos classificados) |
| | Que a leitura que a reportagem faz de um documento esteja correta: a custódia certifica o arquivo, não a interpretação. A âncora torna a citação conferível; ela não julga a conclusão tirada dela |
| | Que o texto dentro dos arquivos selados seja tão exato quanto esta tabela: `tests/test_citacoes.py`, `code/verificar.py` e o campo `principio` de `data/citacoes.json` dizem mais do que o código testa. Vale o que está nesta tabela |

**Congelado.** Páginas web são fotografias e não podem ser capturadas de novo. A página da central de ajuda do Instagram é um
caso que o dossiê destaca: o `REPRODUCIBILITY.md` registra que ela mudou entre as capturas de 2026-05-05 e 2026-05-13. O
inventário guarda os hashes das duas; a âncora C08 está declarada contra a captura de 2025-11-11 e a âncora C09 contra a captura
de 2026-05-13. Essas páginas não estão embarcadas, então este repositório não consegue relê-las.

## Integridade

`chain_hash` = `661e1ca803addff3e8b765e6de47d4f4e17564a602fe5ec23a72ced0c15e8836` (55 arquivos selados)

```bash
python code/make_provenance.py --verify
```

O selo recomputa sobre o código, os testes, os dados e as fontes embarcadas, e compara o resultado com o
`output/provenance.json` commitado; o CI roda isso antes de qualquer coisa refazer `output/`. Figuras, lockfile, `run_all.py`, README e plataforma ficam de fora, para o selo sobreviver à troca de
máquina. A arte em `assets/`, os testes do README em `tests_readme/` e as gravações em `assets/demo/` também ficam fora do selo
(as gravações imprimem o selo).

## Estrutura

```text
data/          citacoes.json · manifest.jsonl · custodia.jsonl · sources.jsonl
code/          ancoras.py (normalização) · verificar.py (dois tiers) · make_provenance.py
docs/          fontes-oficiais/ (43 arquivos embarcados) · metodo.md · adr/ · community/ (guias e correções traduzidos)
tests/         citacoes · custodia · manifest · determinismo
tests_readme/  números do README e paridade dos cinco idiomas
assets/        brand/ (banner, cartões, gráfico; desenhados por código) · demo/ (gravação de terminal)
output/        provenance.json · hash-chain.md
```

## Contribuir, segurança, licença

[CONTRIBUTING](docs/community/CONTRIBUTING.pt-BR.md) · [CODE_OF_CONDUCT](docs/community/CODE_OF_CONDUCT.pt-BR.md) · [SECURITY.md](SECURITY.md)
(relate vulnerabilidades em privado). Código sob [Apache-2.0](LICENSES/Apache-2.0.txt); dados e documentação sob
[CC-BY-4.0](LICENSES/CC-BY-4.0.txt). O conteúdo de `docs/fontes-oficiais/` **não** está coberto por essas licenças, nem a
marca do laboratório: leia o [`NOTICE`](NOTICE). O arquivo de citação e os metadados do depósito descrevem o dossiê (dados e documentação) e indicam CC-BY-4.0; o `codemeta.json` lista as duas licenças; as respostas do OpenSSF descrevem o código, Apache-2.0.

## Autor

**Carlos Ulisses Flores**, Codex Hash Research Laboratory

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/brand/lab-lockup-dark.png">
  <img src="assets/brand/lab-lockup-light.png" width="300" alt="Codex Hash Research Laboratory">
</picture>

[![ORCID](https://img.shields.io/badge/ORCID-0000--0002--6034--7765-a6ce39.svg)](https://orcid.org/0000-0002-6034-7765)
[![Website](https://img.shields.io/badge/web-ulissesflores.com-informational.svg)](https://ulissesflores.com)
[![Lattes](https://img.shields.io/badge/Lattes-6905246706890561-informational.svg)](https://lattes.cnpq.br/6905246706890561)

[Página do projeto](https://ulissesflores.com/repositorios/ninguem-provou-meta-le-whatsapp)

## Como citar

```bibtex
@dataset{flores_2026_dossie_e2ee,
  author  = {Flores, Carlos Ulisses},
  title   = {Não achei prova de que a Meta lê o seu WhatsApp — dossiê de verificação},
  year    = {2026},
  version = {0.1.0},
  url     = {https://ulissesflores.com/artigos/ninguem-provou-meta-le-whatsapp}
}
```

Metadados legíveis por máquina em [`CITATION.cff`](CITATION.cff) e [`codemeta.json`](codemeta.json). **Este repositório não tem
DOI** e não é depositado no Zenodo: é o dossiê de verificação de uma reportagem, não um artigo científico.

## Referências

- NIST (2015). *Secure Hash Standard (SHS)*, FIPS 180-4. <https://csrc.nist.gov/pubs/fips/180-4/upd1/final>
- Unicode Consortium. *Unicode Normalization Forms*, UAX #15 (a forma NFC aplicada antes de comparar texto).
  <https://www.unicode.org/reports/tr15/>
- Internet Archive. *Wayback Machine*, a testemunha externa do manifest. <https://archive.org/web/>
