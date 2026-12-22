## Problema e objetivo

O maior problema a ser resolvido no sistema é como balancear a existência de Armas com custos de Vigor diferentes.

Os Traços de Classe são Leve, Média e Pesada. Cada um gasta, respectivamente, 2, 3 e 4 de Vigor para Atacar.

**Objetivo**: as Armas ficam balanceadas entre si, mas com papéis diferentes.

### Premissa de Vigor

Considerando 10 de Vigor Máximo:

| Traço de Classe | Custo de Vigor | Ataques por Rodada | Vigor que sobra |
| :-------------- | :------------: | :----------------: | :-------------: |
| Leve            |       2        |         5          |        0        |
| Média           |       3        |         3          |        1        |
| Pesada          |       4        |         2          |        2        |

O Vigor Máximo de 10 só é atingido no Nível 20 (o Vigor inicial é 6 e sobe 1 nos Níveis 5, 10, 15 e 20). Nos Níveis menores, a diferença será compensada por outras mecânicas, como as Habilidades e Ações de combate como o Ataque Forte ou o Ataque Carregado, que valorizam todas as Armas igualmente.

### Identidade dos Traços de Classe

**Leves**

- **Prós**: são capazes de distribuir Ataques Críticos avassaladores e são versáteis por conta do seu baixo custo de Vigor.
- **Contras**: baixo alcance, baixo dano e baixo dano à Postura.

**Médias**

- **Prós**: meio-termo entre os dois tipos de Arma, com alcance médio, dano médio, versatilidade média e dano à Postura médio.
- **Contras**: não são excelentes em nenhum ponto.

**Pesadas**

- **Prós**: maior dano, maior alcance e maior dano à Postura.
- **Contra**: maior custo de Vigor, o que as torna pouco versáteis.

Para isso ser possível, cada Traço de Classe precisa ter o seu próprio sistema de aprimoramento e os seus próprios bônus de Escala. Não é possível manter o sistema balanceado se todas as classes de Arma possuírem os mesmos bônus e aprimoramentos.

### Restrições

Supondo que todas as Armas causem dano aos PVs e à Postura, o balanceamento deve respeitar as regras a seguir:

- **Dano por Vigor e dano à Postura por Vigor**: Leve < Média < Pesada.
- **Dano aos PVs por Ataque e dano à Postura por Ataque**: Leve < Média < Pesada.
- **Multiplicador de dano no Ataque Crítico**: um número inteiro, com Leve > Média > Pesada.
- **Ataques para zerar a Postura (QAP)**, dada uma Postura Máxima P: Leve > Média > Pesada.
- **Ataques para zerar os PVs (QAPVM)**, dados PVs Máximos PVM: Leve > Média > Pesada.

### Método

Não se fixam números brutos de dano aos PVs nem de dano à Postura. Trabalha-se com multiplicadores (vetores), pois assim é mais fácil atualizar todo o balanceamento caso o dano seja aumentado ou diminuído.

## Vetores por Traço de Classe

|Característica|Leve|Média|Pesada|
|:--|:-:|:-:|:-:|
|**Custo de Vigor**|2|3|4|
|**Dano** (vetor)|2|4|7|
|**Dano à Postura** (vetor)|1|2|3|
|**Multiplicador de dano no Ataque Crítico**|×9|×4|×2|
|**Dano por Vigor**|1,00|1,33|1,75|
|**Postura por Vigor**|0,50|0,67|0,75|
|**Dano do Ataque Crítico**|18|16|14|

- Dano por Vigor = vetor de dano ÷ Custo de Vigor.
- Postura por Vigor = vetor de dano à Postura ÷ Custo de Vigor.
- Dano do Ataque Crítico = vetor de dano × multiplicador de dano no Ataque Crítico.

## Progressão da Arma

A tabela a seguir mostra o NV esperado da Arma para cada faixa de Níveis do personagem e a Escala máxima permitida em cada NV da Arma. Ao subir o NV da Arma, sobe a qualidade das Escalas possíveis nela.

