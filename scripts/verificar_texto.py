#!/usr/bin/env python3
"""Verifica riscos de extração no texto de um currículo em PDF.

Uso:
  python scripts/verificar_texto.py --pdf curriculo.pdf
  python scripts/verificar_texto.py --texto extraido.txt --json

O núcleo é ``analisar_texto``, que não depende de bibliotecas externas.
A leitura de PDF usa pypdf quando disponível.
"""

from __future__ import annotations

import argparse
import json
import re
import sys
from pathlib import Path

SECOES_PADRAO = [
    "RESUMO",
    "EXPERIÊNCIA PROFISSIONAL",
    "FORMAÇÃO ACADÊMICA",
    "HABILIDADES",
    "IDIOMAS",
]


def _normalizar(texto: str) -> str:
    return re.sub(r"\s+", " ", texto).strip()


def _letras_espacadas(texto: str, secao: str) -> bool:
    """Detecta 'R E S U M O' quando a seção normal não foi encontrada."""
    letras = [c for c in secao if c.isalpha()]
    if len(letras) < 4:
        return False
    padrao = r"(?<!\w)" + r"\s*".join(re.escape(c) for c in letras) + r"(?!\w)"
    return re.search(padrao, texto, flags=re.IGNORECASE) is not None


def _tokens_suspeitos(texto: str) -> list[str]:
    """Heurística para ligaduras quebradas, como Admi4da ou marke]ng.

    É apenas um aviso: nomes técnicos podem conter dígitos legítimos.
    """
    vistos: set[str] = set()
    achados: list[str] = []
    for bruto in texto.split():
        token = bruto.strip(".,;:!?()\"'")
        if not token or token in vistos:
            continue
        if re.search(r"[\[\]^~\\]", token) or re.search(
            r"[^\W\d_]\d[^\W\d_]", token, flags=re.UNICODE
        ):
            vistos.add(token)
            achados.append(token)
    return achados


def analisar_texto(texto: str, secoes: list[str] | None = None) -> dict:
    """Analisa texto já extraído e devolve problemas de legibilidade."""
    secoes = secoes if secoes is not None else SECOES_PADRAO
    problemas: list[dict] = []
    normalizado = _normalizar(texto)

    if not normalizado:
        return {
            "ok": False,
            "caracteres": 0,
            "problemas": [
                {"nivel": "erro", "tipo": "texto_vazio", "detalhe": "nenhum texto extraído"}
            ],
        }

    for mau in ("\ufffd", "\x00", "\x01", "\x02"):
        if mau in texto:
            problemas.append(
                {
                    "nivel": "erro",
                    "tipo": "caractere_invalido",
                    "detalhe": "texto contém caractere de substituição ou controlo inválido",
                }
            )
            break

    minusculo = normalizado.casefold()
    for secao in secoes:
        alvo = _normalizar(secao).casefold()
        if alvo in minusculo:
            continue
        if _letras_espacadas(normalizado, secao):
            problemas.append(
                {
                    "nivel": "erro",
                    "tipo": "secao_fragmentada",
                    "detalhe": secao,
                    "mensagem": "as letras da seção saem separadas no texto extraído",
                }
            )
        else:
            problemas.append(
                {
                    "nivel": "erro",
                    "tipo": "secao_ausente",
                    "detalhe": secao,
                    "mensagem": "seção esperada não encontrada no texto extraído",
                }
            )

    for token in _tokens_suspeitos(normalizado):
        problemas.append(
            {
                "nivel": "aviso",
                "tipo": "token_suspeito",
                "detalhe": token,
                "mensagem": "possível ligadura quebrada; confira visualmente e no ATS de destino",
            }
        )

    return {
        "ok": not any(p["nivel"] == "erro" for p in problemas),
        "caracteres": len(texto),
        "problemas": problemas,
    }


def _ler_pdf(caminho: Path) -> str:
    try:
        from pypdf import PdfReader
    except ImportError as exc:
        raise RuntimeError("pypdf é necessário para ler --pdf; instale com: pip install pypdf") from exc
    leitor = PdfReader(str(caminho))
    return "\n".join((pagina.extract_text() or "") for pagina in leitor.pages)


def main() -> int:
    parser = argparse.ArgumentParser(description="Confere o texto extraído de um currículo.")
    fonte = parser.add_mutually_exclusive_group(required=True)
    fonte.add_argument("--pdf", type=Path, help="arquivo PDF para extrair e conferir")
    fonte.add_argument("--texto", type=Path, help="arquivo .txt com texto já extraído do PDF")
    parser.add_argument(
        "--secoes",
        default=",".join(SECOES_PADRAO),
        help="títulos esperados, separados por vírgula",
    )
    parser.add_argument("--json", action="store_true", dest="como_json", help="salvar relatório JSON")
    args = parser.parse_args()
    try:
        if args.pdf:
            texto = _ler_pdf(args.pdf)
        else:
            texto = args.texto.read_text(encoding="utf-8")
    except Exception as exc:
        print(f"Erro ao ler o texto: {exc}", file=sys.stderr)
        return 2
    secoes = [s.strip() for s in args.secoes.split(",") if s.strip()]
    resultado = analisar_texto(texto, secoes)
    if args.como_json:
        print(json.dumps(resultado, ensure_ascii=False, indent=2))
    else:
        print(f"Caracteres extraídos: {resultado['caracteres']}")
        for problema in resultado["problemas"]:
            print(f"- [{problema['nivel']}] {problema['tipo']}: {problema['detalhe']}")
        print("OK: texto extraído sem erros." if resultado["ok"] else "ATENÇÃO: há erros de extração.")
    return 0 if resultado["ok"] else 1


if __name__ == "__main__":
    raise SystemExit(main())
