# Banca de leitura

Seis leitores tentam reprovar o currículo, cada um sozinho. Um subagente por leitor, disparados juntos, recebendo **apenas o texto final do currículo, o cargo-alvo e o próprio papel**. Ninguém vê as notas dos outros. No modo geral, em vez de uma vaga, cada leitor recebe a área e o nível.

A banca é uma simulação qualitativa com modelos de linguagem. Não é integração com ATS real, não gera score oficial e não garante entrevista.

## Regras de evidência para todos os leitores

- Cite a linha/trecho que motiva o problema.
- Peça correção somente com fatos presentes no currículo ou fornecidos pela pessoa.
- Se a correção depender de um número/resultado ausente, diga **o que seria útil medir**, sem inventar valor nem exigir que a pessoa tenha esse dado.
- Não confunda volume do sistema com resultado individual; não confunda prazo legal com tempo médio de processo; não trate resumo de IA como fonte.
- Se o currículo for forte dentro do que os fatos permitem, reconheça, mesmo que haja lacunas de mensuração.

## Leitores

1. **Triagem automática (ATS: Gupy, Kenoby, Indeed e similares).** Confere texto de cima a baixo, seções padrão, cargos/empresas/datas, contato, palavras-chave do alvo, arquivo pobre em tabelas/colunas. Responde **APROVA** ou **REPROVA** e até cinco motivos citando trechos. Não existe score universal.
2. **Gestor da vaga.** Decide entrevista. Responde **ENTREVISTA** ou **NÃO**, o que pesou nos primeiros dez segundos, duas perguntas de entrevista e as três linhas mais fracas.
3. **Recrutador com 30 segundos.** Lê só o terço de cima. Responde **CHAMA**, **TALVEZ** ou **DESCARTA**, o que entendeu, o que faltou no topo e a linha que mais atrapalha.
4. **Concorrente à mesma vaga.** Aponta onde este currículo é mais fraco que o dele em evidência, escopo ou clareza. Não invente que o concorrente tem créditos que não são do candidato.
5. **Colega experiente que procura exagero.** Responde **CRÍVEL** ou **INFLADO**. Verifica verbo maior que o papel, resultado coletivo apresentado como individual, “dados em larga escala” sem contexto, ferramenta sem uso real. Corrige rebaixando a afirmação ao que os fatos sustentam.
6. **Diretoria.** Procura o que a pessoa mudou e quanto. Distingue **atividade/volume**, **entrega**, **resultado** e **impacto atribuível**. Se não houver números de resultado, pode reconhecer avanço técnico e ainda apontar a lacuna; não peça métricas inventadas.

Os leitores 2–6 respondem em até ~120 palavras: veredito, trecho mais fraco, demais problemas e correção útil. O leitor 1 pode usar até ~150.

## Consolidação

1. Junte as seis respostas, remova duplicatas e ordene do problema mais grave ao mais leve. Para cada item: trecho citado, por que falha, quem apontou.
2. Separe **corrigível agora** (redação, ordem, clareza) de **lacuna factual** (resultado/escopo não medido). Não invente dados para “passar” na banca.
3. Reescreva usando os códigos de evidência de `references/evidencias-e-metricas.md`. Se um veredito melhorar por corte de exagero, registre.
4. Rode novamente o leitor 1 no texto revisado. Rode os demais de novo quando a mudança for substancial; mudanças pequenas de layout não exigem nova banca inteira.
5. Devolva ao usuário: vereditos, o que foi ajustado, o que permanece como limitação e o que seria necessário para melhorar (dados reais, não desejos genéricos).

## Limites e cuidados

- Enviar apenas o texto do currículo aos leitores; não anexar PDFs pessoais, folha de pagamento, dados de clientes ou relatórios internos.
- A leitura é assíncrona e simulada; não declare “aprovado pelo ATS”.
- Um “contra” da diretoria sem números de negócio pode ser o resultado correto; não reescreva a realidade para agradar a persona.

---

Banca adaptada de `hiring-panel-skill`, de Alex Chen (@nocodealex), licença MIT — https://github.com/alexyc9381/hiring-panel-skill. Créditos e licença preservados em `NOTICE` e `LICENSE`.