A última coluna é o valor de Atributo considerado nos cálculos deste arquivo, que é o teto do Limite de Atributo da faixa (Atributos ímpares usam o par imediatamente inferior).

|NV da Arma|Nível do personagem|Escala máxima|Atributo considerado|
|---|---|---|---|
|1|1–2|D|4|
|2|3–4|D|4|
|3|5–6|D|6|
|4|7–8|C|6|
|5|9–10|C|8|
|6|11–12|C|8|
|7|13–14|B|10|
|8|15–16|B|10|
|9|17–18|A|10|
|10|19–20|S|10|

## Dano das Armas

### Composição do dano

**Dano do Ataque = dano base + bônus de melhoria + bônus de Escala**

O dano base é o dano da Arma no NV 1. O bônus de melhoria começa no NV 2 da Arma.

### Dano base

No NV 1, as Armas causam entre 1 e 5 vezes o vetor de dano. Para obter faixas melhores, foram escolhidas as faixas da última coluna:

|Traço de Classe|Vetor de dano|Faixa bruta (1 a 5 vezes o vetor)|Faixa escolhida|
|:--|:-:|:-:|:-:|
|Leve|2|2 a 10|5 a 10|
|Média|4|4 a 20|10 a 20|
|Pesada|7|7 a 35|17 a 35|

### Combinações de dados por média

Médias dos dados principais:

- 1d4 = 2,5
- 1d6 = 3,5
- 1d8 = 4,5
- 1d10 = 5,5
- 1d12 = 6,5

Legenda da coluna Status: V indica uma combinação aceita, e F indica uma combinação descartada. Uma combinação é descartada se tiver mais de 4 dados (Leve e Média), ou 5 dados (Pesada).

#### Leve (média entre 5 e 10)

|Dado|Média|Status|
|:--|:-:|:-:|
|2d4|5|V|
|1d10|5,5|V|
|1d12|6,5|V|
|2d6|7|V|
|3d4|7,5|V|
|2d8|9|V|
|4d4|10|V|

#### Média (média entre 10 e 20)

|Dado|Média|Status|
|:--|:-:|:-:|
|4d4|10|V|
|3d6|10,5|V|
|2d10|11|V|
|2d12|13|V|
|3d8|13,5|V|
|4d6|14|V|
|3d10|16,5|V|
|4d8|18|V|
|3d12|19,5|V|
|5d4|12,5|F|
|6d4|15|F|
|5d6|17,5|F|
|7d4|17,5|F|
|8d4|20|F|

#### Pesada (média entre 17 e 35)

|Dado|Média|Status|
|:--|:-:|:-:|
|5d6|17,5|V|
|4d8|18|V|
|3d12|19,5|V|
|4d10|22|V|
|5d8|22,5|V|
|4d12|26|V|
|5d10|27,5|V|
|5d12|32,5|V|
|7d4|17,5|F|
|8d4|20|F|
|6d6|21|F|
|9d4|22,5|F|
|7d6|24,5|F|
|10d4|25|F|
|6d8|27|F|
|11d4|27,5|F|
|8d6|28|F|
|12d4|30|F|
|7d8|31,5|F|
|9d6|31,5|F|
|13d4|32,5|F|
|6d10|33|F|
|10d6|35|F|
|14d4|35|F|

### Bônus de melhoria

O bônus de melhoria acumulado de uma Arma é o vetor de dano (2 : 4 : 7) multiplicado por uma unidade de dados, que depende do NV da Arma. A unidade usada é esta:

| NV da Arma | 2   | 3   | 4   | 5    | 6    | 7   | 8   | 9    | 10   |
| ---------- | --- | --- | --- | ---- | ---- | --- | --- | ---- | ---- |
| Unidade    | 1d4 | 1d6 | 1d8 | 1d10 | 1d12 | 2d6 | 2d8 | 2d10 | 2d12 |

Como a proporção 2 : 4 : 7 vale em toda linha, o vetor é preservado, a quantidade de dados nunca diminui e a média sobe a cada Nível. O NV 1 não tem bônus, apenas o dano base da Arma.

