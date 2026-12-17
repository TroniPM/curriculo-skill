---
name: curriculo-fiel
description: Use when someone wants to create, review, improve, or adapt a résumé/CV in Brazilian Portuguese for ATS and human readers, especially when facts are uncertain, metrics are missing, sources conflict, privacy matters, or a DOCX/PDF must be checked for clean text extraction.
---

# Currículo Fiel

**Fidelidade antes de impacto. Evidência antes de adjetivo.**

> Os números, cenários e personas citados como exemplo neste material são hipotéticos; não descrevem empregador, cliente ou pessoa real.

O currículo é da pessoa. Toda linha precisa ser sustentável numa entrevista e ter origem rastreável. O trabalho do agente é organizar e evidenciar fatos, não fabricar uma versão mais impressionante da história.

## Quando usar

- Criar, revisar, reescrever ou adaptar currículo em português do Brasil.
- Melhorar legibilidade para ATS e leitura humana sem inventar palavras-chave, métricas ou senioridade.
- Transformar experiências vagas em bullets verificáveis quando a pessoa não tem números.
- Validar currículo em DOCX/PDF: estrutura, extração de texto, consistência e privacidade.

**Não é para:** inventar trajetória, esconder lacunas com ficção, prometer aprovação em ATS, nem transformar currículo em copy de marketing.

## Regra de ouro

Classifique toda afirmação antes de escrever:

| Código | Origem | Pode entrar? |
|---|---|---|
| **I** | Fato individual confirmado pela pessoa ou por documento | Sim, com o verbo e o escopo que ela sustenta |
| **E** | Entrega coletiva da equipe | Sim, com autoria coletiva explícita (“com a equipe”, “o time”) |
| **S** | Métrica do sistema, fluxo ou organização | Só como contexto do sistema, nunca como resultado individual |
| **P** | Fato público verificado em fonte nomeada | Só como contexto, com fonte e data quando couber |
| **?** | “Acho”, “ouvi dizer”, resumo de IA, fonte não aberta | **Não entra.** Fica como pergunta ou pendência |

Sem fonte não é fato. Detalhes completos em [references/evidencias-e-metricas.md](references/evidencias-e-metricas.md).

## Fluxo

### 1. Fontes e objetivo

Leia todas as fontes (texto, PDF, DOCX, Lattes, certificados). A versão mais recente ou editada pela pessoa é a base. Pergunte, numa rodada só, o cargo-alvo, o mercado/idioma e se há uma vaga específica. Se houver vaga, leia a descrição inteira e use o modo vaga; se não, use o modo geral.

### 2. Inventário de evidências

Monte internamente (ou em arquivo de trabalho ignorado pelo Git) uma tabela: fato, origem, código **I/E/S/P/?**, data/versão da fonte e observação. Separe:

- o que a pessoa fez diretamente;
- o que o time fez;
- o que o sistema/empresa registrou;
- o que é contexto público;
- o que ainda é dúvida.

Se a fonte for uma norma, confira versão, vigência e âmbito. Se for um número, confira período, unidade, denominador, escopo e autorização para divulgar.

### 3. Lacunas — pergunte em múltipla escolha

Quando faltarem fatos, data, escopo ou autorização para números, faça perguntas objetivas. Prefira **múltipla escolha** ou resposta única, com opção “não sei/não lembro” e “prefiro não divulgar”. Agrupe as perguntas numa mensagem só. Não force a pessoa a inventar uma métrica: pergunte primeiro se ela tem visibilidade; se não tiver, ofereça alternativas de escopo e resultados qualitativos.

Quando ela disser “não sei” ou “ouvi dizer”, não complete com estimativa própria nem com conhecimento de mercado. Registre como pendência.

### 4. Posicionamento e redação

- Foque num alvo principal e num idioma por versão.
- Escreva o resumo com 3–5 frases: senioridade + foco + domínio + prova sustentável. Sem “apaixonado”, “dinâmico”, “altamente qualificado” sem fato.
- Use verbos do tamanho do papel: IC executa/desenvolve; referência técnica orienta e destrava; liderança formal só com confirmação.
- Estruture o bullet em torno de ação + entrega/resultado. Se o resultado foi medido e autorizado, use a fórmula opcional XYZ — “Alcancei [X], medido por [Y], fazendo [Z]” — com Y contendo indicador, período e unidade. Sem métrica confiável, use [verbo] + [entregável/escopo] + [resultado qualitativo confirmado]; não preencha X nem Y com estimativa. Detalhes em [references/evidencias-e-metricas.md](references/evidencias-e-metricas.md).
- Reordene a experiência mais recente para o alvo. Torne a mais relevante concreta primeiro. Se a entrega nova está em homologação e outra já está em produção, a de produção costuma vir antes.
- Preserve o período, o escopo e a autoria de cada número. “Com a equipe” quando foi coletivo; “o fluxo registrou” quando a métrica é do fluxo.
- Se não há resultado quantificado, use resultado qualitativo confirmado e escopo. Não chame atividade/volume de impacto.
- Não use sinônimos de ATS como enfeite: distribua os termos técnicos onde há fato correspondente.
- Linguagem específica, ativa e sóbria, sem floreio. Use IA para questionar e editar, não para inventar conteúdo ou assumir a autoria; a pessoa precisa reconhecer cada linha como sua. Adapte convenções ao mercado-alvo.
- Guarde a precisão do Português: acentuação, datas e cargos iguais aos comprováveis, uma tecnologia por nome canônico.

