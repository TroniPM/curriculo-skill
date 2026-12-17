# Fontes, prazos, privacidade e autorização

> Os prazos, números e situações usados como exemplo abaixo são hipotéticos.

## 1. Hierarquia de fontes

1. **Norma/documento oficial ou registro primário** — lei, resolução, FAQ oficial, sistema/tabela de produção, documento assinado.
2. **Relato direto da própria pessoa sobre o que fez** — evidência legítima para a experiência dela; não a transforme em regra geral da instituição.
3. **Fonte independente qualificada** — imprensa técnica, associação setorial, artigo jurídico identificado.
4. **Fonte da própria empresa** — útil como contexto, desde que atribuída (“segundo a empresa, ano”).
5. **Resumo de IA, “ouvi dizer”, achismo** — não é fonte. Serve só para levantar pergunta.

## 2. Como verificar uma afirmação

- Leia a fonte, não só o título/snippet. Confirme data, versão, vigência e âmbito.
- Se a norma foi revogada ou alterada, não a apresente como vigente sem dizer o período.
- Se um número é uma estimativa derivada de terceiro, chame de estimativa; não o promova a dado oficial.
- **Prazo legal ≠ tempo médio real.** Prazos previstos em norma — como um prazo para comunicação ou para recurso — não são tempo médio de análise.
- Uma proposta antiga ou notícia não é prova de tempo médio. Procure medição oficial; se não houver, diga que não há.
- **Antes × depois** exige medição comparável e verificação de mudanças concorrentes (ex.: nova regulação). Sem isso, descreva a entrega, não invente redução de prazo.
- Experiência direta da pessoa sobre o próprio fluxo pode entrar delimitada (“no fluxo em que atuei…”), nunca como regra geral da instituição. Se a pessoa disser “ouvi dizer que…”, não entre como fato.

### Exemplo hipotético de armadilha (resumido)

Um resumo de ferramenta de IA afirmava que um serviço levava “alguns meses” e outro “poucos dias”. As fontes oficiais consultadas não confirmaram essas médias: uma norma antiga já havia sido revogada, e o prazo encontrado era apenas de comunicação, não de análise. Resultado: as estimativas ficaram fora do currículo. Trate esse relato como cenário ilustrativo, não como fato sobre um órgão real.

## 3. Privacidade de dados do currículo

- Trate currículo, PDFs, relatórios internos, números não públicos e notas de busca como dados sensíveis.
- Coloque-os numa pasta local ignorada pelo Git, por exemplo:

  ```gitignore
  /dados-sigilosos/
  /curriculo-mestre/
  /Profile.pdf
  ```

  Confira com `git check-ignore -v caminho` antes de continuar. Se um arquivo já estiver rastreado, o `.gitignore` não o remove do histórico: não faça commit e alerte a pessoa.
- Não copie dados brutos, nomes de clientes, números não autorizados, tabelas ou credenciais para a skill, README, issue, site ou exemplo público.
- Forneça à banca apenas o texto final do currículo e o alvo; não envie os arquivos sensíveis.
- Antes de exportar/entregar, procure no artefato final e nos documentos derivados por números exatos, identificadores internos e nomes que não deveriam ser públicos.
- Guarde notas confidenciais separadas do currículo. No currículo entram somente os números autorizados, de preferência arredondados/faixas.

## 4. Autorização para números internos

Pergunte explicitamente, em múltipla escolha:

- “Posso usar números agregados deste relatório no currículo?”
- “Exatos, arredondados, faixas amplas ou apenas qualitativos?”
- “O número se refere a você, ao time ou ao sistema?”
- “Posso citar o nome do órgão/cliente?” (use o nome só se a pessoa confirmar)

Se a autorização for para faixas, não use a média exata. Se for apenas qualitativa, não use número. Se a pessoa não souber, não decida por ela nem consulte sistemas internos sem autorização.

## 5. Contexto público vs conquista pessoal

Você pode contextualizar uma empresa com um fato público, mas:

- atribua à fonte, com link e data de acesso;
- não transforme adoção do produto em resultado da pessoa;
- não use números de mercado para inflar contribuição individual;
- prefira o dado mais simples e atual que a fonte sustenta.

Em material didático, use um cenário fictício e diga que é hipotético. Exemplo: “A Plataforma Exemplo (fictícia) informa atender 2 mil organizações, segundo seu próprio site, em 2026”. Ao citar uma empresa real, confira a fonte primária e registre a URL e a data da consulta; não invente números nem os atribua a uma marca real.