Na coluna "Dados + média", o jogador rola até 3 dados e o restante vira valor fixo, arredondado para cima. Quando o Bônus já tem 3 dados ou menos, essa coluna repete a rolagem. A coluna "Só média" arredonda o total para cima.

#### Armas Leves

| Nível | Só dados | Dados + média | Só média |
| ----- | -------- | ------------- | -------- |
| 2     | 2d4      | 2d4           | 5        |
| 3     | 2d6      | 2d6           | 7        |
| 4     | 2d8      | 2d8           | 9        |
| 5     | 2d10     | 2d10          | 11       |
| 6     | 2d12     | 2d12          | 13       |
| 7     | 4d6      | 3d6 + 4       | 14       |
| 8     | 4d8      | 3d8 + 5       | 18       |
| 9     | 4d10     | 3d10 + 6      | 22       |
| 10    | 4d12     | 3d12 + 7      | 26       |

#### Armas Médias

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

#### Armas Pesadas

| Nível | Só dados | Dados + média | Só média |
| ----- | -------- | ------------- | -------- |
| 2     | 7d4      | 3d4 + 10      | 18       |
| 3     | 7d6      | 3d6 + 14      | 25       |
| 4     | 7d8      | 3d8 + 18      | 32       |
| 5     | 7d10     | 3d10 + 22     | 39       |
| 6     | 7d12     | 3d12 + 26     | 46       |
| 7     | 14d6     | 3d6 + 39      | 49       |
| 8     | 14d8     | 3d8 + 50      | 63       |
| 9     | 14d10    | 3d10 + 61     | 77       |
| 10    | 14d12    | 3d12 + 72     | 91       |

### Bônus de Escala

Cada Escala de uma Arma é composta por um grau (E a S) ligado a um Atributo. O bônus de cada Atributo da Escala é calculado separadamente, e os resultados são somados. Todos os bônus são inteiros, fixos e não cumulativos: use apenas o valor correspondente ao Atributo e ao grau atuais da Escala.

- Valores ímpares do Atributo usam o par imediatamente inferior (por exemplo, Atributo 7 usa a coluna 6, e Atributo 19 usa a coluna 18).
- Atributos com valor menor que 2 não concedem bônus. Valores negativos não subtraem dano.
- A progressão não tem limite máximo de Atributo. As tabelas abaixo vão até 20 apenas para facilitar a consulta. Acima disso, continue usando a fórmula.
- O bônus de cada classe de Arma segue exatamente o vetor de dano 2 : 4 : 7.
- Cada avanço de dois pontos no Atributo aumenta o bônus em +2 na Leve, +4 na Média e +7 na Pesada, em qualquer grau de Escala.
- Cada avanço de uma letra na Escala aumenta o bônus em +2 na Leve, +4 na Média e +7 na Pesada, para qualquer Atributo igual ou superior a 2.

**Fórmula**

Para Atributo menor que 2:

$$U = 0$$

Para Atributo igual ou superior a 2:

$$U = \left\lfloor\frac{A}{2}\right\rfloor + G - 1$$

O bônus é calculado por classe de Arma:

- **Leve**: bônus = $2U$
- **Média**: bônus = $4U$
- **Pesada**: bônus = $7U$

Sendo:

- **A**: valor atual do Atributo;
- **G**: grau numérico da Escala (E = 1, D = 2, C = 3, B = 4, A = 5, S = 6);
- **U**: unidades de Escala.

O valor de $\left\lfloor A/2 \right\rfloor$ faz com que Atributos ímpares usem o par imediatamente inferior. O cálculo é feito para cada Atributo da Arma separadamente, e depois os bônus são somados. Por exemplo, uma Arma Média com duas Escalas S, ligadas a dois Atributos de valor 10, recebe +40 de cada Escala, totalizando +80.

No NV 10 da Arma, uma Escala S em dois Atributos com valor 10 concede +80 de dano em uma Arma Média (+40 na Leve e +140 na Pesada).

#### Armas Leves

