Este documento continua o rascunho de Balanceamento. Ele transforma os valores âncora do NV 20 em uma curva completa de Níveis, define Níveis fracionários para monstros pequenos e explica como medir o quanto cada efeito (Resistências, CA, controle, Dano Contínuo etc.) muda o Nível de um monstro. Todos os números das tabelas são gerados pelas fórmulas da seção 3, então basta mudar uma premissa e refazer a conta.

## 1. Princípios

- Um monstro de NV X é um desafio mediano para 4 PDJs de NV X. Ele leva 4 Rodadas para cair e drena 20% dos recursos do grupo, que equivalem a 10% dos PVs Máximos do grupo por Rodada.
- O dia padrão tem 4 Encontros medianos, ou seja, 80% dos recursos gastos antes do Descanso Longo. A quantidade de Descansos Curtos continua a critério do Mestre.
- Os valores do rascunho para o NV 20 são âncoras e não mudam: CA 50, BA 42, 193,5 PVs por PDJ, 77,4 de dano líquido por Rodada ao grupo, 111,5 de dano por Ataque de um PDJ e cerca de 3.500 PVs para o monstro.
- A dificuldade de um monstro é o **Poder**: PVs efetivos multiplicados pelo dano líquido esperado por Rodada. O motivo é simples: o dano que o grupo sofre é, grosso modo, (tempo que o monstro leva para morrer) × (dano que ele causa por Rodada). Um monstro com o triplo de PVs e um terço do dano tem o mesmo Poder, e portanto o mesmo NV, que um balanceado.
- A **Ameaça (w)** é a raiz quadrada da razão entre o Poder e o Poder de um monstro de NV 1. Ela é aditiva, e é com ela que se monta um Encontro (seção 6).

## 2. Escala de Nível

Um monstro de NV 1 vale 4 PDJs de NV 1. Os Níveis fracionários são frações dele, e por isso as contas ficam lineares:

|NV|Ameaça (w)|Equivale a|
|---|---|---|
|1/8|0,125|meio PDJ de NV 1|
|1/4|0,25|um PDJ de NV 1|
|1/2|0,5|dois PDJs de NV 1|
|1|1|quatro PDJs de NV 1 (um Encontro mediano)|

Regras dos Níveis fracionários:

- PVs, PMs e dano líquido são multiplicados pela fração. CA, BA, CD e Salvaguardas ficam iguais aos de NV 1, porque a chance de acertar o PDJ não depende do tamanho do monstro. O Mestre pode baixar a CA de criaturas frágeis em até 3 pontos, e isso conta como o ajuste da seção 5.1.
- A Resistência do PDJ não é dividida. Um monstro de NV 1/8 ainda precisa passar pela Resistência de um PDJ de NV 1, então o dano por acerto dele é pequeno mas nunca desprezível (veja a Tabela 2).
- Oito monstros de NV 1/8 somam w = 1, ou seja, um Encontro mediano de NV 1.

## 3. O PDJ de referência

Para ter uma curva em todos os Níveis, usamos um PDJ típico cujos valores no NV 20 batem com o rascunho. Os números são médias suavizadas, sem os degraus dos Níveis em que se ganha 2 PAs.

