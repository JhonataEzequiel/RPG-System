O maior problema para se resolver no sistema é: como balancear a existência de Armas com gastos de Vigor diferente.

Os Traços de Classe são: Leve, Média, e Pesada. Cada uma delas gasta, respectivamente: 2, 3 e 4 de Vigor para Atacar.

Considerando 10 de Vigor Máximo:

Leves -> 5 Ataques, sobra 0 de Vigor; Médias -> 3 Ataques, sobra 1 de Vigor; Pesadas -> 2 Ataques, sobra 2 de Vigor.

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

|**Atributo**|**Leve**|**Média**|**Pesada**|
|:--|:-:|:-:|:-:|
|**Custo de Vigor**|2|3|4|
|**Dano** (vetor)|2|4|7|
|**Dano à Postura** (vetor)|1|2|3|
|**Multiplicador de crítico**|×9|×4|×2|
|**Dano por Vigor**|1,00|1,33|1,75|
|**Postura por Vigor**|0,50|0,67|0,75|
|**Dano do Ataque Crítico**|18|16|14|

### Tabelas de Bônus de Melhoria

O Bônus de Melhoria acumulado é o vetor de Dano × uma unidade de dados por Nível da Arma. Usei esta unidade:

|Nível da Arma|2|3|4|5|6|7|8|9|10|
|---|---|---|---|---|---|---|---|---|---|
|Unidade|1d4|1d6|1d8|1d10|1d12|2d6|2d8|2d10|2d12|

Como a proporção 2 : 4 : 7 vale em toda linha, o vetor é preservado, a quantidade de dados nunca diminui e a média sobe a cada Nível. O NV 1 não tem Bônus (só o dano base da Arma).

Na coluna "Dados + média", o jogador rola até 3 dados e o restante vira valor fixo, arredondado para cima. Quando o Bônus já tem 3 dados ou menos, essa coluna repete a rolagem. A coluna "Só média" arredonda o total para cima.

**Armas Leves**

|Nível|Só dados|Dados + média|Só média|
|---|---|---|---|
|2|2d4|2d4|5|
|3|2d6|2d6|7|
|4|2d8|2d8|9|
|5|2d10|2d10|11|
|6|2d12|2d12|13|
|7|4d6|3d6 + 4|14|
|8|4d8|3d8 + 5|18|
|9|4d10|3d10 + 6|22|
|10|4d12|3d12 + 7|26|

**Armas Médias**

|Nível|Só dados|Dados + média|Só média|
|---|---|---|---|
|2|4d4|3d4 + 3|10|
|3|4d6|3d6 + 4|14|
|4|4d8|3d8 + 5|18|
|5|4d10|3d10 + 6|22|
|6|4d12|3d12 + 7|26|
|7|8d6|3d6 + 18|28|
|8|8d8|3d8 + 23|36|
|9|8d10|3d10 + 28|44|
|10|8d12|3d12 + 33|52|

**Armas Pesadas**

|Nível|Só dados|Dados + média|Só média|
|---|---|---|---|
|2|7d4|3d4 + 10|18|
|3|7d6|3d6 + 14|25|
|4|7d8|3d8 + 18|32|
|5|7d10|3d10 + 22|39|
|6|7d12|3d12 + 26|46|
|7|14d6|3d6 + 39|49|
|8|14d8|3d8 + 50|63|
|9|14d10|3d10 + 61|77|
|10|14d12|3d12 + 72|91|

## Dano à Postura

Evoluir o Nível de uma Arma também aumenta o dano à Postura que ela causa. Utilizando 4 no vetor 1:2:3, temos:

| NV da Arma | Leve | Média | Pesada | Média por Rodada (3 Ataques) |
| ---------- | ---- | ----- | ------ | ---------------------------- |
| 1–2        | 4    | 8     | 12     | 24                           |
| 3–4        | 6    | 12    | 18     | 36                           |
| 5–6        | 8    | 16    | 24     | 48                           |
| 7–9        | 10   | 20    | 30     | 60                           |
| 10         | 12   | 24    | 36     | 72                           |

A fórmula seria:

**Dano novo à Postura = Dano anterior à Postura + Dano base à Postura/2**

Com o dano base à Postura = 4, temos:

**Dano novo = Dano anterior + 2**

## Dano Base

No NV 1, as Armas vão causar entre 1 e 5 vezes o vetor:

- Leve: entre 2 e 10 de dano.
- Média: entre 4 e 20 de dano.
- Pesada: entre 7 e 35 de dano.

Escolhendo uma faixa melhor, ficaria:

- Leve: entre 5 e 10 de dano.
- Média: entre 10 e 20 de dano.
- Pesada: entre 17 e 35 de dano.

# Combinações de Dados de RPG (por Média)

Valores médios base (d4 a d12):
- 1d4 = 2,5
- 1d6 = 3,5
- 1d8 = 4,5
- 1d10 = 5,5
- 1d12 = 6,5

---

## Leve (média entre 5 e 10)