|Escala|Atr. 2|Atr. 4|Atr. 6|Atr. 8|Atr. 10|Atr. 12|Atr. 14|Atr. 16|Atr. 18|Atr. 20|
|---|---|---|---|---|---|---|---|---|---|---|
|E|2|4|6|8|10|12|14|16|18|20|
|D|4|6|8|10|12|14|16|18|20|22|
|C|6|8|10|12|14|16|18|20|22|24|
|B|8|10|12|14|16|18|20|22|24|26|
|A|10|12|14|16|18|20|22|24|26|28|
|S|12|14|16|18|20|22|24|26|28|30|

#### Armas Médias

|Escala|Atr. 2|Atr. 4|Atr. 6|Atr. 8|Atr. 10|Atr. 12|Atr. 14|Atr. 16|Atr. 18|Atr. 20|
|---|---|---|---|---|---|---|---|---|---|---|
|E|4|8|12|16|20|24|28|32|36|40|
|D|8|12|16|20|24|28|32|36|40|44|
|C|12|16|20|24|28|32|36|40|44|48|
|B|16|20|24|28|32|36|40|44|48|52|
|A|20|24|28|32|36|40|44|48|52|56|
|S|24|28|32|36|40|44|48|52|56|60|

#### Armas Pesadas

|Escala|Atr. 2|Atr. 4|Atr. 6|Atr. 8|Atr. 10|Atr. 12|Atr. 14|Atr. 16|Atr. 18|Atr. 20|
|---|---|---|---|---|---|---|---|---|---|---|
|E|7|14|21|28|35|42|49|56|63|70|
|D|14|21|28|35|42|49|56|63|70|77|
|C|21|28|35|42|49|56|63|70|77|84|
|B|28|35|42|49|56|63|70|77|84|91|
|A|35|42|49|56|63|70|77|84|91|98|
|S|42|49|56|63|70|77|84|91|98|105|

### Dano médio da Arma Média por NV

Composição do dano médio de uma Arma Média, com dano base médio 15 (faixa 10–20), o Bônus de Melhoria da coluna "Só média" e duas Escalas no teto de cada NV (Escala máxima e Atributo considerado, conforme a tabela de Progressão da Arma).

|NV da Arma|Dano base|Bônus de Melhoria|Bônus de Escala (2 Escalas)|Dano médio|
|---|---|---|---|---|
|1|15|0|24|39|
|2|15|10|24|49|
|3|15|14|32|61|
|4|15|18|40|73|
|5|15|22|48|85|
|6|15|26|48|89|
|7|15|28|64|107|
|8|15|36|64|115|
|9|15|44|72|131|
|10|15|52|80|147|

## Dano à Postura das Armas

Evoluir o NV de uma Arma também aumenta o dano à Postura que ela causa. O vetor de Postura é 1 : 2 : 3, e a unidade começa em 4 e sobe 2 a cada degrau de evolução:

**Dano à Postura = unidade × vetor de dano à Postura**

|NV da Arma|Unidade|Leve|Média|Pesada|Média por Rodada (3 Ataques)|
|---|---|---|---|---|---|
|1–2|4|4|8|12|24|
|3–4|6|6|12|18|36|
|5–6|8|8|16|24|48|
|7–9|10|10|20|30|60|
|10|12|12|24|36|72|

A coluna "Média por Rodada" é o dano à Postura de uma Arma Média em 3 Ataques.

A cada degrau de evolução, o dano à Postura sobe metade do dano base à Postura de cada classe. Com a unidade 4, isso resulta em +2 na Leve, +4 na Média e +6 na Pesada.

## Armaduras

### Escalas das Armaduras

A fórmula de unidades é a mesma das Armas (U = ⌊A/2⌋ + G − 1). Cada unidade de Escala concede **5 de Postura**, e Atributo menor que 2 não concede nada.

|Escala|Atr. 2|Atr. 4|Atr. 6|Atr. 8|Atr. 10|Atr. 12|Atr. 14|Atr. 16|Atr. 18|Atr. 20|
|---|---|---|---|---|---|---|---|---|---|---|
|E|5|10|15|20|25|30|35|40|45|50|
|D|10|15|20|25|30|35|40|45|50|55|
|C|15|20|25|30|35|40|45|50|55|60|
|B|20|25|30|35|40|45|50|55|60|65|
|A|25|30|35|40|45|50|55|60|65|70|
|S|30|35|40|45|50|55|60|65|70|75|

