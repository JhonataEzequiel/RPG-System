#!/usr/bin/env python3
"""Corrige padronizações de texto nos .md do sistema.

Uso:
    python corrigir_texto.py "C:/caminho/da/pasta"            # corrige
    python corrigir_texto.py "C:/caminho/da/pasta" --simular  # só mostra o que mudaria

O que o script faz:
  1. Quantidade de Ações em minúsculo (uma/duas/três Ação/Ações), exceto no início
     de frase: após ":", no meio de frase, em listas ("Uma, Duas ou Três Ações")
     e em "Com Uma Ação". Rótulos de tabela como "|Uma Ação|-10%|" e frases que
     começam com "Uma Ação" ficam intactos.
  2. "metro"/"metros" concordando com o valor: singular para 0,x e 1,x
     ("1,5 metro"), plural para 2 ou mais ("2 metros", "2,5 metros").
  3. "PM"/"PMs" e "Ponto de Mana"/"Pontos de Mana" com a mesma regra:
     "0 PM", "1 PM", "1,5 PM", "0,25 PM", "4 PMs", "2,5 PMs", "0 Ponto de Mana".

O que o script NÃO altera (de propósito):
  - Valores de Duração (Instantânea, Permanente) e de Alcance (Toque, Deslocamento,
    Ilimitado): são termos do sistema nesse contexto.
  - Campos do Layout de Monstros e demais termos do sistema (Tipo, Papel, Tamanho,
    Sentidos, Idiomas, Perícias etc.): nenhum padrão abaixo chega perto deles.

Os arquivos são lidos e gravados em bytes, então as quebras de linha (CRLF/LF)
originais são preservadas.
"""
import re
import sys
from pathlib import Path

# ---------------------------------------------------------------------------
# Padrões
# ---------------------------------------------------------------------------
NUM = r"(?:\d{1,3}(?:\.\d{3})+(?:,\d+)?|\d+(?:,\d+)?)"  # 25 | 1,5 | 1.050
QTD = r"(?:Uma|Duas|Três)"
ACAO = r"Aç(?:ão|ões)"

# Uma/Duas/Três seguido de Ação/Ações, direto ou por lista ("Uma, Duas ou Três Ações")
RE_QTD = re.compile(
    rf"\b({QTD})\b(?=(?:\s*,\s*{QTD}\b)*(?:\s+ou\s+{QTD}\b)?\s+{ACAO}\b)"
)
RE_ROTULO = re.compile(rf"\s+{ACAO}\**\s*(?:\||$)")  # "Uma Ação" sozinho na célula

RE_PM = re.compile(rf"(?<![\d.,])({NUM}) (PMs?)\b")
RE_PONTO_MANA = re.compile(rf"(?<![\d.,])({NUM}) ([Pp]ontos? de [Mm]ana)\b")
RE_METRO = re.compile(rf"(?<![\d.,])({NUM}) (metros?)\b")


# ---------------------------------------------------------------------------
# Auxiliares
# ---------------------------------------------------------------------------
def linha_de(texto, pos):
    return texto.count("\n", 0, pos) + 1


def inicio_de_frase(texto, pos, depois):
    """True se a palavra na posição `pos` abre uma frase (deve manter a maiúscula)."""
    antes = texto[:pos].rsplit("\n", 1)[-1]
    antes = re.sub(r"[\s*_#>\-]+$", "", antes)  # ignora espaços, negrito, #, >, -
    if antes == "":
        return True
    if antes[-1] in ".!?":
        return True
    if antes[-1] == "|":  # início de célula: só mantém se for um rótulo isolado
        return bool(RE_ROTULO.match(depois))
    return False


def singular(num):
    """True/False para singular/plural (0 e 1 usam singular)."""
    if "," in num:
        parte_inteira = int(num.split(",")[0].replace(".", ""))
        return parte_inteira in (0, 1)
    n = int(num.replace(".", ""))
    return n in (0, 1)


# ---------------------------------------------------------------------------
# Correções
# ---------------------------------------------------------------------------
def corrigir_acoes(texto, relatorio):
    def troca(m):
        fim = texto.find("\n", m.end())
        depois = texto[m.end(): fim if fim != -1 else len(texto)]
        if inicio_de_frase(texto, m.start(), depois):
            return m.group(0)
        novo = m.group(1).lower()
        relatorio.append(("Ações", linha_de(texto, m.start()), m.group(1), novo))
        return novo

    return RE_QTD.sub(troca, texto)


def corrigir_unidade(texto, regex, tipo, sing, plur, relatorio):
    def troca(m):
        num, unidade = m.group(1), m.group(2)
        eh_sing = singular(num)
        certo = sing if eh_sing else plur
        if unidade == certo:
            return m.group(0)
        novo = f"{num} {certo}"
        relatorio.append((tipo, linha_de(texto, m.start()), m.group(0), novo))
        return novo

    return regex.sub(troca, texto)


def corrigir_ponto_mana(texto, relatorio):
    def troca(m):
        num, unidade = m.group(1), m.group(2)
        eh_sing = singular(num)
        certo = re.sub(r"^[Pp]ontos?", lambda u: u.group(0)[0] + ("onto" if eh_sing else "ontos"), unidade)
        if unidade == certo:
            return m.group(0)
        novo = f"{num} {certo}"
        relatorio.append(("Ponto de Mana", linha_de(texto, m.start()), m.group(0), novo))
        return novo

    return RE_PONTO_MANA.sub(troca, texto)


def corrigir(texto):
    relatorio = []
    texto = corrigir_acoes(texto, relatorio)
    texto = corrigir_unidade(texto, RE_METRO, "metro", "metro", "metros", relatorio)
    texto = corrigir_unidade(texto, RE_PM, "PM", "PM", "PMs", relatorio)
    texto = corrigir_ponto_mana(texto, relatorio)
    return texto, relatorio


# ---------------------------------------------------------------------------
# Execução
# ---------------------------------------------------------------------------
def main():
    args = [a for a in sys.argv[1:] if not a.startswith("--")]
    simular = "--simular" in sys.argv
    if not args:
        sys.exit(__doc__)

    total = 0
    por_tipo = {}
    for arq in sorted(Path(args[0]).rglob("*.md")):
        try:
            texto = arq.read_bytes().decode("utf-8")
        except (UnicodeDecodeError, OSError):
            print(f"Ignorado (não foi possível ler): {arq}")
            continue

        novo, relatorio = corrigir(texto)

        if not relatorio:
            continue
        total += len(relatorio)
        print(f"{arq}: {len(relatorio)}")
        for tipo, linha, antes, depois in relatorio:
            por_tipo[tipo] = por_tipo.get(tipo, 0) + 1
            if simular:
                print(f"    linha {linha} [{tipo}]  \"{antes}\" -> \"{depois}\"")
        if not simular:
            arq.write_bytes(novo.encode("utf-8"))

    print(f"\n{total} correção(ões)" + (" (simulação, nada foi alterado)" if simular else ""))
    for tipo, n in sorted(por_tipo.items()):
        print(f"  {tipo}: {n}")


if __name__ == "__main__":
    main()