- **Pontos de Atributo**: PA(N) = 6 + N + ⌊N/5⌋. No NV 20 são 30 PAs, divididos em três partes iguais: Constituição, o Atributo da Arma e o Atributo da Armadura. Cada Atributo vale PA/3, e cada Escala avança PA/6 degraus (os valores pares).
- **Rank médio das Escalas**: r(N) = 1 + 4 × (N − 1)/19, de D (1) a S (5). É o bônus por degrau.
- **PVs**: PV(N) = 8 + c + (N − 1) × (4,5 + c), com c = PA/6 (Dado de Vida Grau 3). No NV 20 dá 193,5.
- **CA**: 10 + BP + PA/4 + Armadura + 0,15 × N, com Armadura = 4 + 3 × (N − 1)/19. É o "típico" do rascunho: 1,5 Escala na Armadura, bônus de +4 a +7 e Habilidades chegando a +3.
- **BA**: BP + PA/3 + N/2 (duas Escalas de Arma e Habilidades chegando a +10 no NV 20).
- **Dano por acerto (H)**: Grau + 3 × r × PA/6 + N. O Grau é a média do "Grau recomendado de Armas por Nível" do rascunho (5 + ⌊N/4⌋), interpolada entre as faixas. O fator 3 é o das duas Armas ao mesmo tempo (75 de BD no NV 20), e o "+N" são as Habilidades (+20 no NV 20).
- **Acertos por Rodada (a)**: a = 1,2 + 0,75 × (N − 1)/19. No NV 1 as Penalidades de Ataque ainda pesam (0,65 + 0,40 + 0,15 = 1,2). No NV 20 elas foram anuladas pelas Habilidades (1,95 acertos, valor do rascunho).
- **Resistência Física típica (R)**: 2 × r × PA/6. No NV 20 dá 50, como no rascunho.
- **Dano líquido que o monstro deve causar ao grupo por Rodada**: 10% × 4 × PV do PDJ.
- **PVs do monstro**: 4 Rodadas × 4 PDJs × dano por Rodada do PDJ (a × H). Isso resolve o "Pendente" do rascunho: a curva dos PVs não é linear, e cresce cerca de 25% por Nível no começo e 9% a 14% por Nível no fim.
- **CA do monstro**: BA típico do PDJ + 8. **BA do monstro**: CA típica do PDJ − 8. Com isso os dois lados acertam 65% das vezes, como no rascunho.
- **CD típica**: 8 + BP + (3 + 0,15 × N). Contra as Salvaguardas médias dos PDJs, isso dá cerca de 55% de falha. **Salvaguarda média do monstro**: BP + PA/6 − 4, que faz as CDs dos PDJs conjuradores falharem também em cerca de 55%.
- **PMs**: um monstro conjurador tem o mesmo PM Máximo que um PDJ do mesmo Nível.

### Tabela 3 - PDJ de referência

|NV|PVs|CA|BA|Dano por acerto (H)|Acertos por Rodada|Dano por Rodada|Resistência Física típica (R)|R de 50% do dano (H/2)|
|---|---|---|---|---|---|---|---|---|
|1|9|19|6|11|1,20|13|2|6|
|2|15|20|8|13|1,24|17|3|7|
|3|20|22|10|16|1,28|21|4|8|
|4|30|24|11|19|1,32|25|5|9|
|5|35|25|14|23|1,36|31|7|11|
|6|45|27|15|27|1,40|37|9|13|
|7|50|28|17|31|1,44|44|11|15|
|8|60|30|19|35|1,48|51|12|17|
|9|70|32|21|39|1,52|59|14|20|
|10|80|33|23|45|1,56|70|17|23|
|11|90|35|25|50|1,59|80|20|25|
|12|100|37|27|55|1,63|91|22|28|
|13|110|38|29|61|1,67|102|25|30|
|14|120|40|30|66|1,71|114|27|33|
|15|130|41|33|74|1,75|130|32|37|
|16|140|43|34|80|1,79|144|35|40|
|17|150|45|36|87|1,83|159|38|43|
|18|170|46|38|94|1,87|175|41|47|
|19|180|48|40|101|1,91|193|45|51|
|20|190|50|42|112|1,95|217|50|56|

A última coluna é uma régua. Uma Resistência que corta mais que isso do dano por acerto passa a dominar o combate.

## 4. Tabelas de monstros por Nível

### Tabela 1 - Estatísticas base