As Armaduras usam a mesma progressão de Escala máxima das Armas (tabela de Progressão da Arma). Para o jogador em progressão esperada, com duas Escalas e Atributo no teto da faixa de Níveis, a Postura Total (40 + bônus) fica assim:

|NV da Armadura|Escala máxima|U por Escala|Postura Total|Postura Total ÷ dano à Postura por Rodada da Média|
|---|---|---|---|---|
|1|D|3|70|2,9|
|2|D|3|70|2,9|
|3|D|4|80|2,2|
|4|C|5|90|2,5|
|5|C|6|100|2,1|
|6|C|6|100|2,1|
|7|B|8|120|2,0|
|8|B|8|120|2,0|
|9|A|9|130|2,2|
|10|S|10|140|1,9|

### Defesa por NV da Armadura

A Defesa foi calibrada em 40% do dano médio de uma Arma Média no mesmo NV, usando a progressão de Escalas anterior (E, E, D, D, C, C, B, B, A, S). Com a progressão atual (tabela "Dano médio da Arma Média por NV"), os NVs 1, 2 e 4 passam a ter menos mitigação. No NV 1, isso é intencional: aumentar um pouco o dano em relação à mitigação força os jogadores a aprenderem a usar a Guarda. O NV 10 bate com o exemplo da calibragem de PVs (147 × 0,4 ≈ 59).

|NV da Armadura|Dano médio da Arma Média|Defesa (Física e Mágica)|Mitigação|
|---|---|---|---|
|1|39|12|31%|
|2|49|16|33%|
|3|61|24|39%|
|4|73|26|36%|
|5|85|34|40%|
|6|89|36|40%|
|7|107|43|40%|
|8|115|46|40%|
|9|131|52|40%|
|10|147|59|40%|

No NV 1, a Defesa das Armaduras aumentará conforme o Peso delas. O valor do NV 1 será sempre par para facilitar as contas. Os valores serão 4, 6, 8, 10, 12, 14 e 16.

## Calibragem de PVs

Uma Espada Longa (Média) com duas Escalas S, ligadas a dois Atributos de valor 10, no NV 10 fica com:

**Dano = 10 a 20 + 52 + 80 = 142 a 152**

Considerando 147 de dano por Ataque e 40% de mitigação com as Defesas, o dano efetivo é 147 × 0,6 = 88,2 por Ataque.

Para aguentar 4 Rodadas com 3 Ataques por Rodada (12 Ataques), os PVs precisam ser próximos de 1.060. Dividindo por 20 Níveis, são 53 PVs por Nível: 35 gratuitos (Capítulo 2.1) mais 18 comprados com Pontos de Evolução.

## Aprimoramento

### Aprimorar Armas

Aprimorar uma Arma aumenta o dano dela por meio do Bônus de Melhoria e torna possíveis Escalas mais poderosas. Cada aprimoramento leva 8 horas, independentemente do NV da Arma, e exige Materiais. Há cinco tipos de Materiais para aprimorar Armas:

- **Fragmentos Brutos**: utilizados para aprimorar Armas para os NV 2 e 3. Encontrados em minas, cavernas e Criaturas comuns.
- **Fragmentos Refinados**: utilizados para aprimorar Armas para os NV 4 e 5. Encontrados em masmorras e Criaturas mais perigosas.
- **Núcleos Minerais**: utilizados para aprimorar Armas para os NV 6 e 7. Obtidos em regiões perigosas e de inimigos poderosos.
- **Núcleos Ancestrais**: utilizados para aprimorar Armas para os NV 8 e 9. Encontrados em locais antigos, chefes e Tesouros excepcionais.
- **Pedras Primordiais**: utilizadas para aprimorar Armas para o NV 10. Extremamente raras, associadas a Criaturas lendárias e acontecimentos extraordinários.

É possível que comerciantes também vendam esses itens.

