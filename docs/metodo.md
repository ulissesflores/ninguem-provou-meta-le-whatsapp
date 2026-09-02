# Método

## Como uma citação entra aqui

1. O trecho entre aspas é localizado no texto publicado (locale de referência: pt-BR).
2. A **fonte** é identificada e o arquivo correspondente é procurado no dossiê por busca de
   texto normalizado — nunca por memória de quem apurou.
3. A **âncora** é gravada no idioma original da fonte. Se a reportagem traduziu, a tradução vai
   no campo `publicado` e a âncora continua sendo o original.
4. `gerar-citacoes.py` confere a âncora contra o arquivo e **falha ruidosamente** se não achar.
5. Se o arquivo não existe no dossiê, a citação não entra: ou se captura a fonte, ou se corrige
   o texto.

O passo 5 não é hipotético. Ao montar este dossiê, três citações já publicadas estavam sem
custódia — o artigo do Parakeet, a peça de 25/08/2026 no processo Dawson v. Meta e o post
público citado no direito de resposta. As três foram capturadas em 02/09/2026 e estão em
`docs/fontes-oficiais/captura-20260902/` ou no manifest, conforme a licença de cada uma.

## Como uma fonte entra integral

Regra, não julgamento caso a caso (`selecionar-integrais.py`):

**Entra integral** — autos e decisões de tribunal; atos normativos e documentos de reguladores;
manuais técnicos publicados pela própria empresa objeto da reportagem.

**Entra só por hash + captura** — página web corporativa, matéria de imprensa, artigo acadêmico
com copyright de editora, post de rede social.

Só `.txt` e `.pdf`. O HTML bruto de uma página corporativa pesa mais de 1 MB de menu de navegação
e não acrescenta prova; o hash dele está no manifest de qualquer forma.

## Qual captura do Internet Archive é escolhida

A **mais próxima da data de coleta** registrada no ledger de pesquisa, não a mais recente. Uma
página viva hoje pode dizer outra coisa: a captura de hoje não testemunha o que foi lido em
agosto. O `wayback_url` é ponteiro de disponibilidade; a prova de conteúdo é o `sha256` local.