| NV  | BP  | CA  | BA  | PVs   | PMs | CD  | Salvaguarda média |
| --- | --- | --- | --- | ----- | --- | --- | ----------------- |
| 1/8 | 3   | 14  | 11  | 25    | 2   | 14  | 0                 |
| 1/4 | 3   | 14  | 11  | 55    | 3   | 14  | 0                 |
| 1/2 | 3   | 14  | 11  | 110   | 5   | 14  | 0                 |
| 1   | 3   | 14  | 11  | 210   | 9   | 14  | 0                 |
| 2   | 4   | 16  | 12  | 260   | 15  | 15  | 1                 |
| 3   | 5   | 18  | 14  | 330   | 20  | 16  | 3                 |
| 4   | 6   | 19  | 16  | 400   | 30  | 18  | 4                 |
| 5   | 7   | 22  | 17  | 500   | 35  | 19  | 5                 |
| 6   | 8   | 23  | 19  | 590   | 45  | 20  | 6                 |
| 7   | 9   | 25  | 20  | 700   | 50  | 21  | 7                 |
| 8   | 10  | 27  | 22  | 820   | 60  | 22  | 9                 |
| 9   | 11  | 29  | 24  | 950   | 70  | 23  | 10                |
| 10  | 12  | 31  | 25  | 1.130 | 80  | 25  | 11                |
| 11  | 13  | 33  | 27  | 1.280 | 90  | 26  | 12                |
| 12  | 14  | 35  | 29  | 1.450 | 100 | 27  | 13                |
| 13  | 15  | 37  | 30  | 1.630 | 110 | 28  | 15                |
| 14  | 16  | 38  | 32  | 1.820 | 120 | 29  | 16                |
| 15  | 17  | 41  | 33  | 2.080 | 130 | 30  | 17                |
| 16  | 18  | 42  | 35  | 2.300 | 140 | 31  | 18                |
| 17  | 19  | 44  | 37  | 2.540 | 150 | 33  | 19                |
| 18  | 20  | 46  | 38  | 2.800 | 170 | 34  | 21                |
| 19  | 21  | 48  | 40  | 3.090 | 180 | 35  | 22                |
| 20  | 22  | 50  | 42  | 3.480 | 190 | 36  | 23                |

### Tabela 2 - Dano do monstro

Todos os valores são para um monstro sem Resistências e contra um grupo de 4 PDJs típicos do mesmo Nível.

- **Dano líquido do grupo**: o orçamento, 10% de 4 PDJs. É o dano depois de subtrair a Resistência.
- **Bruto, alvo único / área**: as colunas do rascunho (dano líquido + R, e dano líquido + 4R somando os 4 alvos).
- **Dano por acerto**: o dano de cada acerto para entregar o orçamento. Com 1 ataque por Rodada a chance de acerto é 0,65. Com 3 ataques o total esperado é 1,95. Em área, cada alvo leva 1/4 do orçamento, e o fator esperado é 0,775 (Salvaguarda que reduz o dano à metade, 55% de falha).
- **Teto por instância**: 1,5 vezes os PVs do PDJ. Acima disso uma instância se aproxima da Morte Direta (o dobro dos PVs Máximos).

|NV|Dano líquido do grupo|Bruto, alvo único|Bruto, área (soma)|Por acerto, 1 ataque|Por acerto, 3 ataques|Por alvo, em área|Teto por instância|
|---|---|---|---|---|---|---|---|
|1/8|0,5|2,8|9,8|3,0|2,6|2,5|14|
|1/4|0,9|3,2|10,2|3,7|2,8|2,6|14|
|1/2|1,8|4,2|11,2|5,2|3,3|2,9|14|
|1|3,7|6,0|13,0|8,0|4,2|3,5|14|
|2|6,1|9,3|19,0|12,6|6,3|5,2|23|
|3|8,6|12,9|25,7|17,5|8,7|7,0|32|
|4|11,3|16,7|33,0|22,8|11,2|9,1|42|
|5|14,4|21,8|43,9|29,5|14,8|12,0|54|
|6|17,4|26,3|53,0|35,7|17,8|14,5|65|
|7|20,5|31,1|62,8|42,2|21,1|17,2|77|
|8|23,8|36,2|73,3|49,0|24,6|20,0|89|
|9|27,2|41,5|84,5|56,2|28,3|23,1|102|
|10|31,4|48,8|100,9|65,7|33,5|27,5|118|
|11|35,1|54,8|113,8|73,7|37,7|31,0|132|
|12|39,0|61,1|127,4|82,1|42,1|34,7|146|
|13|43,0|67,7|141,7|90,8|46,7|38,6|161|
|14|47,1|74,5|156,7|99,9|51,6|42,6|177|
|15|52,4|84,0|178,7|112,2|58,5|48,5|197|
|16|56,9|91,5|195,5|122,1|63,8|53,0|213|
|17|61,5|99,3|212,9|132,4|69,4|57,7|231|
|18|66,2|107,4|231,0|143,1|75,2|62,6|248|
|19|71,1|115,8|249,9|154,0|81,1|67,6|267|
|20|77,4|127,4|277,4|169,1|89,7|75,0|290|