|Item|Preço por unidade|
|---|---|
|Fragmentos Brutos|25 PO|
|Fragmentos Refinados|75 PO|
|Núcleos Minerais|150 PO|
|Núcleos Ancestrais|250 PO|
|Pedras Primordiais|1.000 PO|

O aprimoramento tem três Princípios:

1. **Progressão esperada, não obrigatória**: o jogador pode aprimorar a Arma antes ou depois do Nível recomendado (veja a tabela de Progressão da Arma).
2. **Materiais como incentivo à exploração**: encontrar Materiais deve ser uma recompensa interessante por explorar masmorras, derrotar Criaturas e realizar missões.
3. **Aprimoramento previsível**: o jogador precisa saber quais Materiais está procurando e quanto falta para o próximo Nível.

A tabela a seguir mostra a quantidade de Materiais necessários para cada aprimoramento e o preço que um ferreiro normalmente cobra:

|Aprimoramento|Material|Quantidade|Preço cobrado pelo ferreiro|Custo total comprando os Materiais|Custo acumulado|
|---|---|---|---|---|---|
|NV 1 → 2|Fragmento Bruto|2|25 PO|75 PO|75 PO|
|NV 2 → 3|Fragmento Bruto|3|25 PO|100 PO|175 PO|
|NV 3 → 4|Fragmento Refinado|2|75 PO|225 PO|400 PO|
|NV 4 → 5|Fragmento Refinado|3|75 PO|300 PO|700 PO|
|NV 5 → 6|Núcleo Mineral|2|150 PO|450 PO|1.150 PO|
|NV 6 → 7|Núcleo Mineral|3|150 PO|600 PO|1.750 PO|
|NV 7 → 8|Núcleo Ancestral|2|250 PO|750 PO|2.500 PO|
|NV 8 → 9|Núcleo Ancestral|3|250 PO|1.000 PO|3.500 PO|
|NV 9 → 10|Pedra Primordial|1|500 PO|1.500 PO|5.000 PO|

O ferreiro cobra apenas pela mão de obra, e os Materiais são levados pelo jogador. Comprando os Materiais, o custo total é a soma dos Materiais com o ferreiro. O custo acumulado é o valor a somar ao preço de uma Arma de NV 1 para obter o preço da mesma Arma no NV indicado.

### Aprimorar Escalas

Aprimorar uma Escala, adicionar uma nova ou trocar o Atributo de uma exige Materiais e tempo. Esses Materiais são chamados de Pedras de Afinidade: minerais que alteram a maneira como um item se comporta de acordo com o usuário, de forma mais ou menos poderosa dependendo do mineral. Há cinco tipos:

- **Fragmentos de Afinidade**: Materiais relativamente comuns, utilizados para despertar o potencial inicial das Escalas.
- **Cristais de Afinidade**: Materiais encontrados em regiões perigosas e masmorras.
- **Núcleos de Afinidade**: Materiais raros, associados a Criaturas poderosas.
- **Essências de Afinidade**: Materiais muito raros, encontrados como Tesouros excepcionais.
- **Relíquias de Afinidade**: Materiais lendários, reservados às últimas etapas de desenvolvimento.

É possível que comerciantes também vendam as Pedras de Afinidade.

|Atividade|Tempo necessário|Materiais necessários|Preço cobrado pelo ferreiro|
|---|---|---|---|
|Aprimorar uma Escala existente para a próxima letra|8 h|Depende da letra da Escala|Depende da letra da Escala|
|Adicionar uma Escala nova (máximo de 2)|8 h|1x Fragmento de Afinidade|150 PO|
|Trocar o Atributo associado a uma Escala por outro|4 h|1x Fragmento de Afinidade|100 PO|

|Item|Preço por unidade|
|---|---|
|Fragmentos de Afinidade|350 PO|
|Cristais de Afinidade|750 PO|
|Núcleos de Afinidade|1.750 PO|
|Essências de Afinidade|3.500 PO|
|Relíquias de Afinidade|7.500 PO|

