# Resumo: vetores de Armas por Traço de Classe

## Problema

Armas Leves, Médias e Pesadas (custos de Vigor 2, 3 e 4) com papéis diferentes: a Leve com Golpes de Quebra fortes e baixo dano, a Pesada com maior dano e maior dano à Postura. Os números (dano aos PVs, dano à Postura e multiplicador do Golpe de Quebra) devem ficar balanceados entre si e escalar por fatores globais: **u** para o dano aos PVs e **w** para o dano à Postura.

## Pontos levantados sobre as anotações

- O Vigor Máximo vai de 6 a 10 conforme o Nível, não é fixo em 10. A comparação deve ser por dano por Rodada em cada faixa de Vigor.
- Bônus planos por Ataque (Flanquear, Caído) favorecem a Leve, que ataca mais vezes. Decisão: fazê-los escalar com o Traço.
- O multiplicador do Golpe de Quebra compensa a diferença de dano por Ataque. Decimais complicam a mesa por causa do arredondamento por parte. Passos de 0,5 e inteiros decrescentes são preferíveis.
- Habilidades específicas por Traço (como Atordoado com Arma Pesada) podem usar o Vigor que sobra.

## Vetores propostos (dados fora da conta)

| Grandeza | Leve | Média | Pesada |
|---|---|---|---|
| Custo de Vigor | 2 | 3 | 4 |
| Dano por Ataque (× u) | 6 | 10 | 15 |
| Dano por Vigor | 3,0 | 3,33 | 3,75 |
| Dano à Postura por Ataque (× w) | 3 | 6 | 9 |
| Postura por Vigor | 1,5 | 2,0 | 2,25 |
| Multiplicador do Golpe de Quebra | 6x | 3x | 2x |
| Dano do Golpe (× u) | 36 | 30 | 30 |

**Raciocínio:**
1. O dano por Ataque é inversamente proporcional ao número de Ataques (proporção 5 : 3 : 2), o que iguala o dano esperado.
2. O produto Postura por Ataque × multiplicador é constante (18), o que iguala o ganho esperado via Golpe de Quebra.
3. Para a Postura por Vigor ser crescente, os multiplicadores (U, V, W) precisam cumprir 2U > 3V > 4W. Com W = 2 e V = 3, o menor U é 5, e escolhi 6 para dar à Leve um Golpe 20% maior.

## Dano por Rodada conforme o Vigor Máximo (u = 1, w = 1)

| Vigor (Níveis) | Dano por Rodada (L / M / P) | Postura por Rodada (L / M / P) |
|---|---|---|
| 6 (1-4) | 18 / 20 / 15 | 9 / 12 / 9 |
| 7 (5-9) | 18 / 20 / 15 | 9 / 12 / 9 |
| 8 (10-14) | 24 / 20 / 30 | 12 / 12 / 18 |
| 9 (15-19) | 24 / 30 / 30 | 12 / 18 / 18 |
| 10 (20) | 30 / 30 / 30 | 15 / 18 / 18 |
| Média ponderada pelos Níveis | 21,6 / 23,0 / 23,25 | 10,8 / 13,8 / 13,95 |

## Disparidades encontradas

- **Níveis 1 a 9 (Vigor 6 e 7):** a Pesada faz 1 Ataque por Rodada e fica 25% abaixo da Média e 17% abaixo da Leve em dano, com alta variância (errar custa a Rodada).
- **Níveis 10 a 14 (Vigor 8):** a Média fica pior que a Leve em dano e empata com ela em Postura, perdendo o papel de meio-termo.
- **Níveis 15 a 20:** disparidade pequena.
- **Causa:** a divisão do Vigor por 2, 3 e 4 só fecha em múltiplos de 12, não os vetores em si.

## Pendências e sugestões

- Ajustar a progressão de Vigor, ou dar habilidades baratas por Traço usando a sobra, principalmente à Pesada nos Níveis baixos.
- Trocar o +5 fixo de Postura do Ataque Crítico (e da Falha Crítica) pelo dano à Postura do próprio Ataque.
- Calibrar a Postura Máxima (30) e a recuperação (5 por Rodada), que parece alta para os Níveis baixos, onde um atacante sozinho leva de 4 a 7 Rodadas para quebrar a Postura.
- Bônus aditivos (Escalas, upgrades) devem seguir aproximadamente a proporção 2 : 3,3 : 5 entre Traços.
- Definir como o multiplicador variável do Golpe se aplica a Armas com vários componentes de dano.
- Obter dados reais de Bloqueio e Armaduras para comparar os três perfis (desviador, bloqueador e dano).

## Arquivos relacionados

- `Vetores de Armas por Traço de Classe.md`: tabela e raciocínio.
- `balanceamento_armas.py`: recebe `--u` e `--w` (e opcionalmente `--postura-max` e `--recuperacao`) e calcula todos os números.