### Tabela 4 - Poder e Ameaça

O Poder de referência é PVs × dano líquido do grupo. Para achar o NV de um monstro, calcule o Poder dele (seção 5) e procure a faixa de w. A faixa é a distância média em escala logarítmica até os Níveis vizinhos, então o NV é o mais próximo.

|NV|Poder de referência|Ameaça (w)|Faixa de w|
|---|---|---|---|
|1/8|12|0,12|até 0,18|
|1/4|48|0,25|0,18 a 0,35|
|1/2|194|0,50|0,35 a 0,71|
|1|774|1,00|0,71 a 1,20|
|2|1.605|1,44|1,20 a 1,66|
|3|2.822|1,91|1,66 a 2,15|
|4|4.502|2,41|2,15 a 2,71|
|5|7.190|3,05|2,71 a 3,34|
|6|10.345|3,65|3,34 a 3,97|
|7|14.441|4,32|3,97 a 4,66|
|8|19.565|5,03|4,66 a 5,39|
|9|25.875|5,78|5,39 a 6,25|
|10|35.398|6,76|6,25 a 7,18|
|11|45.047|7,63|7,18 a 8,07|
|12|56.502|8,54|8,07 a 9,01|
|13|69.984|9,51|9,01 a 10,00|
|14|85.728|10,52|10,00 a 11,17|
|15|108.910|11,86|11,17 a 12,41|
|16|130.811|13,00|12,41 a 13,58|
|17|155.883|14,19|13,58 a 14,82|
|18|185.331|15,47|14,82 a 16,14|
|19|219.744|16,85|16,14 a 17,72|
|20|269.259|18,65|17,72 a ∞|

## 5. Medindo o Nível de um monstro

O processo tem cinco passos. Ele serve para monstros novos e para conferir os que o Mestre improvisou.

1. Escolha um NV de partida. Use as Tabelas 1 a 3 desse Nível como régua.
2. Calcule os **PVs efetivos (PVe)**: os PVs do monstro multiplicados pelo que a defesa dele vale (seção 5.1).
3. Calcule o **Dano Líquido Esperado por Rodada (DLE)** (seção 5.2).
4. Poder = PVe × DLE × ajustes de controle e de efeitos qualitativos (seção 5.3).
5. Veja em qual faixa da Tabela 4 o Poder cai. Se o NV encontrado for diferente do de partida, refaça a conta com ele, porque a régua muda com o Nível. Se a conta oscilar entre dois Níveis, o monstro vale o meio-termo. Arredonde para cima.

### 5.1 PVs efetivos

**CA fora do padrão.** Cada ponto de CA acima da tabela tira 5 pontos percentuais da chance de acerto do PDJ. O multiplicador é 0,65 dividido pela nova chance de acerto, limitada entre 5% e 95%.

|CA − CA da tabela|Multiplicador de PVe|
|---|---|
|-8|0,68|
|-7|0,68|
|-6|0,68|
|-5|0,72|
|-4|0,76|
|-3|0,81|
|-2|0,87|
|-1|0,93|
|+1|1,08|
|+2|1,18|
|+3|1,30|
|+4|1,44|
|+5|1,62|
|+6|1,86|
|+7|2,17|
|+8|2,60|

**Resistência.** A Resistência é subtraída de cada instância de dano. Por isso ela vale em proporção ao dano por acerto (H) dos PDJs, e não em valor absoluto. A mesma Resistência 20 que praticamente anula um PDJ de NV 5 (H = 23) é só um desconto de 44% no NV 10 (H = 45). Cada Resistência afeta apenas a fatia do dano dos PDJs que tem aquele tipo, a **cobertura**.

