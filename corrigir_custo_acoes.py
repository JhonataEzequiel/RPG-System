#!/usr/bin/env python3
"""Deixa em minúsculo a quantidade de Ações após ":" (Uma/Duas/Três Ação/Ações).

Uso:
    python corrigir_custo_acoes.py "C:/caminho/da/pasta"            # corrige
    python corrigir_custo_acoes.py "C:/caminho/da/pasta" --simular  # só mostra
"""
import re
import sys
from pathlib import Path

# ":" + (negrito/espaços opcionais) + Uma/Duas/Três + Ação/Ações
PADRAO = re.compile(r"(:[\s*_]*)(Uma|Duas|Três)(?=\s+Aç(?:ão|ões)\b)")

def corrigir(texto):
    return PADRAO.subn(lambda m: m.group(1) + m.group(2).lower(), texto)

def main():
    args = [a for a in sys.argv[1:] if not a.startswith("--")]
    simular = "--simular" in sys.argv
    if not args:
        sys.exit(__doc__)
    total = 0
    for arq in Path(args[0]).rglob("*.md"):
        try:
            texto = arq.read_text(encoding="utf-8")
        except (UnicodeDecodeError, OSError):
            print(f"Ignorado (não foi possível ler): {arq}")
            continue
        novo, n = corrigir(texto)
        if n:
            total += n
            print(f"{arq}: {n}")
            if not simular:
                arq.write_text(novo, encoding="utf-8", newline="")
    print(f"\n{total} correção(ões)" + (" (simulação, nada foi alterado)" if simular else ""))

if __name__ == "__main__":
    main()