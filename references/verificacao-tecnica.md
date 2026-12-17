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

## Validação pós-upload em portais

Extrair bem o texto do PDF local não garante que o portal leu e preencheu corretamente. Plataformas variam entre ATS clássico e triagem semântica por IA. A Gupy, por exemplo, declara usar agentes de IA interpretativos e preenchimento automático a partir de PDF ou DOCX; também informa que Experiência e Habilidades são considerados na ordenação. Isso é comportamento documentado pela plataforma, não regra de todos os sistemas. Veja [leituras-e-fontes.md](leituras-e-fontes.md).

Quando houver upload:

1. Guarde o arquivo aprovado e envie uma cópia para o portal.
2. Antes de concluir, compare os dados preenchidos com o currículo: nome e contato, empresas, cargos, datas, formação, experiência e habilidades. Corrija o que veio errado, faltando ou trocado.
3. Complete Experiência e Habilidades com fatos confirmados. Use o vocabulário da vaga só onde houver correspondência real; não faça repetição artificial, texto oculto ou “enfeite” de palavras-chave.
4. Se a plataforma usa campos estruturados, mantenha o perfil atualizado: um PDF bonito não corrige um campo vazio ou incorreto.
5. Reabra o perfil ou a candidatura e confirme que as correções persistiram.

## Rubrica de edição

Critérios adaptados de Harvard MCS. A própria fonte ressalva que diretrizes variam por país; isto não é regra de ATS.

- O texto é específico, ativo, sóbrio e baseado em fatos — com medida e contexto quando há dados confirmados?
- Cada bullet deixa claro o que a pessoa fez, em que escopo e o que mudou, sem inventar resultado?
- O formato é consistente e fácil de escanear? Ortografia, gramática, cargos, datas e contatos foram revisados?
- A IA foi usada para questionar e editar, sem substituir a autoria? A pessoa reconhece cada linha como sua?
- As convenções foram adaptadas ao país e ao mercado-alvo, em vez de copiadas de outro contexto?

## Checklist de QA

1. DOCX abre e renderiza sem corte; parágrafos/bullets corretos.
2. DOCX: uma seção, sem tabelas; bullets nativos; sem alterações controladas não intencionais.
3. PDF: texto extraível; e-mail, cargos, empresas, datas e títulos de seção legíveis.
4. Rodar `verificar_texto.py --pdf`; corrigir erros e inspecionar avisos.
5. Conferir página a página: nenhum título órfão no rodapé, nenhuma empresa partida, foto (se houver) não cobre texto.
6. Confirmar metadados de título/autor e conferir se não há rastros de rascunho, comentário ou número não autorizado.
7. Se o arquivo tem mais de 2 páginas, corte repetição e detalhes antigos antes de diminuir a fonte.
8. Aplicar a rubrica de edição e, quando houver portal, a validação pós-upload.

## Testes do script

```sh
python -m unittest discover -s tests -v
```

São seis testes de comportamento para texto limpo, seção ausente, seção fragmentada, ligaduras suspeitas, caractere inválido e texto vazio. O utilitário foi escrito com TDD: os testes falharam antes da implementação e passaram depois.
