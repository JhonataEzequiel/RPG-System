O maior problema para se resolver no sistema é: como balancear a existência de Armas com gastos de Vigor diferente.

Os Traços de Classe são: Leve, Média, e Pesada. Cada uma delas gasta, respectivamente: 2, 3 e 4 de Vigor para Atacar.

Considerando 10 de Vigor Máximo:

Leves -> 5 Ataques, sobra 0 de Vigor;
Médias -> 3 Ataques, sobra 1 de Vigor;
Pesadas -> 2 Ataques, sobra 2 de Vigor.

A identidade que quero para cada uma é a seguinte:

Leves:
- **Prós**: são capazes de distribuir críticos avassaladores, e são versáteis por conta do seu baixo custo de Vigor.
- **Contras**: baixo alcance, baixo dano, baixo dano à Postura.

Médias:
- **Prós**: meio termo entre os dois tipos de Arma. Alcance médio, dano médio, versatilidade média, e dano à Postura médio.
- **Contras**: não é excelente em nenhum ponto.

Pesadas:
- **Prós**: maior dano e alcance, maior dano à Postura.
- **Contra**: maior custo de Vigor, o que as torna pouco versáteis.

Para isso ser possível, cada Traço de Classe precisa ter seu próprio sistema de upgrade e também bônus de Escalas. Não é possível manter o sistema balanceado se cada classe de Arma possuir os mesmos bônus e upgrades.

Os seguintes valores são pensados:

Leves:
- Tem o menor dano por Vigor, e dano à Postura por Vigor. Tem o maior multiplicador de crítico, sendo Ux.
  
Médias:
- O dano por Vigor e o dano à Postura por Vigor são medianos. Tem um multiplicador de crítico de Vx.

Pesadas:
- O dano por Vigor e o dano à Postura é o maior de todos. Tem um multiplicador de crítico de Wx.

Chamemos:
- **CL**: Custo de Vigor da Arma Leve;
- **CM**: Custo de Vigor da Arma Média;
- **CP**: Custo de Vigor da Arma Pesada;

- **V**: Vigor Máximo;

- **DL**: dano aos PVs da Arma Leve;
- **DM**: dano aos PVs da Arma Média;
- **DP**: dano aos PVs da Arma Pesada;

- **DPL**: dano à Postura da Arma Leve;
- **DPM**: dano à Postura da Arma Média;
- **DPP**: dano à Postura da Arma Pesada;

- **FC**: Fator Crítico, varia conforme o tipo de Arma (U, V, W);

Problema: suponha que todas as Armas causem algum dano à Postura e aos PVs. Suponha uma Postura Máxima P. A quantidade de Ataques necessária para que a Postura saia de P e vá para zero (QAP) deve seguir a regra:
- QAP Leve > QAP Média > QAP Pesada

Suponha PVs Máximos PVM. A quantidade de Ataques necessária para que PVM chegue a zero (QAPVM) deve seguir a regra:
- QAPVM Leve > QAPVM Média > QAPVM Pesada

Calcular DL, DM, DP, DPL, DPM, DPP, tal que: DL < DM < DP e DPL < DPM < DPP. O resultado devem ser os inteiros A, B, C, D, E, F, tal que: AxDL, BxDM, CxDP, DxDPL, ExDPM, e FxDPP satisfaçam todas as condições.

Calcular U, V, W, tal que: U é um inteiro. V é um inteiro menor que U. W é um inteiro menor que V.

Objetivo: as Armas ficam balanceadas entre si, mas com papéis diferentes. Eu não quero bater o martelo em números brutos (DL, DM, DP, DPL, DPM, DPP) agora. Eu prefiro trabalhar com multiplicadores, pois será mais fácil de atualizar todo o balanceamento se eu decidir aumentar ou diminuir o dano.

Resultado:

| Vetor                    | leve | média | pesada |
| ------------------------ | ---- | ----- | ------ |
| Dano por Ataque (× u)    | 3    | 5     | 7      |
| Postura por Ataque (× w) | 2    | 5     | 10     |
| Multiplicador do Golpe   | 5    | 3     | 2      |


# Vetores finais

## Vigor

- Vigor inicial: 6
- +1 de vigor a cada nível múltiplo de 5
- O vigor regenera por completo a cada rodada e não se acumula

## Armas