|Tipo de dano|Cobertura|
|---|---|
|Todos os tipos|1,00|
|Dano Físico (Cortante, Perfurante e de Impacto juntos)|0,60|
|Dano Mágico (todos os tipos)|0,35|
|Um tipo de Dano Físico|0,25|
|Um Dano Elemental|0,08|
|Luminoso ou Sombrio|0,05|
|Ácido, Venenoso, Psíquico ou Sanguíneo|0,03|

Multiplicador de PVe por Resistência: **1 ÷ (1 − Σ cobertura × mín(R ÷ H; 0,9))**, somando os tipos. Os valores de cobertura são para um grupo desconhecido. Se o grupo for todo de fogo, o Mestre sobe a cobertura de Dano Ígneo para 0,8, por exemplo.

- **Imunidade**: conta como R ÷ H = 0,9 (cobertura × 0,9).
- **Fraqueza W**: divide o PVe por (1 + cobertura × W ÷ H).
- **Regeneração g por Rodada**: soma 3 × g ao PVe. Cura única: soma o valor curado. PVs Temporários: soma o valor.
- **Imunidade a todas as Condições Negativas**: multiplica por 1,1. É pouco porque a maior parte do dano dos PDJs não passa por Condições.
- **Salvaguardas acima ou abaixo da média**: cerca de 1% por ponto em todas as Salvaguardas.

Resistências acima de 80% do dano por acerto (R ÷ H > 0,8) devem ser evitadas. Elas travam o jogo e o multiplicador cresce rápido demais para ser confiável.

### 5.2 Dano Líquido Esperado por Rodada (DLE)

O DLE é o dano que realmente chega depois da CA e da Resistência. Usa-se o dano esperado de um Encontro de 4 Rodadas, dividido por 4.

- **Ataque**: Σ chance de acerto × máx(1; dano − R). A chance é 0,65 mais 0,05 para cada ponto de BA acima do BA da tabela. O mínimo de uma instância é 1 (Capítulo 1.7).
- **Área ou Salvaguarda**: alvos esperados (no máximo 4) × fator × máx(1; dano − R). O fator é 0,775 se o alvo sofre metade do dano no sucesso, e 0,55 se o efeito é negado.
- **Dano Contínuo e Regeneração aplicados a outros**: conte cada instância que cai dentro das 4 Rodadas, cada uma subtraindo R. Dano Contínuo pequeno quase não vale nada contra Resistência.
- **Habilidades com limite de uso**: conte só as vezes que serão usadas no Encontro.

O mais importante é que **o dano é dividido em instâncias, e cada uma paga a Resistência separadamente**. Um monstro que bate pouco e muitas vezes perde muito mais valor que um que bate forte.

### 5.3 Controle e efeitos qualitativos

**Controle.** Em vez de transformar Condições em dano, medimos quanto da ação do grupo elas tiram. Cada Condição tem um peso, que é a fração de um PDJ que ela desabilita por Rodada.

|Condição|Peso|
|---|---|
|Incapacitado, Petrificado|1,0|
|Encantado|0,7|
|Debilitado (visão)|0,5|
|Agarrado|0,4|
|Amedrontado|0,25|
|Atordoado|0,2|
|Caído|0,15|

**PDJs-Rodada desabilitados (RPD)** = Σ peso × alvos × Rodadas × chance de falhar na Salvaguarda (0,55) × usos no Encontro. O limite é a duração do Encontro (4 Rodadas por alvo). O Poder é multiplicado por **1 ÷ (1 − RPD ÷ 16)**, com RPD máximo de 8 (16 é o total de PDJs-Rodada de 4 PDJs em 4 Rodadas). Exemplo: Incapacitado por 2 Rodadas em um alvo, uma vez por Encontro, dá RPD = 1,1 e multiplicador 1,07.

**Efeitos qualitativos.** São multiplicadores do Poder. Cada um é um palpite razoável para ser calibrado em mesa, e o Mestre deve limitar o total a ×1,3.

|Efeito|Multiplicador|
|---|---|
|Voo ou Deslocamento muito superior (contra grupo sem Ataques à Distância)|×1,15|
|Invisível ou Furtivo à vontade|×1,10|
|Teletransporte curto sem custo|×1,05|
|Reação extra por Rodada|×1,05|
|Imune a Ataques Corpo a Corpo ou a Ataques à Distância|×1,25|

