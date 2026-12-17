# Verificação técnica do currículo

## Formato recomendado

- A4, uma coluna, leitura linear, seções com nomes convencionais (`RESUMO`, `EXPERIÊNCIA PROFISSIONAL`, `FORMAÇÃO ACADÊMICA`, `HABILIDADES`, `IDIOMAS`).
- Texto real em parágrafos/bullets nativos; sem tabelas, caixas de texto, banners, ícones ou gráficos que carreguem conteúdo.
- Cabeçalho com nome, título-alvo, cidade/região e contatos. Sem foto por padrão em candidatura internacional; no Brasil, foto é opcional.
- Profissional com mais de ~5 anos: máximo recomendado de 2 páginas. Priorize os papéis recentes; antigos podem ocupar menos linhas.
- Evite bloco de empresa partido entre páginas. Ajuste texto/espaçamento e reexporte.

## Gerador incluído

`gerar.js` deriva do gerador da skill original (MIT), com uma correção: **os títulos de seção não usam `characterSpacing`**, pois isso fazia o PDF extrair `R E S U M O` em vez de `RESUMO`.

Requisitos: Node.js e `docx@9.15.0`.

```sh
npm install --ignore-scripts --no-audit --no-fund docx@9.15.0
node gerar.js exemplo/cv.json exemplo/curriculo-exemplo.docx
```

O JSON de entrada segue `modelo.json`. Para multi-empregos, `empresa` + `cargos`; para cargos únicos, `titulo` + `nota`. `secoes` no fim recebe habilidades, cursos, idiomas etc.

## Exportar para PDF

- **Windows/Linux:** abra o DOCX no Word ou LibreOffice e exporte para PDF. No DSH, a ferramenta de conversão de documentos (LibreOffice) funcionou. O gerador não exporta PDF diretamente.
- **macOS:** Pages ou LibreOffice.
- Não distribua o PDF de exemplo original feito pelo Pages como referência de extração: ele apresentou ligaduras quebradas em alguns extratores (`Admi4da`, `marke]ng`, `logís]ca`).
- O exportador faz diferença: o mesmo DOCX pode extrair diferente em Pages, Word e LibreOffice. Valide sempre o PDF final.

## Script de verificação

```sh
python scripts/verificar_texto.py --pdf caminho/curriculo.pdf
# ou com seções diferentes:
python scripts/verificar_texto.py --pdf cv.pdf --secoes "RESUMO,EXPERIÊNCIA PROFISSIONAL,FORMAÇÃO ACADÊMICA,HABILIDADES,CURSOS E CERTIFICAÇÕES,IDIOMAS"
```

Dependência opcional para `--pdf`: `pypdf`. Para testar sem PDF: `--texto extraido.txt --json`.

O script avisa:

- `secao_fragmentada` (erro): o título existe com letras separadas por espaços; remova `characterSpacing` ou reexporte.
- `secao_ausente` (erro): confira se o título é o esperado ou se outro exportador o perdeu.
- `token_suspeito` (aviso): possível ligadura quebrada, como `Admi4da` ou `marke]ng`; confira visualmente e reexporte se necessário.
- `caractere_invalido`/`texto_vazio` (erro): extração falhou, texto é imagem ou há encoding problemático.

O script é heurístico. Não substitui ler as páginas renderizadas.

## Checklist de QA

1. DOCX abre e renderiza sem corte; parágrafos/bullets corretos.
2. DOCX: uma seção, sem tabelas; bullets nativos; sem alterações controladas não intencionais.
3. PDF: texto extraível; e-mail, cargos, empresas, datas e títulos de seção legíveis.
4. Rodar `verificar_texto.py --pdf`; corrigir erros e inspecionar avisos.
5. Conferir página a página: nenhum título órfão no rodapé, nenhuma empresa partida, foto (se houver) não cobre texto.
6. Confirmar metadados de título/autor e conferir se não há rastros de rascunho, comentário ou número não autorizado.
7. Se o arquivo tem mais de 2 páginas, corte repetição e detalhes antigos antes de diminuir a fonte.

## Testes do script

```sh
python -m unittest discover -s tests -v
```

São seis testes de comportamento para texto limpo, seção ausente, seção fragmentada, ligaduras suspeitas, caractere inválido e texto vazio. O utilitário foi escrito com TDD: os testes falharam antes da implementação e passaram depois.