|Aprimoramento da Escala|Material|Quantidade necessária|Preço cobrado pelo ferreiro|Custo total comprando os Materiais|Custo acumulado|
|---|---|---|---|---|---|
|Escala E → D|Fragmento de Afinidade|1|150 PO|500 PO|500 PO|
|Escala D → C|Cristal de Afinidade|1|250 PO|1.000 PO|1.500 PO|
|Escala C → B|Núcleo de Afinidade|1|750 PO|2.500 PO|4.000 PO|
|Escala B → A|Essência de Afinidade|1|1.500 PO|5.000 PO|9.000 PO|
|Escala A → S|Relíquia de Afinidade|1|2.500 PO|10.000 PO|19.000 PO|

### Aprimorar Armaduras

Aprimorar o Nível de uma Armadura funciona exatamente como aprimorar uma Arma (veja Aprimorar Armas): os mesmos Materiais, nas mesmas quantidades, o mesmo preço do ferreiro, as mesmas 8 horas por aprimoramento e a mesma progressão esperada por Nível do personagem. O custo acumulado também é o mesmo: 5.000 PO do NV 1 ao NV 10. Esse valor é somado ao preço de uma Armadura de NV 1 para obter o preço da mesma Armadura no NV indicado. Assim como na Arma, esses preços indicam raridade e esforço. Aprimorar o Nível de uma Armadura aumenta a sua Defesa Física e Mágica.

Aprimorar as Escalas também funciona da mesma forma: custa o mesmo em moedas, assim como em tempo e Materiais, que nas Armas (veja Aprimorar Escalas).

## Runas Mágicas

Runas são o que torna um Item Mágico. Todo Item Mágico é, no fim, um item com Runas: um efeito mágico transcrito nele por um ferreiro mágico. Esta seção define apenas os limites e os preços. A lista de efeitos disponíveis fica no Capítulo 4.8 – Itens Mágicos.

### Limite de Runas

A quantidade de Runas que um item aceita depende do tipo dele.

**Armas, Armaduras e Escudos**: o limite depende do Nível do item, conforme a tabela a seguir.

|NV do item|Limite de Runas|
|---|---|
|1|1|
|2–3|2|
|4–5|3|
|6–8|4|
|9–10|5|

**Outros itens**: aceitam apenas 1 Runa. O Mestre decide quando conceder esses itens e quais são.

O limite restringe a quantidade de Runas, e não a raridade. Qualquer item que aceite uma Runa pode recebê-la em qualquer raridade, desde que o jogador consiga pagar. Assim, uma Arma NV 5 pode receber uma Runa Lendária.

### Raridades e preços

Toda Runa possui uma de cinco raridades, e o preço cresce de acordo com ela e reflete o poder da Runa.

- **Runa Comum**: um item simples, encontrado com facilidade em lojas comuns.
- **Runa Incomum**: um pouco mais difícil de encontrar do que a Comum, com um efeito mais interessante e um preço de acordo.
- **Runa Rara**: um item raro, mas não absurdamente caro, acessível a quem já está bem avançado na Campanha.
- **Runa Mítica**: bem mais poderosa que a Rara, com um preço que reflete isso.
- **Runa Lendária**: extremamente rara, com um preço enorme.

O custo total de uma Runa é o preço da própria Runa somado ao da transcrição (veja Ferreiro mágico e transcrição).

|Raridade|Preço da Runa|Transcrição|Custo total|
|---|---|---|---|
|Comum|10 PO|300 PO|310 PO|
|Incomum|100 PO|300 PO|400 PO|
|Rara|1.500 PO|500 PO|2.000 PO|
|Mítica|8.000 PO|3.000 PO|11.000 PO|
|Lendária|30.000 PO|5.000 PO|35.000 PO|

Como referência, o custo total das raridades Rara, Mítica e Lendária supera o preço de comprar uma Arma ou Armadura já com uma Escala de força equivalente (veja Aprimorar Escalas): a Rara supera a Escala C (1.500 PO), a Mítica supera a Escala A (9.000 PO) e a Lendária supera a Escala S (19.000 PO). Essa comparação não se aplica à Comum e à Incomum: o custo total delas (310 PO e 400 PO) fica abaixo dos 500 PO da Escala de referência.

