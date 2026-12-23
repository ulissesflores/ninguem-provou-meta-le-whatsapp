# Reprodutibilidade

Este dossiê tem **dois selos**, e eles garantem coisas diferentes. Confundi-los é o erro que
este arquivo existe para impedir.

## Selo 1 — derivação reproduzível

Tudo que este repositório **calcula** pode ser recalculado por qualquer pessoa, em qualquer
máquina, e tem de dar o mesmo resultado:

- o `sha256` de cada arquivo embarcado em `docs/fontes-oficiais/`;
- a presença **verbatim** de cada âncora de `data/citacoes.json` dentro do arquivo declarado;
- o `chain_hash` que sela código + testes + dados + fontes embarcadas.

```bash
python run_all.py                       # verificação -> testes -> selo
python code/make_provenance.py --verify # só confere o selo commitado
```

## Selo 2 — evidência congelada (não re-rodável)

A captura de uma página web é uma fotografia. Ela **não** pode ser refeita:

- A central de ajuda do Instagram mudou entre 05/05/2026 e 13/05/2026 — a mudança é o objeto da
  reportagem. Quem rodar isto hoje vê a página de hoje.
- Até 2026-12-23 este arquivo dizia que as edições 3 a 8 do manual técnico (*WhatsApp Encryption
  Overview*) não estavam no Internet Archive. Estava errado: há cópia arquivada das edições 3, 7, 8
  e 10, com endereço e `sha256` em `docs/community/CORRECTIONS.pt-BR.md`; não li as edições 4, 5
  e 6. A edição de 22/10/2020 também está na petição juntada aos autos do processo indiano,
  reproduzida em `docs/fontes-oficiais/sinais-custosos/`.
- Posts de rede social podem ser apagados pelo autor a qualquer momento.

Para essas, a prova é o `sha256` do arquivo capturado mais, quando existe, a captura no Internet
Archive — que é uma testemunha independente do autor deste repositório.

## Os dois tiers de verificação

| Tier | Quando | O que o CI verifica |
|---|---|---|
| `local` | o arquivo está em `docs/fontes-oficiais/` | recomputa o `sha256` **e** procura a âncora verbatim no texto |
| `dossie` | o arquivo não pode ser redistribuído (página corporativa, imprensa, artigo acadêmico, post) | exige `sha256` declarado; a conferência de conteúdo é feita contra a captura no Internet Archive |

Hoje: **14 no tier `local`, 11 no tier `dossie`**. `tests/test_citacoes.py` reprova se o tier
`local` ficar vazio — um verificador que não verifica nada não pode imprimir "passou".

## O que não roda aqui

- **`cobertura.py`** — o gate de completude que confere se todo trecho entre aspas do artigo
  está classificado lê o `.mdx` publicado no site, que não faz parte deste repositório. Ele roda
  no ambiente de redação, contra o texto-fonte, antes de cada publicação. Resultado da última
  passagem: **61 de 61** trechos classificados.
- **A construção do manifest** — `cdx_probe.py`, `gerar-manifest.py`, `gerar-citacoes.py` e
  `selecionar-integrais.py` leem o dossiê bruto completo (549 arquivos, ~150 MB, com material de
  terceiro que não é redistribuível). Este repositório carrega a **saída** deles e o verificador.

## Normalização — o único ponto elástico

`code/ancoras.py` traz por inteiro a única transformação aplicada antes de comparar texto:
NFC; aspas curvas viram retas; apóstrofo tipográfico vira reto; travessões viram hífen; espaços
unicode viram espaço; espaços em sequência colapsam. Nada além disso.

Uma limpeza extra, **declarada por citação** no campo `limpeza`: peça judicial dos Estados
Unidos traz a numeração de linha da folha timbrada, e o extrator de PDF a devolve como linhas de
1-2 dígitos no meio da frase citada. `numeracao-de-linha-judicial` remove essas linhas do texto
da fonte — nunca da âncora.

## Ambiente

Python 3.11 ou 3.12; `pytest` é a única dependência. Sem seed aleatória: não há nada
estocástico neste repositório.