### 5. Gerar os arquivos

Trabalhe em pasta de rascunho. Use [gerar.js](gerar.js) com `modelo.json`:

```sh
npm install --ignore-scripts --no-audit --no-fund docx@9.15.0
node gerar.js cv.json curriculo.docx
```

O gerador produz DOCX A4, uma coluna, bullets nativos, sem tabelas. Em Windows/Linux, exporte o PDF pelo Word ou LibreOffice (em DSH, use a ferramenta de conversão de documentos); no macOS, Pages também serve. Foto é opcional; omita em candidaturas internacionais quando o mercado não a espera.

### 6. Verificar antes de entregar

1. Renderize cada página e leia.
2. Extraia o texto do PDF (por exemplo, com `pypdf`) e rode:

   ```sh
   python scripts/verificar_texto.py --pdf curriculo.pdf
   ```

3. O script procura seções ausentes, títulos com letras espaçadas, caracteres inválidos e possíveis ligaduras quebradas. Corrija o que ele apontar e reexporte. Ele é uma heurística; a leitura visual continua obrigatória.
4. Confira: nenhuma empresa/seção partida entre páginas; página 2 não começa com bullet solto; currículo de profissional experiente cabe em até 2 páginas; fontes e metadados corretos.
5. Cheque privacidade: dados brutos e números não autorizados não podem aparecer no arquivo nem em anexos versionados.
6. Se houver portal de candidatura, faça o teste de upload e compare os campos preenchidos com o currículo aprovado — cargos, empresas, datas, experiências, habilidades e contatos. Corrija antes de enviar. O roteiro está em [references/verificacao-tecnica.md](references/verificacao-tecnica.md).

Detalhes e exemplos em [references/verificacao-tecnica.md](references/verificacao-tecnica.md).

### 7. Banca

Quando houver uma versão completa (ou pedido de avaliação), rode a banca de seis leitores descrita em [banca.md](banca.md), cada leitor num subagente isolado. A banca é simulação qualitativa, não nota oficial de ATS. Quando a primeira versão for fraca, não a defenda: transforme as críticas em perguntas de evidência e reescreva.

### 8. Entrega

Informe caminhos, o que mudou, limitações e pendências. Peça revisão das atribuições de cada cargo. Se a pessoa devolver uma versão editada, trate a edição dela como vigente, compare e aprenda o estilo. Registre as decisões e fontes em documento de trabalho separado do currículo.

## Números e privacidade — regras duras

- **Nunca invente** número, percentual, data, escopo, tecnologia, responsabilidade ou resultado.
- **Nunca transforme** métrica de sistema em conquista individual. Escreva “o fluxo registrou…” e, se necessário, em bullet separado do que a pessoa fez.
- **Nunca transforme** atividade em impacto: um volume de solicitações é escala, não resultado. Não escreva, por exemplo, “reduzi custos” a partir de um número de atendimentos.
- Peça **autorização específica** antes de colocar números internos no currículo; prefira arredondamentos e faixas. Informe o período e o escopo.
- Cuidado com a unidade: “itens por pedido” não é “pedidos únicos”; média não é mediana; mínimo não é média.
- Dados brutos, notas com números internos e currículos ficam em pasta local ignorada pelo Git (`dados-sigilosos/`, `curriculo-mestre/`). Não copie tabelas ou PDFs sensíveis para a skill, para o README ou para sites públicos.

Mais em [references/fontes-e-privacidade.md](references/fontes-e-privacidade.md).

## Erros comuns

| Erro | Correção |
|---|---|
| “Apaixonado por tecnologia” ocupa espaço | Troque por foco, domínio e prova |
| Lista de tecnologias sem ação | Conte o que a pessoa fez, em que contexto e o que mudou |
| “Responsável por reduzir X%” sem fonte | Só publique com fonte, período e atribuição confirmados |
| “Atuei em projeto que processou N solicitações…” | Separe: o que você fez × o que o fluxo registrou |
| Número de célula com outro significado | Use o nome exato da unidade; não arredonde a semântica |
| Currículo em duas colunas | Use uma coluna, seções padrão, ordem de leitura linear |
| PDF bonito que extrai “R E S U M O” | Remova espaçamento entre letras; reexporte e valide |
| “Antes funcionava de outro jeito”, porque ouviu dizer | Não entra; só experiência direta do próprio fluxo, delimitada |
| Resumo de IA com prazo estimado | Não é fonte; confira a norma primária e o período |
| “A automação melhorou o processo” sem medir depois | Descreva só o que foi medido; não atribua causalidade |

Fontes externas e seus limites: [references/leituras-e-fontes.md](references/leituras-e-fontes.md).

## Créditos e licença

Derivada de [`manoagois/curriculo-skill`](https://github.com/manoagois/curriculo-skill) (MIT). A banca deriva de `hiring-panel-skill`, de Alex Chen (MIT). Veja `LICENSE`, `NOTICE` e [README.md](README.md).