### Ferreiro mágico e transcrição

Apenas um ferreiro mágico pode transcrever Runas. Ele é um mago especializado em ferraria, capaz de extrair o poder mágico de uma Runa e colocá-lo em um item. O jogador diz qual efeito deseja, dentre os efeitos da lista do Capítulo 4.8 – Itens Mágicos, e o ferreiro mágico o transcreve no item. A Runa é consumida na transcrição.

A transcrição leva 1 hora, qualquer que seja a Runa, e é muito custosa para a mente do ferreiro mágico. Por isso, e pelo conhecimento necessário para realizá-la, o preço cobrado é bem superior ao de aprimorar uma Arma comum: é sempre o dobro da mão de obra que um ferreiro comum cobra para aprimorar (ou adicionar) a Escala de referência da raridade (veja Aprimorar Escalas).

|Raridade|Escala de referência|Ferreiro comum|Transcrição|
|---|---|---|---|
|Comum|E (adicionar Escala nova)|150 PO|300 PO|
|Incomum|D (E → D)|150 PO|300 PO|
|Rara|C (D → C)|250 PO|500 PO|
|Mítica|A (B → A)|1.500 PO|3.000 PO|
|Lendária|S (A → S)|2.500 PO|5.000 PO|

Assim como nos demais serviços de ferreiro, o jogador leva a Runa, e o ferreiro mágico cobra apenas pela transcrição. Quem não tiver a Runa pode comprá-la pelo preço da tabela de Raridades e preços, caso algum comerciante a venda.

### Transbordar

Ao receber 5 Runas, no caso de Armas, Armaduras e Escudos, ou 1 Runa, no caso dos demais itens, o item fica Transbordando e não pode receber mais Runas, pois o seu poder mágico já é grande demais.

Transbordar não substitui o limite por Nível (veja Limite de Runas). Uma Arma NV 5 com 3 Runas atingiu o limite dela, mas não está Transbordando e pode receber mais Runas ao ser aprimorada.

### Remover Runas

Um ferreiro mágico também pode remover uma Runa de um item. A remoção custa metade do preço da transcrição da raridade da Runa, e a Runa removida é perdida para sempre, não podendo ser reaproveitada em outro item. Ao remover uma Runa, um item Transbordando deixa de estar Transbordando.

|Raridade|Preço da remoção|
|---|---|
|Comum|150 PO|
|Incomum|150 PO|
|Rara|250 PO|
|Mítica|1.500 PO|
|Lendária|2.500 PO|

## Seção de testes

Esta seção reúne regras ainda em teste, que podem mudar ou ser removidas.

### Aprimorar Escudos

Aprimorar um Escudo leva as mesmas 8 horas, usa os mesmos Materiais de Aprimorar Armas e segue a mesma progressão esperada por Nível do personagem. O custo, porém, é metade do de uma Armadura: 2.500 PO do NV 1 ao NV 10, contra 5.000 PO. Cada aprimoramento pede apenas 1 Material, e o ferreiro cobra uma parcela menor do total do que nas Armas e Armaduras.

|Aprimoramento|Material|Quantidade|Preço cobrado pelo ferreiro|Custo total comprando os Materiais|Custo acumulado|
|---|---|---|---|---|---|
|NV 1 → 2|Fragmento Bruto|1|5 PO|30 PO|30 PO|
|NV 2 → 3|Fragmento Bruto|1|5 PO|30 PO|60 PO|
|NV 3 → 4|Fragmento Refinado|1|25 PO|100 PO|160 PO|
|NV 4 → 5|Fragmento Refinado|1|25 PO|100 PO|260 PO|
|NV 5 → 6|Núcleo Mineral|1|50 PO|200 PO|460 PO|
|NV 6 → 7|Núcleo Mineral|1|50 PO|200 PO|660 PO|
|NV 7 → 8|Núcleo Ancestral|1|70 PO|320 PO|980 PO|
|NV 8 → 9|Núcleo Ancestral|1|70 PO|320 PO|1.300 PO|
|NV 9 → 10|Pedra Primordial|1|200 PO|1.200 PO|2.500 PO|