| Dado | Média | Status |
| :--- | :---: | :----: |
| 2d4  |   5   |   V    |
| 1d10 |  5,5  |   V    |
| 1d12 |  6,5  |   V    |
| 2d6  |   7   |   V    |
| 3d4  |  7,5  |   V    |
| 2d8  |   9   |   V    |
| 4d4  |  10   |   V    |

## Média (média entre 10 e 20)

| Dado | Média | Status |
| :--- | :---: | :----: |
| 4d4  |  10   |   V    |
| 3d6  | 10,5  |   V    |
| 2d10 |  11   |   V    |
| 2d12 |  13   |   V    |
| 3d8  | 13,5  |   V    |
| 4d6  |  14   |   V    |
| 3d10 | 16,5  |   V    |
| 4d8  |  18   |   V    |
| 3d12 | 19,5  |   V    |
| 5d4  | 12,5  |   F    |
| 6d4  |  15   |   F    |
| 5d6  | 17,5  |   F    |
| 7d4  | 17,5  |   F    |
| 8d4  |  20   |   F    |

## Pesada (média entre 17 e 35)

| Dado | Média | Status |
| :--- | :---: | :----: |
| 5d6  | 17,5  |   V    |
| 4d8  |  18   |   V    |
| 3d12 | 19,5  |   V    |
| 4d10 |  22   |   V    |
| 5d8  | 22,5  |   V    |
| 4d12 |  26   |   V    |
| 5d10 | 27,5  |   V    |
| 5d12 | 32,5  |   V    |
| 7d4  | 17,5  |   F    |
| 8d4  |  20   |   F    |
| 6d6  |  21   |   F    |
| 9d4  | 22,5  |   F    |
| 7d6  | 24,5  |   F    |
| 10d4 |  25   |   F    |
| 6d8  |  27   |   F    |
| 11d4 | 27,5  |   F    |
| 8d6  |  28   |   F    |
| 12d4 |  30   |   F    |
| 7d8  | 31,5  |   F    |
| 9d6  | 31,5  |   F    |
| 13d4 | 32,5  |   F    |
| 6d10 |  33   |   F    |
| 10d6 |  35   |   F    |
| 14d4 |  35   |   F    |

## Escalas

No NV 10 de Arma, uma Escala S em dois Atributos com valor 10 concede +80 de dano em uma Arma Média (+40 na Leve e +140 na Pesada).

Isso faz com que uma Espada Longa (média) SS NV 10 fique com:

**Dano = 10 até 20 + 52 + 80 = 142~152**

Considerando 147 de dano por ataque. Para 40% de mitigação com defesas, temos 88,2 de dano efetivo por ataque. Para aguentar 4 rodadas, com 3 ataques por rodada, o HP tem que ser próximo de 1.060. 1.060/20 = 53 de HP por nível.

A progressão esperada por Nível do personagem é:

|Nível do personagem|Nível esperado da Arma|
|---|---|
|1–2|1|
|3–4|2|
|5–6|3|
|7–8|4|
|9–10|5|
|11–12|6|
|13–14|7|
|15–16|8|
|17–18|9|
|19–20|10|

Ao subir o Nível da Arma, sobe a qualidade das Escalas possíveis nela:

|NV da Arma|Escala máxima permitida|
|---|---|
|1|E|
|2|E|
|3|D|
|4|D|
|5|C|
|6|C|
|7|B|
|8|B|
|9|A|
|10|S|

### Bônus de Escala

Cada Escala de uma Arma é composta por um grau (E a S) ligado a um Atributo. O bônus de cada Atributo da Escala é calculado separadamente, e os resultados são somados. Todos os bônus são inteiros, fixos e não cumulativos: use apenas o valor correspondente ao Atributo e ao grau atuais da Escala.

- Valores ímpares do Atributo usam o par imediatamente inferior (por exemplo, Atributo 7 usa a coluna 6; Atributo 19 usa a coluna 18).
- Atributos com valor menor que 2 não concedem bônus. Valores negativos não subtraem dano.
- A progressão não tem limite máximo de Atributo. As tabelas abaixo vão até 20 apenas para facilitar a consulta; acima disso, continue usando a fórmula.
- O bônus de cada classe de Arma segue exatamente o vetor de dano **2 : 4 : 7**.
- Cada avanço de dois pontos no Atributo aumenta o bônus em +2 na Leve, +4 na Média e +7 na Pesada, em qualquer grau de Escala.
- Cada avanço de uma letra na Escala aumenta o bônus em +2 na Leve, +4 na Média e +7 na Pesada, para qualquer Atributo igual ou superior a 2.

**Fórmula:**

Para Atributo menor que 2:

$$  
U = 0  
$$

Para Atributo igual ou superior a 2:

$$  
U = \left\lfloor\frac{A}{2}\right\rfloor + G - 1  
$$

O bônus é calculado por classe de Arma:

- **Leve:** bônus = $2U$
- **Média:** bônus = $4U$
- **Pesada:** bônus = $7U$

Sendo:

