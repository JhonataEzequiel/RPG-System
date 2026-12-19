## Problema e objetivo

### Problema

O maior problema a ser resolvido no sistema é como balancear a existência de Armas com custos de Vigor diferentes.

Os Traços de Classe são Leve, Média e Pesada. Cada um gasta, respectivamente, 2, 3 e 4 de Vigor para Atacar.

**Objetivo**: as Armas ficam balanceadas entre si, mas com papéis diferentes.

### Premissa de Vigor

Considerando 10 de Vigor Máximo:

|Traço de Classe|Custo de Vigor|Ataques por Rodada|Vigor que sobra|
|:--|:-:|:-:|:-:|
|Leve|2|5|0|
|Média|3|3|1|
|Pesada|4|2|2|

O Vigor Máximo de 10 só é atingido no Nível 20 (o Vigor inicial é 6 e sobe 1 nos Níveis 5, 10, 15 e 20). Nos Níveis menores, a diferença será compensada por outras mecânicas, como as Técnicas, que valorizam todas as Armas igualmente.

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

Para isso ser possível, cada Traço de Classe precisa ter o seu próprio sistema de Aprimoramento e os seus próprios bônus de Escala. Não é possível manter o sistema balanceado se todas as classes de Arma possuírem os mesmos bônus e Aprimoramentos.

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

**Dano do Ataque = dano base + Bônus de Melhoria + Bônus de Escala**

O dano base é o dano da Arma no NV 1. O Bônus de Melhoria começa no NV 2 da Arma.

### Dano base

No NV 1, as Armas causam entre 1 e 5 vezes o vetor de dano. Escolhendo uma faixa melhor, ficam as faixas da última coluna:

|Traço de Classe|Vetor de dano|Faixa bruta (1 a 5 vezes o vetor)|Faixa escolhida|
|:--|:-:|:-:|:-:|
|Leve|2|2 a 10|5 a 10|
|Média|4|4 a 20|10 a 20|
|Pesada|7|7 a 35|17 a 35|

A faixa escolhida equivale a 2,5 a 5 vezes o vetor. Na Pesada, o limite inferior de 17,5 é arredondado para baixo.

### Combinações de dados por média

Médias dos dados principais:

- 1d4 = 2,5
- 1d6 = 3,5
- 1d8 = 4,5
- 1d10 = 5,5
- 1d12 = 6,5

Legenda da coluna Status: V indica uma combinação aceita, e F indica uma combinação descartada.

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

### Bônus de Melhoria

O Bônus de Melhoria acumulado de uma Arma é o vetor de dano (2 : 4 : 7) multiplicado por uma unidade de dados, que depende do NV da Arma. A unidade usada é esta:

|NV da Arma|2|3|4|5|6|7|8|9|10|
|---|---|---|---|---|---|---|---|---|---|
|Unidade|1d4|1d6|1d8|1d10|1d12|2d6|2d8|2d10|2d12|

Como a proporção 2 : 4 : 7 vale em toda linha, o vetor é preservado, a quantidade de dados nunca diminui e a média sobe a cada Nível. O NV 1 não tem Bônus, apenas o dano base da Arma.

Na coluna "Dados + média", o jogador rola até 3 dados e o restante vira valor fixo, arredondado para cima. Quando o Bônus já tem 3 dados ou menos, essa coluna repete a rolagem. A coluna "Só média" arredonda o total para cima.

#### Armas Leves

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

O valor de $\left\lfloor A/2 \right\rfloor$ faz com que Atributos ímpares usem o par imediatamente inferior. O cálculo é feito para cada Atributo da Arma separadamente, e depois os bônus são somados. Por exemplo, uma Arma Média SS com dois Atributos 10 recebe +40 de cada Escala, totalizando +80.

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

Composição do dano médio de uma Arma Média, com dano base médio 15 (faixa 10–20), o Bônus de Melhoria da coluna "Só média" e duas Escalas no teto de cada NV (Escala máxima e Atributo considerados na tabela de Progressão da Arma).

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

Em dano novo à Postura, cada degrau soma metade do dano base à Postura de cada classe. Com a unidade 4, isso resulta em +2 na Leve, +4 na Média e +6 na Pesada.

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

Uma Espada Longa (Média) com Escala SS no NV 10 fica com:

**Dano = 10 a 20 + 52 + 80 = 142 a 152**

Considerando 147 de dano por Ataque e 40% de mitigação com as Defesas, o dano efetivo é 147 × 0,6 = 88,2 por Ataque.

Para aguentar 4 Rodadas com 3 Ataques por Rodada (12 Ataques), os PVs precisam ser próximos de 1.060. Dividindo por 20 Níveis, são 53 PVs por Nível.

## Pontos a conferir

Estes pontos foram levantados durante a organização do arquivo. Podem ser apagados depois de resolvidos.

1. **PVs gratuitos por Nível**: o Capítulo 2 diz que o personagem "começa com" 35 PVs Máximos e 5 PMs Máximos gratuitos, e o Capítulo 2.1 não repete isso. O texto atual se lê como um valor único do NV 1. Se a intenção é 35 PVs por Nível (e talvez 5 PMs por Nível), as duas regras precisam dizer isso. Com 35 PVs gratuitos por Nível mais 18 comprados, a meta de 53 PVs por Nível (cerca de 1.060 no NV 20) cabe nas regras.
2. **Mitigação nos NVs 2 e 4**: a nova tabela de Escala máxima reduziu a mitigação nos NVs 1, 2 e 4 (31%, 33% e 36%, contra cerca de 40% nos demais). No NV 1, isso é intencional. Se não for para os NVs 2 e 4, a Defesa a 40% seria 20 e 29, em vez de 16 e 26.
3. **Status V/F nas combinações de dados**: assumi que V é "aceita" e F é "descartada". Os descartes parecem seguir um limite de quantidade de dados (até 4 dados na Leve e na Média, e até 5 na Pesada). Confirme se esse é o critério.
4. **Armaduras**: a Defesa Física e a Defesa Mágica são iguais nesta tabela, mas na Lista de Armaduras do Capítulo 4.2 elas são diferentes. Os valores do NV 1 desta nota (4 a 16, de 2 em 2) também não batem com a Defesa Física atual da lista (3 a 15). A Postura Total da tabela de Escalas das Armaduras também não inclui a Postura adicional da própria Armadura (5 a 10).
5. **Arredondamento**: a tabela de Defesa foi arredondada para o inteiro mais próximo (por exemplo, 35,6 virou 36), mas a regra geral do sistema é arredondar para baixo.
6. **Notação das Escalas**: a fórmula destas notas (U = ⌊A/2⌋ + G − 1, com E = 1) equivale à do Capítulo 4.1 (Degraus = ⌊A/2⌋ + letra, com E = 0). Vale manter apenas uma.