### 5.4 Exemplos

Todos os monstros abaixo são avaliados contra a régua do NV 5 (CA 22, R 7, H 23, PVs de tabela 500, dano líquido 14,4, Poder 7.190, w 3,05).

**A) Brutamontes, o balanceado.** 500 PVs, CA 22, 2 ataques de 18 de dano. DLE = 2 × 0,65 × (18 − 7) = 14,3. Poder = 500 × 14,3 = 7.150, w = 3,04. É NV 5.

**B) Guardião de Adamantina, poucos PVs e muita defesa.** 250 PVs (metade da tabela), Resistência Física 20, CA 26, o mesmo ataque do Brutamontes. Pergunta do rascunho: ele vale o mesmo NV?

- Resistência: 1 ÷ (1 − 0,6 × 20/23) = 2,09. CA +4: ×1,44. PVe = 250 × 2,09 × 1,44 = 755.
- Poder = 755 × 14,3 = 10.800, w = 3,73. Isso é NV 6.
- Ao refazer a conta no NV 6 (H 27, R 9, CA 23) o PVe cai para 585 e o Poder para 6.850, o que dá NV 5. A conta oscila entre 5 e 6, e o resultado é **NV 5 a 6, arredondado para 6**.

Ou seja, ele tem metade dos PVs e vale praticamente o mesmo que o Brutamontes. A defesa compensa, mas só enquanto a Resistência for proporcional ao dano por acerto. Se o mesmo monstro fosse lançado contra um grupo de NV 10, a Resistência 20 já valeria menos da metade.

**C) Canhão de Vidro.** 250 PVs, CA 22, 1 ataque de 51 de dano (teto do NV 5 é 54). DLE = 0,65 × (51 − 7) = 28,6. Poder = 7.150, NV 5. Mesmo NV com metade dos PVs e o dobro do dano. Esse é o limite recomendado: a razão entre PVs e dano não deve passar de 2 para cima nem para baixo do perfil equilibrado, ou o ritmo do combate muda (cai em uma Rodada, ou arrasta sem ameaça).

**D) Enxame de golpes pequenos.** 500 PVs, CA 22, 6 ataques de 9 de dano. A soma bruta é a mesma do Brutamontes (6 × 9 = 54 contra 2 × 18 = 36, o enxame até bate mais), mas cada instância paga R = 7. DLE = 6 × 0,65 × (9 − 7) = 7,8. Poder = 3.900, NV 4. Vale um Nível menos, apesar de parecer mais perigoso no papel.

## 6. Montando Encontros

**Ameaça de um Encontro.** Some o w de todos os monstros (Tabela 4, relativo a um grupo de NV 1) e divida pelo w do Nível do grupo. O valor encontrado é o **Valor de Ameaça (W)**. A dificuldade cresce com o quadrado, porque um monstro a mais aumenta o dano e também o tempo para derrotar o conjunto:

**T = W²**

|Dificuldade|T|Drenagem de recursos|
|---|---|---|
|Fácil|0,5|10%|
|Mediano|1|20%|
|Difícil|2|40%|
|Mortal|4|80%|

O **orçamento do dia** é T total de 4. Quatro Encontros medianos, ou dois medianos, um difícil e um fácil, e assim por diante. Descansos Curtos devolvem recursos, e o Mestre pode somar mais T ao dia na mesma medida.

**Tamanho do grupo.** O rascunho assume 4 PDJs. Para k PDJs, o W alvo é k ÷ 4 (3 PDJs: 0,75; 5 PDJs: 1,25).

**Diferença de Nível.** Cada Nível de diferença vale 1 de BA e 1 de CA, ou 5 pontos percentuais. Se o monstro está ΔNV acima do grupo, multiplique o w dele pela última coluna:

