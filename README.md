# Currículo Fiel

Skill em português do Brasil para criar, revisar, adaptar e verificar currículos com **fidelidade aos fatos**, boa leitura por ATS e por pessoas.

> **Fidelidade antes de impacto. Evidência antes de adjetivo.**

Derivada de [`manoagois/curriculo-skill`](https://github.com/manoagois/curriculo-skill) (MIT, commit `28306479079186ad9947c9d699e848f521f65377`), mantendo o gerador em Node, a banca e a licença. A banca, por sua vez, é adaptada de `hiring-panel-skill`, de Alex Chen (MIT).

## O que é novo em relação à skill original

- **Evidência classificada:** fatos individuais, de equipe, do sistema, públicos e duvidosos ficam separados. Só os confirmados viram currículo.
- **Métricas sem invenção:** regras para distinguir atividade, entrega, resultado e impacto; unidades e escopos exatos; médias, faixas e autorização.
- **Atribuição honesta:** não transformar volume do sistema em conquista individual; “com a equipe” quando cabível.
- **Perguntas em múltipla escolha:** para recolher lacunas, inclusive opções “não sei” e “não divulgar”.
- **Verificação de fontes:** diferença entre norma/versão/vigência, prazo legal, tempo médio observado e alegação causal; resumo de IA não é fonte.
- **Privacidade operacional:** currículos, dados brutos e notas sensíveis ficam em pasta local ignorada pelo Git; número interno exige autorização e cuidado de unidade.
- **Portabilidade:** exportação DOCX → PDF por LibreOffice/Word ou Pages; o gerador não força uma máquina macOS.
- **Verificação automatizada da extração:** `scripts/verificar_texto.py` detecta títulos fragmentados, seções ausentes, caracteres inválidos e possíveis ligaduras quebradas.
- **Redação e triagem com limites explícitos:** fórmula XYZ opcional com travas, validação pós-upload em portais e leituras comentadas em `references/leituras-e-fontes.md`.
- **Banca calibrada:** seis leitores independentes, incluindo triagem de portal simulada, líder técnico e auditor de evidências; distinguem lacuna de mensuração de falha de redação e têm guardrails de viés, nível e atribuição.
- **Gerador ajustado:** títulos de seção sem espaçamento entre letras, para saírem inteiros no texto extraído do PDF.

O detalhamento está em `SKILL.md` e em `references/`.

## Estrutura

```text
SKILL/
  .gitignore
  SKILL.md
  README.md
  LICENSE
  NOTICE
  banca.md
  gerar.js
  modelo.json
  exemplo/cv.json
  references/
    evidencias-e-metricas.md
    fontes-e-privacidade.md
    leituras-e-fontes.md
    verificacao-tecnica.md
  scripts/
    verificar_texto.py
  tests/
    test_verificar_texto.py
```

## Como usar

1. Copie a pasta para o diretório de skills do seu agente (por exemplo, `~/.claude/skills/curriculo-fiel/` ou `~/.codex/skills/curriculo-fiel/`) ou aponte o agente para `SKILL.md`.
2. Peça algo como: “Use a skill `curriculo-fiel` para revisar meu currículo para uma vaga de [cargo], em pt-BR. Trabalhe no modo vaga e pergunte as lacunas em múltipla escolha.”
3. O agente vai inventariar evidências, perguntar lacunas, reescrever, rodar a banca e gerar os arquivos. Leia as pendências antes de divulgar qualquer versão.

O `SKILL.md` funciona como referência para qualquer agente com acesso a arquivos; não depende de slash command. O formato segue a especificação de skills com `name` e `description` no frontmatter.

## Gerar e verificar arquivos localmente

Requisitos: Node.js para `gerar.js`; Python 3 + `pypdf` para `--pdf` no verificador.

```sh
npm install --ignore-scripts --no-audit --no-fund docx@9.15.0
node gerar.js exemplo/cv.json exemplo/curriculo-exemplo.docx
# Exporte o DOCX para PDF pelo Word/LibreOffice/Pages
python scripts/verificar_texto.py --pdf exemplo/curriculo-exemplo.pdf
python -m unittest discover -s tests -v
```

Os dados de `exemplo/cv.json` são fictícios: pessoa, empresas, instituições, cidade e contatos são placeholders. O e-mail usa o domínio reservado `example.com` e o link aponta para `example.com`; não são contatos reais. Todos os números e cenários usados como exemplo em `SKILL.md` e `references/` também são hipotéticos. Não coloque currículos reais, relatórios internos, dados de clientes ou números não autorizados no repositório público.

## Segurança e limites

- Nenhuma skill garante aprovação em ATS ou entrevista. A banca é uma simulação qualitativa, não um score oficial.
- Números internos devem ser arredondados/faixas segundo autorização da pessoa; matéria-prima sensível deve ficar local e fora do Git.
- Se uma ferramenta/site não abrir, não transforme resumo de terceiro em fonte. Busque documento primário; sem ele, omita.
- Se a pessoa não tem métricas de resultado, a skill produz o currículo mais forte possível com escopo e resultados qualitativos — e mostra a lacuna em vez de preenchê-la com ficção.

## Licença e créditos

MIT. `LICENSE` preserva o direito autoral original de `manoagois`; `NOTICE` preserva o crédito da banca a Alex Chen. As alterações deste derivado são disponibilizadas sob a mesma licença. Nomes, empresas, instituições, histórias e contatos no exemplo são fictícios ou placeholders; os créditos de licença citam pessoas e projetos reais e devem ser preservados.
