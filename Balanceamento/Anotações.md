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