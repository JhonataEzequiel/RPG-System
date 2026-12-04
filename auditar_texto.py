#!/usr/bin/env python3
"""Relatório (somente leitura) de possíveis inconsistências nos .md.

Uso: python auditar_texto.py "C:/caminho/da/pasta"

1. Palavras que começam com maiúscula logo após ":" (agrupadas por campo e palavra).
2. Concordância: "1 PMs", "2 PM", "1,5 metro", "2 metros" escrito no singular etc.
"""
import re
import sys
from collections import Counter, defaultdict
from pathlib import Path

DOIS_PONTOS = re.compile(r"([A-Za-zÀ-ÿ][A-Za-zÀ-ÿ ]{1,30}?)\**:[\s*_]*([A-ZÀ-Ý][\wÀ-ÿ'’]*)")
CHECAGENS = {
    "PM no singular com mais de 1 (ou 1 no plural)":
        re.compile(r"(?<![\d.,])(?:1 PMs|(?:[2-9]|\d{2,}) PM)\b"),
    "metro no singular com valor maior que 1":
        re.compile(r"(?<![\d.,])(?:1,\d+|[2-9]|\d{2,}) metro\b"),
}

def main():
    if len(sys.argv) < 2:
        sys.exit(__doc__)
    contagem = Counter()
    exemplos = defaultdict(list)
    achados = defaultdict(list)
    for arq in Path(sys.argv[1]).rglob("*.md"):
        try:
            linhas = arq.read_text(encoding="utf-8").splitlines()
        except (UnicodeDecodeError, OSError):
            continue
        for i, linha in enumerate(linhas, 1):
            if linha.lstrip().startswith("```"):
                continue
            for m in DOIS_PONTOS.finditer(linha):
                campo = m.group(1).strip().split("  ")[-1]
                chave = (campo.split(" | ")[-1][-30:], m.group(2))
                contagem[chave] += 1
                if len(exemplos[chave]) < 2:
                    exemplos[chave].append(f"{arq.name}:{i}")
            for nome, rx in CHECAGENS.items():
                for m in rx.finditer(linha):
                    achados[nome].append(f"{arq.name}:{i}  \"{m.group(0)}\"")
    print("== Maiúscula após ':' (campo -> palavra: ocorrências) ==")
    for (campo, palavra), n in sorted(contagem.items(), key=lambda x: (x[0][0], -x[1])):
        print(f"{campo} -> {palavra}: {n}  (ex.: {', '.join(exemplos[(campo, palavra)])})")
    for nome, lista in achados.items():
        print(f"\n== {nome}: {len(lista)} ==")
        for x in lista:
            print("  " + x)

if __name__ == "__main__":
    main()