- **A**: valor atual do Atributo;
- **G**: grau numérico da Escala (E = 1, D = 2, C = 3, B = 4, A = 5, S = 6);
- **U**: unidades de Escala.

O valor de $\left\lfloor A/2 \right\rfloor$ faz com que Atributos ímpares usem o par imediatamente inferior. O cálculo é feito para cada Atributo da arma separadamente; depois, os bônus são somados. Por exemplo, uma arma Média SS com dois Atributos 10 recebe +40 de cada Escala, totalizando +80.

**Armas Leves**

|Escala|Atr. 2|Atr. 4|Atr. 6|Atr. 8|Atr. 10|Atr. 12|Atr. 14|Atr. 16|Atr. 18|Atr. 20|
|---|---|---|---|---|---|---|---|---|---|---|
|E|2|4|6|8|10|12|14|16|18|20|
|D|4|6|8|10|12|14|16|18|20|22|
|C|6|8|10|12|14|16|18|20|22|24|
|B|8|10|12|14|16|18|20|22|24|26|
|A|10|12|14|16|18|20|22|24|26|28|
|S|12|14|16|18|20|22|24|26|28|30|

**Armas Médias**

|Escala|Atr. 2|Atr. 4|Atr. 6|Atr. 8|Atr. 10|Atr. 12|Atr. 14|Atr. 16|Atr. 18|Atr. 20|
|---|---|---|---|---|---|---|---|---|---|---|
|E|4|8|12|16|20|24|28|32|36|40|
|D|8|12|16|20|24|28|32|36|40|44|
|C|12|16|20|24|28|32|36|40|44|48|
|B|16|20|24|28|32|36|40|44|48|52|
|A|20|24|28|32|36|40|44|48|52|56|
|S|24|28|32|36|40|44|48|52|56|60|

**Armas Pesadas**

|Escala|Atr. 2|Atr. 4|Atr. 6|Atr. 8|Atr. 10|Atr. 12|Atr. 14|Atr. 16|Atr. 18|Atr. 20|
|---|---|---|---|---|---|---|---|---|---|---|
|E|7|14|21|28|35|42|49|56|63|70|
|D|14|21|28|35|42|49|56|63|70|77|
|C|21|28|35|42|49|56|63|70|77|84|
|B|28|35|42|49|56|63|70|77|84|91|
|A|35|42|49|56|63|70|77|84|91|98|
|S|42|49|56|63|70|77|84|91|98|105|

## Escalas de Armaduras

### Postura nas Escalas da Armadura

A fórmula de unidades é a mesma das Armas (U = ⌊A/2⌋ + G − 1). Cada unidade de Escala concede **5 de Postura**, e Atributo menor que 2 não concede nada.

|Escala|Atr. 2|Atr. 4|Atr. 6|Atr. 8|Atr. 10|Atr. 12|Atr. 14|Atr. 16|Atr. 18|Atr. 20|
|---|---|---|---|---|---|---|---|---|---|---|
|E|5|10|15|20|25|30|35|40|45|50|
|D|10|15|20|25|30|35|40|45|50|55|
|C|15|20|25|30|35|40|45|50|55|60|
|B|20|25|30|35|40|45|50|55|60|65|
|A|25|30|35|40|45|50|55|60|65|70|
|S|30|35|40|45|50|55|60|65|70|75|

Para o jogador em progressão esperada, com duas Escalas e Atributo no teto do par de Níveis, a Postura Total (40 + bônus) fica assim:

| NV da Armadura | Escala máx. | U por Escala | Postura Total | Postura ÷ dano por Rodada da Média |
| -------------- | ----------- | ------------ | ------------- | ---------------------------------- |
| 1              | E           | 2            | 60            | 2,5                                |
| 2              | E           | 2            | 60            | 2,5                                |
| 3              | D           | 4            | 80            | 2,2                                |
| 4              | D           | 4            | 80            | 2,2                                |
| 5              | C           | 6            | 100           | 2,1                                |
| 6              | C           | 6            | 100           | 2,1                                |
| 7              | B           | 8            | 120           | 2,0                                |
| 8              | B           | 8            | 120           | 2,0                                |
| 9              | A           | 9            | 130           | 2,2                                |
| 10             | S           | 10           | 140           | 1,9                                |

## Defesa por Nível de Armadura

A Defesa foi calibrada em 40% do dano médio de uma Arma Média no mesmo Nível, com dano base médio 15 (faixa 10–20), o Bônus de Melhoria da coluna "Só média" e duas Escalas no teto. O NV 10 bate com o seu exemplo (147 × 0,4 ≈ 59).

|NV da Armadura|1|2|3|4|5|6|7|8|9|10|
|---|---|---|---|---|---|---|---|---|---|---|
|Dano médio da Arma Média|31|41|61|65|85|89|107|115|131|147|
|Defesa (Física e Mágica)|12|16|24|26|34|36|43|46|52|59|

No NV 1, a defesa das Armaduras aumentará conforme o peso delas. O valor do Nível 1 será sempre par para facilitar as contas. Os valores serão: 4, 6, 8, 10, 12, 14, 16.