|                          | leve | média | pesada |
| ------------------------ | ---- | ----- | ------ |
| Custo de vigor           | 2    | 3     | 4      |
| Dano                     | 2    | 3     | 5      |
| Dano à postura           | 1    | 2     | 3      |
| Multiplicador de crítico | ×6   | ×3    | ×2     |
| Dano do crítico          | 12   | 9     | 10     |

**Vetores:**

- Custo: (2, 3, 4)
- Dano: (2, 3, 5)
- Postura: (1, 2, 3)
- Crítico: (6, 3, 2)

## Dados de postura

Gastar vigor para adicionar um dado ao dano contra a postura:

|Custo|Dado|
|---|---|
|1 de vigor|1d4|
|2 de vigor|1d8|

- Limite de **1 dado por turno**.
- O dado causa dano apenas à postura.

## Crítico

- Quando a postura do inimigo é esgotada, os jogadores podem causar um ataque crítico.
- O crítico **não gasta vigor**.
- Dano do crítico = dano da arma × multiplicador de crítico.


Personagens mágicos são melhores para caçar criaturas mágicas e obter runas, enquanto os físicos são melhores para caçar criaturas físicas e obter tesouros físicos, como dinheiro e pedras de aprimoramento.


Em questão de dados, ficaria assim:

| NV  | Leve | Média | Pesada | Dano médio (L / M / P) |
| --- | ---- | ----- | ------ | ---------------------- |
| 1   | 2d4  | 3d4   | 5d4    | 5 / 7,5 / 12,5         |
| 2   | 2d6  | 3d6   | 5d6    | 7 / 10,5 / 17,5        |
| 3   | 2d8  | 3d8   | 5d8    | 9 / 13,5 / 22,5        |
| 4   | 2d10 | 3d10  | 5d10   | 11 / 16,5 / 27,5       |
| 5   | 2d12 | 3d12  | 5d12   | 13 / 19,5 / 32,5       |
| 6   | 4d6  | 6d6   | 10d6   | 14 / 21 / 35           |
| 7   | 4d8  | 6d8   | 10d8   | 18 / 27 / 45           |
| 8   | 4d10 | 6d10  | 10d10  | 22 / 33 / 55           |
| 9   | 4d12 | 6d12  | 10d12  | 26 / 39 / 65           |
| 10  | 6d8  | 9d8   | 15d8   | 27 / 40,5 / 67,5       |

### Opção 1: dano fixo (sem rolar)

Use a média de cada nível, arredondando para cima quando sair ,5, já que você não quer perder dano.

| NV  | Leve | Média | Pesada |
| --- | ---- | ----- | ------ |
| 1   | 5    | 8     | 13     |
| 2   | 7    | 11    | 18     |
| 3   | 9    | 14    | 23     |
| 4   | 11   | 17    | 28     |
| 5   | 13   | 20    | 33     |
| 6   | 14   | 21    | 35     |
| 7   | 18   | 27    | 45     |
| 8   | 22   | 33    | 55     |
| 9   | 26   | 39    | 65     |
| 10  | 27   | 41    | 68     |
### Opção 2: híbrida (rola o núcleo, soma o resto)

Nos níveis 1 a 5 não muda nada (2 / 3 / 5 dados já são poucos). A partir do NV 6 você rola só 2 / 3 / 5 dados do tipo do nível e soma um bônus fixo no lugar dos dados extras.

| NV  | Leve      | Média     | Pesada    |
| --- | --------- | --------- | --------- |
| 6   | 2d6 + 7   | 3d6 + 11  | 5d6 + 18  |
| 7   | 2d8 + 9   | 3d8 + 14  | 5d8 + 23  |
| 8   | 2d10 + 11 | 3d10 + 17 | 5d10 + 28 |
| 9   | 2d12 + 13 | 3d12 + 20 | 5d12 + 33 |
| 10  | 2d8 + 18  | 3d8 + 27  | 5d8 + 45  |
Considerando 40 de dano médio por ataque (NV 10 da arma média) + 60 de escalas = 100 de dano por ataque. Mitigando 40%, num duelo contra outro jogador que dure 4 rodadas. Os PVs do defensor devem ser entre 360 e 480. 

### Opção A: dado máximo + CON × 2

**HP por nível = 8 + (2 × CON)**  
HP no NV 20: 14 (NV 1) + 152 (NV 2 ao 20) + 314 = **480**

Fórmula: máximo do dado de vida + 2xcon.

PM por nível = máximo do dado de mana + sab. Com d8, o resultado no NV 20 é 320.