|ΔNV (monstro − grupo)|Chance de o monstro acertar|Chance de ser acertado|Multiplicador de w|
|---|---|---|---|
|-6|35%|95%|0,61|
|-5|40%|90%|0,67|
|-4|45%|85%|0,73|
|-3|50%|80%|0,79|
|-2|55%|75%|0,86|
|-1|60%|70%|0,93|
|+1|70%|60%|1,08|
|+2|75%|55%|1,17|
|+3|80%|50%|1,26|
|+4|85%|45%|1,37|
|+5|90%|40%|1,50|
|+6|95%|35%|1,65|

Exemplo: 4 PDJs de NV 5 contra um monstro de NV 7. O w dele (4,32) dividido pelo w do grupo (3,05) dá 1,42, e o multiplicador de +2 NV (1,23) leva a W = 1,74 e T = 3,0. É um Encontro entre difícil e mortal, e não mediano.

**Chefes sozinhos.** Um monstro único gasta só 3 Ações e 1 Reação por Rodada contra 4 PDJs. Sugestão para o Guia do Mestre: dar a ele 1 ou 2 Ações Lendárias por Rodada (contadas como ataques extras no DLE), ou dividir o dano em vários ataques pequenos. Cuidado com a armadilha do exemplo D: muitos golpes pequenos perdem para a Resistência.

## 7. Sistemas consultados

Resumo do que foi aproveitado de outros sistemas. As descrições são de memória e vale conferir nos livros antes de citar.

- **D&D 5e**: o Nível de Desafio é a média entre um CR defensivo e um ofensivo, e a Resistência vira PVs efetivos por multiplicador. Aproveitamos os PVs efetivos e o ajuste de CA, mas trocamos a média por um produto. Com a média, um monstro de PVs extremos e dano baixo ficaria em um Nível errado.
- **Pathfinder 2e**: tabelas de estatísticas por Nível com faixas (extremo, alto, moderado, baixo), orçamento de Encontro por dificuldade para 4 PDJs (40, 60, 80, 120 e 160 XP) e valor por diferença de Nível, de −4 a +4. A ideia da diferença de Nível virou a tabela da seção 6, e o orçamento diário virou o T total de 4.
- **Lanchester (modelo de atrito)**: em um combate, o dano total sofrido é proporcional ao produto do tempo que o grupo leva para vencer e do dano por Rodada do inimigo. Isso justifica Poder = PVs × dano e T = W².

## 8. Pontos para testar

- **Níveis baixos**: o modelo gera um PDJ de NV 1 com 9 PVs e um monstro de NV 1 com 210 PVs. Isso vem das premissas do rascunho (Grau 5 e duas Armas já no NV 1). Se for demais, reduza o fator 3 de BD no começo.
- **Acertos por Rodada**: a progressão de 1,2 a 1,95 é uma estimativa de quando as Habilidades anulam as Penalidades de Ataque (requisitos de 5 e 10 em Destreza ou Força).
- **Pesos de Condições e multiplicadores qualitativos**: são palpites. Valem a pena jogar uns Encontros e ajustar.
- **Interpretação do rascunho**: li os valores de dano do rascunho (130 em alvo único, 280 em área) como dano esperado por Rodada, antes da Resistência. Por isso as colunas "Bruto" da Tabela 2 batem com eles (127 e 277 no NV 20), e as colunas "Por acerto" acrescentam o ajuste pela chance de acerto.
- **Dano Mágico**: a Resistência a Dano Mágico não tem o mesmo cálculo que a Física. Quando o rascunho definir os valores típicos, a cobertura de 0,35 pode ser revisada.
- **Acima do NV 20**: ainda não coberto. O BP e o LA continuam crescendo (Capítulo 2.1), então a curva pode ser estendida com o mesmo modelo.

## Resumo dos valores no NV 20

|Valor|NV 20|
|---|---|
|PVs de um PDJ / do grupo|193,5 / 774|
|Dano líquido do monstro por Rodada ao grupo|77|
|Dano bruto por Rodada, alvo único / área|127 / 277|
|Dano por acerto de um PDJ / por Rodada|111,5 / 217|
|PVs do monstro mediano|3.480|
|CA / BA do monstro|50 / 42|
|CD típica / Salvaguarda média|36 / 23|
|Ameaça (w)|18,65|
