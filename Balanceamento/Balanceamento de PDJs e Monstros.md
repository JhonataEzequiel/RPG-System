Este documento reúne o balanceamento dos PDJs (do NV 1 ao NV 20) e dos monstros (do NV 1/8 ao NV 30). Ele ensina a criar monstros balanceados com contas simples, que cabem em uma calculadora de bolso. De onde as tabelas saem está no Apêndice do Balanceamento, e o Mestre não precisa lê-lo.

## 1. Princípios

- Um monstro de NV X é um desafio mediano para 4 PDJs de NV médio X. Ele leva 4 Rodadas para cair e drena 20% dos recursos do grupo, que equivalem a 10% dos PVs Máximos do grupo por Rodada. Se a porcentagem ficar muito baixa ou muito alta na mesa, ela pode ser ajustada.
- O sistema é balanceado para 4 Encontros medianos antes de um Descanso Longo (80% dos recursos). A quantidade de Descansos Curtos fica a critério do Mestre.
- Todo monstro tem duas metades: PVs (quanto tempo demora para cair) e Dano (quanto machuca por Rodada). O que define o NV é o produto das duas. Um monstro com o triplo dos PVs e um terço do dano tem o mesmo NV de um equilibrado.
- Por isso, defesas extras gastam PVs (CA alta, Resistências), e controle e efeitos especiais gastam dano. O passo a passo da seção 4 faz exatamente isso, e a seção 6 confere o resultado.
- O dano, o BA e a CA do monstro vêm de Escalas ocultas, ligadas aos Atributos dele (seção 4). O jogador e o Mestre nunca veem as Escalas: a ficha traz só o resultado, como "Grau 6 + 12". As Escalas dos monstros não seguem a regra dos Degraus de Escala dos PDJs, e isso é proposital (veja a seção 3.7).
- Os monstros são derivados de um PDJ de referência, descrito na seção 2.

## 2. PDJs

As âncoras do PDJ são o NV 1 e o NV 20. Entre elas, os valores seguem a Tabela do PDJ Típico (seção 2.10), cujas fórmulas estão no Apêndice.

### 2.1 Bônus de Proficiência (BP)

O BP cresce de forma linear com o Nível:

**BP = Nível + 2**

|Nível|BP|Nível|BP|
|---|---|---|---|
|1|3|11|13|
|2|4|12|14|
|3|5|13|15|
|4|6|14|16|
|5|7|15|17|
|6|8|16|18|
|7|9|17|19|
|8|10|18|20|
|9|11|19|21|
|10|12|20|22|

O BP entra do mesmo jeito no BA e na CA. Por isso, a diferença entre os dois não depende dele: quem fecha a conta são as Escalas, o equipamento e as Habilidades. Na CA, o BP só entra com uma Armadura na qual o PDJ seja Proficiente. Roupas não têm Proficiência.

### 2.2 CA dos PDJs

A CA é calculada como (Capítulo 1.6):

**CA = 10 + BP + Escalas + Outros**

Onde Escalas são os bônus das Escalas da Armadura, e Outros inclui o bônus da própria Armadura e as Habilidades. O Atributo entra pelas Escalas, que concedem +1 de CA a cada valor par do Atributo, até o 10. Uma Armadura tem até duas Escalas, então elas concedem até +10 de CA. O bônus da própria Armadura vai até +8 na lista atual, no entanto o limite será +10. Habilidades concedem até +3 (Capítulo 5). Considerando que o PDJ é Proficiente na Armadura, no NV 20:

**CA = 10 + 22 + 10 + 10 + 3 = 55**

Esse é o valor máximo de uma build otimizada para defesa. Com as Escalas, uma Armadura Pesada chega a +20. Para 65% de chance de acerto dos monstros contra esse valor, o BA deles precisaria ser 47.

#### CA dos conjuradores

Roupas com efeitos especiais, como a Túnica de Mago, não concedem CA nem BP, e impedem o uso de Armaduras. A Escala da Roupa ainda vale: a Túnica de Mago (D em Arcano) concede +5 de CA com 10 em Arcano. Isso deixa o mago com CA 10 + 5 + 3 = 18, longe do valor típico. Outros tipos de personagens similares precisam de roupas parecidas, por isso há várias vestimentas com Escalas diversas.

Portanto, o mago precisa de um jeito de conseguir a parte da CA que vem do BP e do equipamento. A quantidade será inferior à de uma build otimizada, e assim o conjurador fica mais frágil que um tanque. Ele pode aumentar a CA através de Magias menores que concedem CA temporariamente. Além disso, haverá uma Magia principal para as classes mágicas chamada Armadura Arcana.

Enquanto ativa, ela soma o BP à CA do mago, que continua somando as Escalas da Roupa e outros bônus. A CA fica 10 + BP + Escalas + Outros. No NV 20, com Túnica de Mago e 10 em Arcano, e com uma Escala extra em Sabedoria, conseguida através de uma túnica mais forte, isso dá 10 + 22 + 10 + 3 = 45, próximo da CA de uma build com Armadura barata no Cenário Típico (44).

### 2.3 BA dos PDJs

Assumindo que a CA de um monstro de NV X com CA máxima é igual à CA máxima de um PDJ, ou seja, 55, o BA para 65% de acerto de um personagem focado em ofensiva deve ser de 55 - 8 = 47.

**BA da Arma = Escalas + BP + Outros**

As Escalas de uma Arma concedem +1 de BA a cada valor par do Atributo, até o 10, e uma Arma tem até duas Escalas, então elas concedem até +10 de BA. Habilidades concedem até +10 de BA em Ataques, e depois disso cada dois pontos valem um (Capítulo 5). Assim:

**BA = 22 + 10 + 10 = 42**

No entanto, um PDJ pode escolher utilizar duas Armas ao mesmo tempo ou equipar uma Arma em duas mãos, que dobra a Força e aumenta o BA em até +5 pelas Escalas, de 10 para 20 de Força. O ganho total fica em no máximo +5. Isso faz com que o BA atinja o valor otimizado de 47, que seria de um personagem focado em ofensivas.

### 2.4 Cenário Típico

Os valores acima são os máximos, de builds otimizadas. É bom ter noção deles, mas a maioria dos personagens não chega lá. Para calibrar os monstros, usa-se um cenário típico.

Uma Armadura barata (+4 de CA) com uma Escala em 10 chega a 10 + 22 + 5 + 4 + 3 = 44, e uma boa (+10 de CA) com Escalas em 10 e 10 chega a 10 + 22 + 10 + 10 + 3 = 55. A média fica em 49,5 (usa-se 50). Assim, sobra margem para quem investir em builds mais ofensivas, mais defensivas, ou em ambas.

O cenário típico de NV 20 é CA 50 e BA 42, o último vindo de uma Arma com duas Escalas. Um monstro típico tem os mesmos valores. A diferença entre BA e CA continua sendo 8, então ambos os lados acertam 65% das vezes. Nos demais Níveis, o BP soma 1 por Nível, e a diferença entre BA e CA se mantém.

|Build do PDJ|BA|CA|Acerta o Monstro Típico|É acertado|
|---|---|---|---|---|
|Típico|42|50|65%|65%|
|Ofensivo|47|44|85%|90%|
|Defensivo|42|55|65%|35%|
|Maximizado|47|55|85%|35%|

#### Diferença de Nível

Cada Nível de diferença vale 1 de BA e 1 de CA, ou 5 pontos percentuais. Um monstro 4 Níveis acima acerta cerca de 85% e é acertado cerca de 45% das vezes. Um monstro muito abaixo quase nunca acerta, então monstros de Nível baixo deixam de ameaçar um grupo de Nível alto. O Mestre precisa escolher o Nível dos monstros com cuidado.

### 2.5 PVs e PMs Máximos dos PDJs

Assumindo NV 20, os jogadores chegariam a, em média, 193,5 PVs Máximos, caso aumentem a Constituição até o limite do Atributo e escolham d8 (Grau 3) como Dado de Vida. A conta é (8 + 5) no Nível 1, mais 19 Níveis de (4,5 + 5). Os Pontos Retroativos (Capítulo 2.1) fazem o Modificador final valer em todos os Níveis. Ainda que não aumentem a Constituição ao máximo, eles provavelmente vão escolher um Dado de Vida maior nesse caso. Mesmo que optem por uma build frágil, é uma escolha que deve ser respeitada.

4 jogadores terão, em média, por volta de 774 PVs Máximos, e de maneira análoga, 774 PMs Máximos.

Esses dois valores não podem existir ao mesmo tempo sem que a build do personagem esteja faltando em outros aspectos. Por exemplo, a Constituição em 10 já gasta 10 dos 30 PAs, e as Escalas de dano e de CA pedem mais 20. No entanto, é bom avaliar dessa maneira para preparar-se para uma média.

### 2.6 Dano dos PDJs

Assumindo que buildaram direito, escolhendo os Atributos corretos para seus personagens, além de equipamentos decentes:

**Dano = Grau + BD**

**BD (Armas) = Escalas + Habilidades + Outros**

O Modificador do Atributo deixou de entrar no BD de Armas: o Atributo entra pelas Escalas (Capítulo 1.6). Assumindo Grau 10, e que no NV 20 um jogador causa 75 de dano adicional por conta das Escalas (duas Armas ao mesmo tempo, ou uma Arma em duas mãos), temos:

**Dano = 3d10 + 75 + Habilidades + Outros**

Os 75 vêm de uma Arma com duas Escalas S e dois Atributos em 10 (+50) e de uma segunda Arma com uma Escala S em 10 (+25), usadas ao mesmo tempo (Capítulo 4.2). O segundo +25 também é uma estimativa das outras opções, como usar um Escudo ou uma Arma em duas mãos, que dobra a Força e, com uma Escala S em Força, concede +25 de BD a mais. Não é um para um, mas é o que se usa. Isso dá, em média:

**Dano = 91,5 + Habilidades + Outros**

Haverá uma Habilidade que elimina as penalidades de Ataque. Ela custará 3 PHs, terá como Requisito de Atributo 5 de Destreza ou de Força e eliminará apenas a primeira penalidade. O jogador pode gastar +1 PH para eliminar a segunda, com Requisito de Atributo de 10 de Destreza ou Força.

Supondo +25 de Habilidades e +5 de Outros em um personagem ofensivo:

**Dano = 91,5 + 25 + 5 = 121,5**

Levando em conta 3 Ataques por Rodada e 65% de chance de acerto, temos 1,95 acertos por Rodada, o que dá cerca de 237 de dano por Rodada. Isso desconsidera as penalidades de Ataque por conta das Habilidades. Atacar com duas Armas ao mesmo tempo custa duas Ações, então os 3 Ataques são uma simplificação.

Supondo +10 de Habilidades e +0 de Outros em um personagem defensivo, o dano é 91,5 + 10 = 101,5. Com 1,95 acertos por Rodada, são 198 de dano por Rodada.

Fazendo a média do ofensivo com o defensivo, temos 217,5 de dano por Rodada e 111,5 por Ataque. Com 4 jogadores, isso dá 870 de dano por Rodada. Para 4 Rodadas, 3.480. Esse é o valor base dos PVs do monstro de NV 20, sem Resistências.

Uma faixa entre 0 e 25 seria boa para as Habilidades, deixando +5 como média de bônus temporários, como Magias de aliados.

Um jogador causando 217,5 de dano por Rodada tira quase todos os 193,5 PVs de outro jogador em uma Rodada, caso ele não possua nenhuma Resistência. Duelos entre PDJs deixam de durar 4 Rodadas e passam a durar cerca de 1. Isso não afeta o balanceamento contra monstros, mas o Mestre deve estar ciente. Já para um duelo em que se tenha Resistência, ele durará entre 2 e 4 Rodadas, a depender de curas, buffs e debuffs. Esse é o cenário ideal.

### 2.7 Resistências dos PDJs

Uma Armadura com 2 Escalas S e 10 em dois Atributos concede +50 de Resistência a Dano Físico. Por isso, o dano bruto de um monstro de NV 20 deve ser o dano líquido mais a Resistência: cerca de 77 + 50 = 127 em alvo único, e cerca de 77 + 4 x 50 = 277 por Rodada em área contra 4 PDJs.

O Dano Mágico terá suas próprias formas de resistência, diferentes das concedidas por Armaduras básicas. No fim, será mais ou menos a mesma coisa. Isso premia tanques que procurem itens especiais que concedam Resistência a Dano Mágico, ou maneiras de alterar os equipamentos que já possuem para garantir um pouco dessa Resistência. Ter um usuário de Magias no time se torna essencial caso o tanque não vá atrás dessa Resistência de outras formas. Um usuário de Magias (mago, clérigo, bardo ou algo do gênero) pode conceder Resistência mágica ao time através das Magias dele.

### 2.8 Cura

Uma instância de cura que cure Y deve custar 2x o custo de Y em dano. Ou seja, se Y necessita de X PMs para ser causado como instância de dano, necessita de 2 x X para ser concedido como cura. O fator cura:dano é 2:1.

### 2.9 O PDJ de NV 1 médio

As estatísticas de um PDJ de NV 1 médio dão um teto e um chão para o balanceamento total.

- CA média: um PDJ de NV 1 pode escolher entre nenhuma Armadura (0 de CA) e uma Armadura Completa de Placas (+8 de CA). A média é 4. Sendo Proficiente, o NV 1 adiciona +3 à CA, totalizando 17 antes de qualquer Escala. Considerando uma Escala (o LA trava em 3 no NV 1), a CA média do NV 1 é 18. Para um monstro ter 65% de chance de acerto, o BA dele é 10 (CA - 8).
- CA máxima: sem considerar Habilidades, a Armadura Completa de Placas concede +8 de CA, +3 de BP e +4 pelas duas Escalas (Força e Constituição no valor 2 ou 3). Isso totaliza 25 de CA.
- BA médio: as Armas não oferecem um valor padrão no BA só por estarem equipadas. O BA médio esperado é 3 (BP) + 2 (duas Escalas D, ou uma Escala C) = 5. Esse valor pode ser mais alto se o PDJ investir boa parte do ouro inicial em uma Arma com duas Escalas C, ou empunhar uma Arma com Escala C em Força com as duas mãos.
- BA máximo: uma Arma com Escala C em Força e C em Destreza, 3 de Força e 2 de Destreza, empunhada com duas mãos, dá 3 (BP) + 6 (Escala C em Força ao empunhar com duas mãos) + 2 (Escala C em Destreza) = 11. Com Habilidades, Magias de suporte, Vantagens, Flancos e Terreno Alto, é possível se aproximar da CA máxima.
- PVs e PMs: considerando Grau 3 nos dados (1d8) e 2 de Constituição (Modificador +1), os PMs e PVs iniciais, antes de quaisquer Habilidades, são 8 + 1 = 9.
- Dano: o Grau máximo de um PDJ de NV 1 por padrão é 5 (1d12). Conjuradores também têm 1d12 como máximo absoluto, pois o custo de PMs já limita as Metamagias. Entre Grau 1 e Grau 5, o Grau 3 (1d8) é a média. Com duas Escalas D ou uma Escala C, o BD é +2, e o dano total é 4,5 + 2 = 6,5. O primeiro Ataque tem 65% de chance de acertar, o segundo 40% e o terceiro 15%, então o dano médio por Turno é 1,20 x 6,5 = 7,8, e usa-se 8.

|BP|CA|BA|PVs e PMs|Dano por Turno|
|---|---|---|---|---|
|3|18|5|9|8|

### 2.10 Do NV 1 ao NV 20

Há Níveis em que ocorre um salto de poder. Ele é ditado principalmente pelo LA, que disponibiliza um novo valor par de Atributo e, com ele, mais um ponto de Modificador e de Escala. Isso ocorre nos NVs 1, 2, 6, 10 e 14. O NV 14 é o salto mais forte, pois habilita as Habilidades que exigem 10 de Atributo.

#### Aprimoramento de Itens

Quantas Pedras de Aprimoramento serão dadas aos PDJs depende, em última instância, do Mestre, que pode inclusive não conceder nenhuma. Futuramente, haverá dicas no Guia do Mestre sobre quantas Pedras conceder a cada NV. O balanceamento considera no máximo três itens no +10: uma Arma, uma Armadura e um Escudo. A Arma começa no +3 (Grau 3, 1d8), a Armadura no +4 (+4 de CA) e o Escudo no +2 (+2 de Resistência), o que dá um Tier médio de 3 no NV 1.

Como é impossível saber qual item o PDJ evoluirá primeiro, a coluna Tier do Item da tabela do PDJ típico se refere aos três ao mesmo tempo, indo de 3 no NV 1 a 10 no NV 20. Aumentar o Tier da Arma aumenta o Grau; o da Armadura, a CA; o do Escudo, a Resistência. É plenamente possível que um jogador foque em um item só, mas isso limita os outros. Um Mestre também pode conceder um item já evoluído como Tesouro (Capítulo 7.5 - Materiais e Tesouros).

#### Grau recomendado de Armas por Nível

Como tabela de referência e não de regra, a fórmula é 5 + Nível/4, com teto 10:

|Nível|1-3|4-7|8-11|12-15|16-19|20|
|---|---|---|---|---|---|---|
|Grau recomendado|5|6|7|8|9|10|

### 2.11 Tabela do PDJ Típico

Os valores abaixo são médias suavizadas, sem os degraus dos Níveis em que se ganha 2 PAs. Os valores do NV 1 e do NV 20 batem com as seções anteriores. H é o dano por acerto e R é a Resistência Física típica. As fórmulas estão no Apêndice, que também traz os valores acima do NV 20.

|NV|Tier do item|PVs|CA|BA|H|Acertos por Rodada|Dano por Rodada|R|
|---|---|---|---|---|---|---|---|---|
|1|3|9|18|5|6,5|1,20|7,8|2|
|2|4|15|20|7|10|1,24|12|3|
|3|4|21|21|9|12|1,28|16|4|
|4|5|28|23|11|16|1,32|21|5|
|5|5|35|25|13|19|1,36|26|7|
|6|5|43|26|15|23|1,40|32|8|
|7|6|51|28|17|27|1,44|39|10|
|8|6|59|30|19|31|1,48|46|12|
|9|6|68|31|21|35|1,52|54|14|
|10|7|77|33|23|42|1,56|65|17|
|11|7|87|35|24|47|1,59|75|19|
|12|7|97|36|26|52|1,63|85|22|
|13|8|108|38|28|60|1,67|100|25|
|14|8|119|40|30|65|1,71|112|28|
|15|8|130|41|32|71|1,75|125|31|
|16|8|142|43|34|78|1,79|139|35|
|17|9|154|45|36|86|1,83|158|38|
|18|9|167|46|38|93|1,87|175|42|
|19|9|180|48|40|101|1,91|192|46|
|20|10|194|50|42|112|1,95|217|50|

## 3. Tabelas de Monstros

### 3.1 Níveis fracionários

Um monstro de NV 1 vale 4 PDJs de NV 1. Os Níveis fracionários são frações dele:

|NV|Equivale a|
|---|---|
|1/8|meio PDJ de NV 1|
|1/4|um PDJ de NV 1|
|1/2|dois PDJs de NV 1|
|1|quatro PDJs de NV 1 (um Encontro mediano)|

Nos Níveis fracionários, os PVs, os PMs e o dano líquido são multiplicados pela fração (as Tabelas 1 e 3 já trazem isso). A CA, o BA e a CD são as do NV 1, e o BP das Salvaguardas é 2 (Nível 0 + 2). A diminuição substancial da CA e do BA é evitada de propósito: a diferença de poder entre os monstros de Nível baixo vem dos PVs e do dano, para que eles não fiquem todos parecidos. Mesmo assim, o Mestre pode baixar a CA de criaturas frágeis em até 3 pontos (e o BA, com moderação), o que dá diversidade. Esse ajuste entra na conta do Fator de Defesa (seção 5) e na chance de acerto (Tabela 2).

### 3.2 Depois do NV 20

O NV continua significando o mesmo: um monstro de NV X é um desafio mediano para 4 PDJs de NV X, cai em 4 Rodadas e drena 20% dos recursos do grupo. As tabelas valem até o NV 30, e o que muda depois do NV 20 é o seguinte.

- As Escalas continuam crescendo (Capítulo 2.1), então os PDJs seguem ganhando dano, Resistência e CA junto com o BP. Por isso, os monstros de NV 21 a 30 ganham dano e PVs em ritmo parecido.
- Do NV 20 ao 30, os PVs do monstro sobem cerca de 30% (3.480 para 4.570), e o dano líquido por Rodada sobe cerca de 75% (77 para 135). Os monstros batem mais forte e duram um pouco mais.
- O Poder cresce só cerca de 1,09 por Nível (contra 1,2 do NV 15 ao 20). A cada 8 NVs, o Poder dobra.
- Os valores são os de um PDJ típico. Um PDJ que ponha os PAs novos em um só Atributo de Escala passa muito da tabela (seção 9).
- As Penalidades de Ataque já não pesam: a partir do NV 17, os três Testes de um monstro têm chance 0,65 (Tabela 2). Só o Conjurador puro continua com as Penalidades.
- A partir do NV 26, espera-se 4 instâncias de dano por Turno. Uma instância é uma aplicação de dano, e uma Habilidade pode causar várias com um único Teste (Layout de Monstros). Por exemplo, uma Habilidade de duas Ações com 3 instâncias e uma de uma Ação com 1 instância. A coluna 4 instâncias da Tabela 3 já dá o dano de cada uma.
- Monstros de NV 21 a 30 podem ter uma quarta Escala oculta (seção 4). Com Atributo 20, três Escalas S dão BD 150 e quatro dão BD 200, que é o BD máximo desses Níveis.
- Os valores de Atributo de um monstro podem chegar a 20.
- A faixa do Índice de Poder é mais estreita (seção 6), porque um Nível passa a valer só cerca de 9% de Poder.
- A tabela de Valor de Encontro tem colunas próprias (seção 8).

### 3.3 Tabela 1 - Estatísticas base

Copie a linha do NV escolhido. Todos os valores são para um monstro sem Resistências, contra 4 PDJs típicos do mesmo NV.

As Salvaguardas do monstro seguem a regra dos PDJs (Capítulo 1.5): Modificador do Atributo + BP. O BP delas é o Nível + 2, ou seja, o da coluna BP, e 2 nos NVs fracionários. A coluna Mod. médio é a média dos sete Modificadores esperada para o NV, e serve de régua para o Fator de Defesa (seção 5).

|NV|BP|CA|BA|PVs|PMs|CD|Mod. médio|
|---|---|---|---|---|---|---|---|
|1/8|3|13|10|15|2|14|-2|
|1/4|3|13|10|35|3|14|-2|
|1/2|3|13|10|65|5|14|-2|
|1|3|13|10|130|9|14|-3|
|2|4|15|12|195|15|15|-3|
|3|5|17|13|255|20|16|-2|
|4|6|19|15|345|30|18|-2|
|5|7|21|17|420|35|19|-2|
|6|8|23|18|510|45|20|-2|
|7|9|25|20|625|50|21|-2|
|8|10|27|22|735|60|22|-2|
|9|11|29|23|860|70|23|-1|
|10|12|31|25|1.050|75|24|-1|
|11|13|32|27|1.200|85|26|-1|
|12|14|34|28|1.360|95|27|-1|
|13|15|36|30|1.600|110|28|0|
|14|16|38|32|1.940|120|29|0|
|15|17|40|33|2.140|130|30|0|
|16|18|42|35|2.350|140|31|0|
|17|19|44|37|2.630|150|33|0|
|18|20|46|38|2.870|170|34|0|
|19|21|48|40|3.110|180|35|+1|
|20|22|50|42|3.480|190|36|+1|
|21|23|52|43|3.590|210|37|+1|
|22|24|53|45|3.700|220|38|+1|
|23|25|55|47|3.810|230|39|+2|
|24|26|56|48|3.920|250|41|+2|
|25|27|58|50|4.020|260|42|+2|
|26|28|60|52|4.130|280|43|+2|
|27|29|61|53|4.240|290|44|+2|
|28|30|63|55|4.350|310|45|+2|
|29|31|64|57|4.460|320|46|+3|
|30|32|66|58|4.570|340|48|+3|

Saltos de poder: o Limite de Atributo libera um novo valor par de Atributo nos NVs 1, 2, 6, 10 e 14 (seção 2.10). Por isso, os PVs da Tabela 1 dão um salto extra no NV 14: eles ficam cerca de 8% acima da curva suave, e esse excesso diminui aos poucos até sumir no NV 20. O valor é um exemplo, e não uma regra exata.

### 3.4 Tabela 2 - Chance de acerto

Cada Teste de Ataque do monstro sofre as Penalidades de Ataque do Capítulo 1.6, mas elas diminuem com o Nível: a primeira (-5) deixa de valer no NV 14, e a segunda (-10, que vira -5), no NV 17. A tabela mostra a chance de cada Teste em uma Rodada em que o monstro só ataca, com o BA da Tabela 1.

|NV|1º Teste|2º Teste|3º Teste|Total com 3 Testes|
|---|---|---|---|---|
|1/8 a 13|0,65|0,40|0,15|1,20|
|14 a 16|0,65|0,65|0,40|1,70|
|17 ou mais|0,65|0,65|0,65|1,95|

- Um monstro tem 3 Ações, então faz no máximo 3 Testes por Rodada (um Ataque de uma Ação por Teste).
- Uma instância é uma aplicação de dano. Uma Habilidade pode causar várias instâncias com um único Teste, como em "causa 3 instâncias de dano": todas acertam ou erram juntas, e cada uma paga a Resistência. Acertos esperados = chance dos Testes x instâncias de cada Teste. Duas instâncias em um Teste valem 0,65 x 2 = 1,30, sem Penalidade.
- Um Conjurador puro (Papel Conjurador, que só ataca com Habilidades de Magia) usa sempre a linha 1/8 a 13, em qualquer NV. Ele tem uma variedade de Habilidades que supre o que as Penalidades tirariam.
- Cada ponto de BA acima ou abaixo da Tabela 1 soma ou subtrai 0,05 da chance de cada Teste (de 0,05 a 1,00).

### 3.5 Tabela 3 - Dano

- N: o dano líquido que o monstro deve causar ao grupo por Rodada, depois de subtrair a Resistência. É 10% dos PVs de 4 PDJs.
- R: a Resistência Física típica dos PDJs. Cada instância de dano paga R separadamente, com exceção do Dano Contínuo, que ignora Resistências (Capítulo 1.7). O dano bruto por Rodada é cerca de N + R em alvo único e N + 4R em área.
- Dano por instância: o dano de cada instância para entregar N com 1, 2 ou 3 Ataques por Rodada, ou com 4 instâncias em um Teste só (Papel Equilibrado). É N ÷ total de acertos da Tabela 2 + R. Um Ataque de uma Ação são 3 Ataques por Rodada.
- Por alvo em área: o dano em cada alvo de uma Habilidade de área, em que a Salvaguarda reduz o dano à metade no sucesso e o monstro atinge 4 alvos.
- Teto: nenhuma instância de dano passa disso, para não chegar perto da Morte Direta (o dobro dos PVs Máximos).
- Os valores marcados com (*) pedem BD acima de 200 (Grau 10 + 200 = 216,5): use outra coluna, ou aceite um dano um pouco abaixo do orçamento. Até o NV 20, o limite de BD é 150 (Tabela 4).
- Os valores dos NVs 21 a 30 estão arredondados.

|NV|N|R|1 Ataque|2 Ataques|3 Ataques|4 instâncias|Por alvo em área|Teto|
|---|---|---|---|---|---|---|---|---|
|1/8|0,5|2|2,7|2,4|2,4|2,2|2,1|14|
|1/4|0,9|2|3,4|2,9|2,8|2,3|2,3|14|
|1/2|1,8|2|4,8|3,7|3,5|2,7|2,6|14|
|1|3,6|2|7,5|5,4|5,0|3,4|3,2|14|
|2|6,0|3|12,2|8,7|8,0|5,3|4,9|22|
|3|8,5|4|17,1|12,1|11,1|7,3|6,7|32|
|4|11,2|5|22,2|15,7|14,3|9,3|8,6|42|
|5|14,1|7|28,7|20,4|18,8|12,4|11,5|53|
|6|17,1|8|34,3|24,3|22,2|14,6|13,5|64|
|7|20,3|10|41,2|29,3|26,9|17,8|16,5|76|
|8|23,7|12|48,5|34,6|31,8|21,1|19,6|89|
|9|27,3|14|56,0|40,0|36,8|24,5|22,8|102|
|10|31,0|17|64,7|46,5|42,8|28,9|27,0|116|
|11|34,9|19|72,7|52,2|48,1|32,4|30,3|131|
|12|38,9|22|81,8|59,0|54,4|37,0|34,5|146|
|13|43,1|25|91,3|66,0|60,9|41,6|38,9|162|
|14|47,5|28|101,1|64,5|55,9|46,3|43,3|178|
|15|52,1|31|111,2|71,1|61,6|51,0|47,8|195|
|16|56,8|35|122,4|78,7|68,4|56,8|53,3|213|
|17|61,7|38|132,9|85,5|69,6|61,7|57,9|231|
|18|66,8|42|144,8|93,4|76,3|67,7|63,5|250|
|19|72,0|46|156,8|101,4|82,9|73,7|69,2|270|
|20|77,4|50|169,1|109,5|89,7|79,8|75,0|290|
|21|83|52|179|115|94|84|78|310|
|22|88|53|189|121|98|87|82|330|
|23|93|55|199|127|103|91|85|350|
|24|99|57|209|133|107|95|89|370|
|25|105|58|220 (*)|139|112|98|92|395|
|26|111|60|230 (*)|145|117|103|96|415|
|27|117|62|241 (*)|151|122|107|99|435|
|28|123|63|252 (*)|158|126|110|103|460|
|29|129|65|264 (*)|164|131|115|107|485|
|30|135|67|275 (*)|171|136|119|110|510|

### 3.6 Tabela 4 - Atributo ofensivo e Treino

O Atributo típico é o do Atributo ligado à Escala principal do monstro (seção 4). Os Degraus de Escala de BA e CA são metade dele, como nos PDJs. O Treino é o BA e a CA que o monstro tem fora das Escalas, como as Habilidades dos PDJs. O BD máximo é o que as Escalas S entregam nesse Atributo: três Escalas até o NV 20 e quatro a partir do NV 21.

|NV|Atributo típico|Degraus de Escala|Treino de BA|Treino de CA|BD máximo|
|---|---|---|---|---|---|
|1/8|-|-|7|0|0|
|1/4|-|-|7|0|0|
|1/2|-|-|7|0|0|
|1|1|0|7|0|15|
|2|2|1|7|0|15|
|3|4|2|6|0|30|
|4|4|2|7|1|30|
|5|6|3|7|1|45|
|6|6|3|7|2|45|
|7|8|4|7|2|60|
|8|8|4|8|3|60|
|9|10|5|7|3|75|
|10|10|5|8|4|75|
|11|12|6|8|3|90|
|12|12|6|8|4|90|
|13|14|7|8|4|105|
|14|14|7|9|5|105|
|15|16|8|8|5|120|
|16|16|8|9|6|120|
|17|18|9|9|6|135|
|18|18|9|9|7|135|
|19|20|10|9|7|150|
|20|20|10|10|8|150|
|21|20|10|10|9|200|
|22|20|10|11|9|200|
|23|20|10|12|10|200|
|24|20|10|12|10|200|
|25|20|10|13|11|200|
|26|20|10|14|12|200|
|27|20|10|14|12|200|
|28|20|10|15|13|200|
|29|20|10|16|13|200|
|30|20|10|16|14|200|

### 3.7 Tabela 5 - BD e Degraus de Escala por Atributo

Cada Escala em um Atributo A dá o BD da coluna do posto dela (D a S). Some o BD de cada Escala do monstro. Os Degraus de Escala de BA e CA valem uma vez só, pela Escala de maior Atributo.

Nos PDJs, cada Degrau de Escala vem de um valor par do Atributo e concede tudo de uma vez: BD e BA (Armas) ou Resistência e CA (Armaduras). Nos monstros, o ganho é dividido de propósito: o Degrau de Escala de BD vem dos valores ímpares do Atributo (1, 3, 5...), e o Degrau de Escala de BA e CA vem dos valores pares (2, 4, 6...). Essa diferença é exclusiva dos monstros. Como o dano e a precisão crescem em momentos distintos, dois monstros do mesmo NV com Atributos e Escalas diferentes escalam de maneiras diferentes ao longo dos NVs, o que gera monstros cada vez mais distintos entre si.

|Atributo|Degraus de Escala de BD|Degraus de Escala de BA e CA|D|C|B|A|S|
|---|---|---|---|---|---|---|---|
|1|1|0|1|2|3|4|5|
|2|1|1|1|2|3|4|5|
|3|2|1|2|4|6|8|10|
|4|2|2|2|4|6|8|10|
|5|3|2|3|6|9|12|15|
|6|3|3|3|6|9|12|15|
|7|4|3|4|8|12|16|20|
|8|4|4|4|8|12|16|20|
|9|5|4|5|10|15|20|25|
|10|5|5|5|10|15|20|25|
|11|6|5|6|12|18|24|30|
|12|6|6|6|12|18|24|30|
|13|7|6|7|14|21|28|35|
|14|7|7|7|14|21|28|35|
|15|8|7|8|16|24|32|40|
|16|8|8|8|16|24|32|40|
|17|9|8|9|18|27|36|45|
|18|9|9|9|18|27|36|45|
|19|10|9|10|20|30|40|50|
|20|10|10|10|20|30|40|50|

### 3.8 Tabela 6 - Faixas de Resistência

Uma Resistência vale em proporção ao dano por acerto dos PDJs, e não em valor absoluto: a mesma Resistência 20 que praticamente anula um PDJ de NV 5 é só um desconto de 44% no NV 10. Por isso, escolha a Resistência por faixa. A tabela mostra o valor em pontos de cada faixa em cada NV.

|NV|Leve (20%)|Média (40%)|Alta (60%)|Máxima (80%)|
|---|---|---|---|---|
|1/8|1|3|4|5|
|1/4|1|3|4|5|
|1/2|1|3|4|5|
|1|1|3|4|5|
|2|2|4|6|8|
|3|2|5|7|10|
|4|3|7|10|13|
|5|4|8|12|16|
|6|5|9|14|18|
|7|5|11|16|22|
|8|6|12|19|25|
|9|7|14|21|28|
|10|8|17|25|34|
|11|9|19|28|38|
|12|10|21|31|42|
|13|12|24|36|48|
|14|13|26|39|52|
|15|14|29|43|57|
|16|16|31|47|62|
|17|17|35|52|69|
|18|19|37|56|75|
|19|20|40|60|80|
|20|22|45|67|89|
|21|23|46|69|92|
|22|24|47|71|95|
|23|24|49|73|98|
|24|25|50|75|100|
|25|26|52|77|103|
|26|26|53|80|106|
|27|27|54|82|109|
|28|28|56|84|112|
|29|29|57|86|114|
|30|29|59|88|117|

A Resistência de um monstro só vai até a faixa Média (seção 4, Resistências ficam à parte). As faixas Alta e Máxima servem para Fraquezas. Valores entre faixas usam a faixa mais próxima.

## 4. Passo a Passo

1. NV e Papel: escolha o NV e um Papel (tabela a seguir). Copie a linha da Tabela 1 (CA, BA, PVs, PMs, CD e Mod. médio) e a da Tabela 4.
2. PVs: multiplique os PVs da Tabela 1 pelo fator de PVs do Papel.
3. Dano: pegue o N da Tabela 3 e multiplique pelo fator de dano do Papel. Isso é o orçamento de dano líquido. Meça o orçamento pela Rodada em que o monstro só ataca. O dano por instância é:

**dano por instância = orçamento ÷ acertos esperados + R**

Os acertos esperados são os da Tabela 2 (a soma das chances dos Testes, vezes as instâncias de cada Teste). Para um dano em área com Salvaguarda que reduz à metade, o dano por alvo é orçamento ÷ 3,1 + R. Se a Salvaguarda nega o efeito, use ÷ 2,2. Nenhuma instância passa do Teto. Para Dano Contínuo, que ignora R, o dano por instância é o orçamento destinado a ele ÷ a quantidade de instâncias dentro das 4 Rodadas, sem somar R.

4. Escalas, Grau e BD: escreva o dano como Grau + BD. Escolha o Grau (o recomendado de Armas por Nível está na seção 2.10; é só um teto, e se o dano for menor que o Grau, baixe o Grau) e faça BD = dano por instância - média do Grau (Capítulo 1.5), arredondando. Depois escolha as Escalas pela Tabela 5 até chegar perto desse BD, sem passar do BD máximo da Tabela 4 (150 até o NV 20 e 200 a partir do NV 21).
5. BA e CA: BA = BP + Treino de BA + Degraus de Escala de BA e CA, e CA = 10 + BP + Treino de CA + Degraus de Escala de BA e CA, com os Degraus do maior Atributo ligado a uma Escala. Se esse Atributo for o típico da Tabela 4, o resultado é o da Tabela 1.
6. Defesas e extras: se o monstro tiver CA diferente da tabela, Atributos que deixem a média dos Modificadores fora do Mod. médio, Resistências, Fraquezas, controle ou efeitos especiais, olhe a seção 5. Defesas reduzem os PVs, e controle e efeitos reduzem o dano. Ou seja, divida os PVs pelo Fator de Defesa e o orçamento de dano pelo Fator de Extras, e só depois refaça o passo 3.
7. Conferência: calcule o Índice de Poder (seção 6).
8. Ficha: escreva a ficha no Layout de Monstros. Arredonde os PVs para o múltiplo de 5 mais próximo.

### Escalas ocultas

As Escalas de monstro funcionam como as dos PDJs (Capítulo 4), mas não dependem de item nem de treinamento, e nunca aparecem na ficha.

- Um monstro de NV 1 a 20 tem de 1 a 3 Escalas, e um monstro de NV 21 a 30 tem de 1 a 4. Cada Escala fica em um Atributo diferente da ficha, com posto de D (1) a S (5). Monstros fracionários não têm Escalas e têm BD 0.
- Diferente dos PDJs, em que o Degrau de Escala vem sempre de um valor par e concede tudo junto, nos monstros o BD e o BA e a CA vêm de valores diferentes do Atributo. Cada valor ímpar (1, 3, 5...) é um Degrau de Escala de BD e dá BD igual ao posto. Cada valor par (2, 4, 6...) é um Degrau de Escala de BA e CA e dá +1 de BA e +1 de CA, só uma vez, pelo maior Atributo ligado a uma Escala.
- A quarta Escala só aumenta o BD. O BA e a CA continuam saindo dos Degraus de Escala do maior Atributo, então a Tabela 1 não muda.
- Atributo alto precisa fazer sentido: um monstro cujo golpe usa Força 14 é forte de verdade, e não um monstro com um número grande no dano.
- Magias e Habilidades de Mana usam o Atributo de conjuração (Arcano, Vínculo ou Carisma) do mesmo jeito.
- O BD máximo de cada Nível está na Tabela 4. Se o BD pedido passar dele (um Canhão de Vidro com 1 Ataque, por exemplo), use 2 Ataques ou várias instâncias. Subir o Atributo acima do típico também funciona, mas o BA e a CA sobem junto e entram na conta (seção 5).
- Atributo acima do típico não tem teto prático, mas a conferência pega o excesso: BA maior sobe a chance de acerto, e Salvaguardas altas sobem o Fator de Defesa.

### Resistências ficam à parte

As Escalas de monstro nunca concedem Resistência, ao contrário das Armaduras dos PDJs. O motivo é prático: se o monstro tivesse Resistência crescendo com o Atributo, ela cancelaria o BD do jogador, e o guerreiro veria a espada de "Grau 6 + 12" virar quase nada. Por isso:

- Defesa genérica vai em PVs ou CA. O Fator de Defesa da seção 5 já faz essa troca.
- Resistência é identidade do monstro (um Esqueleto resistente a Dano Venenoso, um Golem resistente a Dano Físico) e vai até a faixa Média da Tabela 6: o jogador mantém pelo menos 60% do golpe.
- Imunidades continuam raras (veja o Layout de Monstros).
- A Resistência dos PDJs continua subtraindo do dano dos monstros. Isso já está nas tabelas (o dano por instância é o orçamento mais R).

Regras de apoio:

- Nenhuma instância de dano passa do Teto.
- Um monstro conjurador tem os PMs da Tabela 1, e os custos de Mana de um Encontro não passam disso. Cada Magia do monstro é uma Habilidade própria, com as Metamagias já nos números finais (Layout de Monstros).
- A razão entre PVs e dano nunca passa de 2 para cima nem para baixo do perfil equilibrado. Fora disso, o ritmo do combate muda (cai em uma Rodada, ou arrasta sem ameaça).

### Papéis

|Papel|Fator de PVs|Fator de dano|Descrição|
|---|---|---|---|
|Equilibrado|x1|x1|Cai em 4 Rodadas e bate na mesma medida.|
|Canhão de Vidro|x0,5|x2|Cai rápido e bate forte. É o limite de fragilidade.|
|Muralha|x2|x0,5|Demora para cair e bate pouco. É o limite de resistência.|
|Enxame|x1|x1|Muitas instâncias pequenas. Use Habilidades com várias instâncias por Teste: o dano por instância sobe sozinho por causa do R, e as Penalidades de Ataque não pesam.|
|Controlador|x1|x0,6|Parte do orçamento vai para Condições (seção 5).|
|Conjurador|x0,8|x1|Usa Magias e Habilidades com Mana. Se for puro, usa a linha 1/8 a 13 da Tabela 2 em qualquer NV.|

## 5. Preço dos Extras

Cada extra multiplica o Poder do monstro por um fator. O Fator de Defesa é o produto dos fatores de CA, Salvaguardas, Resistência, Fraqueza e outros PVs. O Fator de Extras é 1 mais a soma das porcentagens de controle e de efeitos especiais.

### CA fora da tabela

Vale para a CA que passa do que o Atributo e o Treino dão (armadura natural, Escudo, Habilidades) e para a CA que muda por usar um Atributo diferente do típico.

|CA menos a da tabela|-4|-3|-2|-1|+1|+2|+3|+4|+5|+6|
|---|---|---|---|---|---|---|---|---|---|---|
|Fator|0,76|0,81|0,87|0,93|1,08|1,18|1,30|1,44|1,62|1,86|

### Resistências e Fraquezas

Escolha a faixa na Tabela 6 e leia o fator. Resistências de tipos diferentes se multiplicam entre si. A Resistência vai só até a faixa Média.

|Resistência|Leve|Média|
|---|---|---|
|Dano Físico (Cortante, Perfurante e de Impacto juntos)|1,14|1,32|
|Dano Mágico (todos os tipos)|1,08|1,16|
|Um tipo de Dano Físico|1,05|1,11|
|Todos os tipos|1,25|1,67|

|Fraqueza|Leve|Média|Alta|Máxima|
|---|---|---|---|---|
|Dano Físico|0,89|0,81|0,74|0,68|
|Dano Mágico|0,93|0,88|0,83|0,78|
|Um tipo de Dano Físico|0,95|0,91|0,87|0,83|
|Todos os tipos|0,83|0,71|0,63|0,56|

- Imunidade: Dano Físico x2,2; Dano Mágico x1,5; um tipo de Dano Físico x1,3. Imunidade a todos os tipos não existe.
- Um tipo específico de Dano Mágico: Resistência, Fraqueza ou Imunidade a um único tipo Elemental, Luminoso, Sombrio, Ácido, Venenoso, Psíquico ou Sanguíneo vale no máximo x1,08, então pode ser ignorada na conta (mas vale na ambientação). Se o grupo for todo de fogo, por exemplo, trate Dano Ígneo como Dano Mágico.
- Regeneração: some 3 vezes o valor por Rodada aos PVs. Cura única e PVs Temporários: some o valor curado aos PVs.
- Imune a todas as Condições Negativas: x1,1.
- Salvaguardas acima ou abaixo da média: some os sete Modificadores do monstro, divida por 7 e compare com o Mod. médio da Tabela 1. Cada ponto de diferença (arredondado) vale cerca de 1% dos PVs, ou seja, o fator é 1 + 0,01 x diferença. Por exemplo, um monstro de NV 5 (Mod. médio -2) com média de Modificadores +0,14 está 2 pontos acima, e o fator é 1,02. O Atributo alto das Escalas entra nessa média.

### Controle

Cada Condição tem um custo em porcentagem do Poder. Some o custo por alvo, por Rodada de duração (no máximo 4 por alvo) e por uso no Encontro. O custo já considera que o alvo falha na Salvaguarda 55% das vezes. Se o efeito é automático, sem Salvaguarda, multiplique por 1,8.

|Condição|Custo (por alvo e por Rodada)|
|---|---|
|Incapacitado, Petrificado|3,4%|
|Encantado|2,4%|
|Debilitado (visão)|1,7%|
|Agarrado|1,4%|
|Amedrontado|0,9%|
|Atordoado|0,7%|
|Caído|0,5%|

Exemplo: Incapacitado por 2 Rodadas em 2 alvos, uma vez por Encontro, custa 3,4 x 2 x 2 = 13,6%, ou seja, +0,14 no Fator de Extras. O total de controle não passa de +50%.

### Efeitos especiais

Os valores são palpites razoáveis para calibrar em mesa. O total de efeitos especiais não passa de +30%.

|Efeito|Custo|
|---|---|
|Voo ou Deslocamento muito superior|+15%|
|Invisível ou Furtivo à vontade|+10%|
|Teletransporte curto sem custo|+5%|
|Reação extra por Rodada|+5%|
|Imune a Ataques Corpo a Corpo ou a Ataques à Distância|+25%|

## 6. Conferindo um Monstro

O Índice de Poder compara o monstro com a tabela do NV dele:

**Índice = (PVs ÷ PVs da Tabela 1) x Fator de Defesa x (dano líquido ÷ N da Tabela 3) x Fator de Extras**

O dano líquido é o dano que realmente chega, depois da Resistência dos PDJs, em uma Rodada em que o monstro gasta as 3 Ações:

- Ataque: para cada Teste, chance (Tabela 2, com o BA real do monstro) x instâncias x (dano da instância - R).
- Área com Salvaguarda que reduz à metade: 3,1 x (dano por alvo - R). Se a Salvaguarda nega o efeito, use 2,2.
- Dano Contínuo: cada instância dentro das 4 Rodadas conta o dano inteiro, sem subtrair R e sem chance de erro, já que ele ignora Resistências (apenas Imunidades o impedem). Por isso, um Grau baixo de Dano Contínuo rende mais por ponto do que o mesmo Grau em um Ataque.
- Habilidades com limite de usos: conte só as vezes em que elas serão usadas em um Encontro (4 Rodadas).
- O dano mínimo de uma instância é 1 (Capítulo 1.7).

O mais importante é que cada instância de dano, exceto o Dano Contínuo, paga a Resistência separadamente. Um monstro que bate pouco e muitas vezes vale muito menos do que parece.

|Índice, NV 1/8 a 20|Índice, NV 21 a 30|O que fazer|
|---|---|---|
|0,8 a 1,25|0,9 a 1,1|Está no NV certo.|
|Abaixo de 0,8|Abaixo de 0,9|Está fraco. Aumente os PVs ou o dano, ou desça um NV.|
|Acima de 1,25|Acima de 1,1|Está forte. Reduza os PVs ou o dano, ou suba um NV.|

A faixa dos NVs 21 a 30 é mais estreita porque ali um Nível vale só cerca de 9% de Poder.

Para achar o NV de um monstro que já existe, escolha um NV de partida e calcule o Índice. Se ele sair da faixa, troque o NV e refaça a conta com a linha do novo NV, porque a régua muda. Para saber quanto pular, cada NV a mais multiplica o Poder por cerca de 1,9 entre os NVs 1 e 5, 1,4 entre os 5 e 10, 1,3 entre os 10 e 15, 1,2 entre os 15 e 20 e 1,09 entre os 20 e 30. Nos NVs 21 a 30, um Índice de 1,25 equivale a 2 a 3 NVs acima, e um de 0,8 equivale a 2 a 3 NVs abaixo. Se a conta oscilar entre dois NVs, o monstro vale o meio-termo, e o NV final arredonda para cima.

## 7. Exemplos

Os exemplos A a E são NV 5 (CA 21, BA 17, PVs 420, N 14,1, R 7, BP 7, Atributo típico 6, Treino de BA 7 e de CA 1). Com 3 Ataques, a soma das chances é 1,20, e o dano por instância é 14,1 ÷ 1,20 + 7 = 18,75, ou seja, 19. Os exemplos B a E têm a média dos Modificadores igual ao Mod. médio, então as Salvaguardas não mudam o Fator de Defesa deles. O exemplo F mostra a quarta Escala.

A) Brutamontes, o equilibrado. PVs 420. Ele ataca 3 vezes por Rodada com uma Maçada de uma Ação, então o dano por instância é 19. O Grau recomendado é 6 (média 7), e o BD é 19 - 7 = 12. Pela Tabela 5, Força 6 com Escala A dá BD 12 (3 Degraus de Escala de BD x 4). A Força 6 dá 3 Degraus de Escala de BA e CA: BA = 7 + 7 + 3 = 17 e CA = 10 + 7 + 1 + 3 = 21, os da tabela. A ficha diz "Grau 6 + 12". O dano líquido é 1,20 x (19 - 7) = 14,4. Os Modificadores dele (+2, -1, +3, 0, -2, 0, -1) dão as Salvaguardas +9, +6, +10, +7, +5, +7 e +6 (Modificador + BP 7). A média dos Modificadores é +0,14, 2 pontos acima do Mod. médio do NV 5 (-2), então o fator das Salvaguardas é 1,02. O Índice é (420 ÷ 420) x 1,02 x (14,4 ÷ 14,1) = 1,04. É NV 5.

B) Guardião, defesa pesada. Resistência Física Média (8 pontos, x1,32) e CA 25 por armadura natural (+4, x1,44). O Fator de Defesa é 1,32 x 1,44 = 1,90, então os PVs são 420 ÷ 1,90 = 221, ou 220. Com o mesmo ataque do Brutamontes (dano líquido 14,4), o Índice é 220 ÷ 420 x 1,90 x (14,4 ÷ 14,1) = 1,02, e é NV 5. Se ele tivesse 300 PVs, o Índice seria 300 ÷ 420 x 1,90 x (14,4 ÷ 14,1) = 1,39, e ele valeria NV 6. A Resistência só vai até a Média: uma defesa maior vem de PVs e CA. Lançado contra um grupo de NV 10, a mesma Resistência 8 já seria só a faixa Leve.

C) Canhão de Vidro. PVs 210 (x0,5) e orçamento de dano 28,2 (x2). Com 2 Ataques por Rodada, o total de acertos é 1,05, e o dano por instância é 28,2 ÷ 1,05 + 7 = 33,9, ou seja, 34. Grau 6 + 27, com Escalas A e S em Força 6 e Destreza 6 (12 + 15 = 27). O dano líquido é 1,05 x (34 - 7) = 28,4, e o Índice é 210 ÷ 420 x (28,4 ÷ 14,1) = 1,01. Mesmo NV com metade dos PVs e o dobro do dano, que é o limite recomendado. Com 1 Ataque, o dano seria 50 e o BD 43, quase no BD máximo do NV 5 (45): nessa altura prefira 2 Ataques.

D) Enxame. PVs 420. Ele usa 3 Ataques de uma Ação, cada um com 2 instâncias, então os acertos esperados são 1,20 x 2 = 2,4. O dano por instância é 14,1 ÷ 2,4 + 7 = 12,9, escrito como Grau 4 + 8 (13,5). O dano líquido é 2,4 x (13,5 - 7) = 15,6, e o Índice é 1,11. Se o Mestre improvisasse 2 instâncias de 9, o dano líquido seria 2,4 x 2 = 4,8, o Índice 0,34, e o monstro cairia vários NVs, apesar de parecer mais perigoso no papel.

E) Controle. Um monstro NV 5 com Incapacitado por 2 Rodadas em 2 alvos, uma vez por Encontro, tem Fator de Extras 1,14. O orçamento de dano cai de 14,1 para 14,1 ÷ 1,14 = 12,4, e com 3 Ataques o dano por instância é 12,4 ÷ 1,20 + 7 = 17,3.

F) Canhão de Vidro, NV 30. PVs 4.570 x 0,5 = 2.285. Com 4 instâncias em um Teste, o dano seria (119 - 67) x 2 + 67 = 171. O BD é 171 - 16,5 = 154,5, ou seja, 155, que passa dos 150 de três Escalas S, mas cabe nos 200 da quarta Escala: a ficha diz "Grau 10 + 155". O dano líquido é 2,6 x (171,5 - 67) = 271,7, e o Índice é 0,5 x (271,7 ÷ 135) = 1,01. É o limite recomendado, e um PDJ de 339 PVs morre com duas instâncias.

## 8. Montando Encontros

Cada monstro tem um Valor de Encontro em relação ao NV do grupo. Um monstro do mesmo NV do grupo vale 1. Cada NV acima multiplica o valor por cerca de 1,25, e cada NV abaixo divide por 1,25. Isso já considera que um monstro de NV mais alto acerta mais e é acertado menos. Acima do NV 20, o crescimento é menor (a última coluna).

|NV do monstro menos NV do grupo|Monstro até NV 20|Monstro acima do NV 20, grupo de NV 16 a 20|Grupo de NV 21 a 30|
|---|---|---|---|
|-6|0,25|-|0,45|
|-5|0,3|-|0,5|
|-4|0,4|-|0,6|
|-3|0,5|-|0,7|
|-2|0,65|-|0,8|
|-1|0,8|-|0,9|
|0|1|-|1|
|+1|1,25|1,15|1,15|
|+2|1,5|1,35|1,25|
|+3|1,8|1,6|1,45|
|+4|2,25|1,8|1,6|
|+5|2,75|2,05|1,85|
|+6|3,4|2,4|2,1|

- Para grupos de NV 20 ou menos contra monstros de NV 20 ou menos, use a coluna Monstro até NV 20.
- Grupos mistos: use o NV médio, arredondado para cima.
- Monstros mais de 6 NVs abaixo do grupo praticamente não ameaçam e servem de ambientação. No grupo de NV 21 a 30, monstros 6 ou mais NVs abaixo ainda ameaçam um pouco (0,45, contra 0,25 até o NV 20).
- Monstros de NV fracionário valem uma fração do valor de um monstro de NV 1 contra aquele grupo, e valem pouco para grupos de NV 4 ou mais:

|NV do grupo|1/8|1/4|1/2|
|---|---|---|---|
|1|0,12|0,25|0,5|
|2|0,08|0,16|0,32|
|3|0,06|0,11|0,22|
|5|0,03|0,06|0,12|
|10|0,01|0,02|0,03|

### Dificuldade

Some o valor de todos os monstros para obter o Valor do Encontro. A dificuldade cresce com o quadrado, porque um monstro a mais aumenta o dano e também o tempo para derrotar o conjunto. Para 4 PDJs:

|Dificuldade|Soma dos valores|Drenagem de recursos|Conta como|
|---|---|---|---|
|Muito Fácil|0,5|5%|um quarto de Encontro mediano|
|Fácil|0,7|10%|meio Encontro mediano|
|Mediano|1|20%|1 Encontro mediano|
|Difícil|1,4|40%|2 Encontros medianos|
|Muito Difícil|2|80%|4 Encontros medianos|

O orçamento do dia é de 4 Encontros medianos, por exemplo 4 Medianos, ou 2 Medianos, 1 Difícil e 1 Fácil. Descansos Curtos devolvem recursos, e o Mestre pode somar mais Encontros ao dia na mesma medida.

- Tamanho do grupo: para k PDJs, multiplique as somas da tabela por k ÷ 4 (3 PDJs: 0,75; 5 PDJs: 1,25).
- Exemplos: 4 PDJs de NV 5 contra 1 monstro de NV 7 (+2, valor 1,5) é um Encontro um pouco acima do Difícil. Contra 2 monstros de NV 3 (-2, valor 0,65 cada, 1,3 no total), é um Encontro entre Mediano e Difícil. 4 PDJs de NV 25 contra 1 monstro de NV 27 (+2, valor 1,25 na coluna do grupo de NV 21 a 30) é um Encontro entre Mediano e Difícil.
- Criaturas Lendárias: valem 2 (Muito Difícil) para um grupo do mesmo NV.
- Chefes sozinhos: um monstro único gasta só 3 Ações e 1 Reação por Rodada contra 4 PDJs. Para não ficar sem ameaça, dê a ele Reações extras, um Turno extra por Rodada ou Habilidades com várias instâncias (com a fórmula do passo 3). Cuidado com muitos golpes pequenos: eles perdem para a Resistência.

## 9. Pontos para Testar

- Níveis baixos: o NV 1 usa as âncoras do PDJ (CA 18, BA 5, 9 PVs e 8 de dano por Turno, com Grau 3 e +2 de BD), e o monstro de NV 1 sai com 130 PVs, CA 13 e BA 10. Vale conferir em mesa se o grupo derruba esse monstro em cerca de 4 Rodadas, já que os 4 PDJs somam apenas 36 PVs. O BA do monstro (10) supõe 65% de acerto contra a CA média de 18.
- Saltos de poder: o salto extra de PVs no NV 14 (cerca de 8%, diminuindo até o NV 20) é um palpite. Se os PDJs do NV 14 passarem fácil pelos monstros, aumente o salto, e, se sofrerem demais, diminua. Os NVs 1, 2, 6 e 10 também têm saltos menores, que a curva suave não mostra.
- Itens: a curva do PDJ típico segue a coluna Tier do Item (Grau da Arma igual ao Tier). Se o Mestre der menos Pedras de Aprimoramento do que o previsto, os PDJs ficam mais fracos que a tabela, e os monstros, mais fortes do que o NV indica. Depois do NV 20, os itens não crescem mais (Grau 10 e CA +10 já são os tetos), e todo o ganho dos PDJs vem das Escalas, do BP e das Habilidades. Itens Especiais não entram na conta: se o grupo tiver muitos, aumente o dano e a Resistência dos monstros em uns 10% no NV 30.
- Treino e Atributo típico: a divisão entre Treino e Degraus de Escala é uma escolha de apresentação. Se os monstros ficarem fracos ou fortes demais em BA e CA, mexa no Treino, e não nas Escalas.
- Acertos por Rodada: a progressão de 1,2 a 1,95 é uma estimativa de quando as Habilidades anulam as Penalidades de Ataque (Requisitos de Atributos de 5 e 10 em Destreza ou Força). As chances da Tabela 2 supõem que o monstro sempre ataca nas 3 Ações. Vale conferir em mesa se monstros com Ataques e Habilidades misturados ficam no NV esperado.
- Instâncias: um Teste com várias instâncias é tudo ou nada. Se isso deixar o combate imprevisível demais, limite a 3 instâncias por Teste abaixo do NV 17. Vale testar também se o dano em muitas instâncias pequenas cai demais contra PDJs com Resistência acima da típica.
- Build focada: uma Escala S em um Atributo 20 dá +50 de BD (Arma) ou +50 de Resistência Física (Armadura). Um PDJ que ponha os 10 PAs novos depois do NV 20 no Atributo da Arma passa de 138 para cerca de 210 de dano por acerto, bem acima do típico. Se isso acontecer na mesa, os monstros vão cair mais rápido do que a tabela prevê.
- Distribuição dos PAs: a premissa é um terço dos PAs novos em cada parte (Constituição, Arma e Armadura). Mais PAs em Constituição aumentam o N, e menos o diminuem.
- BD máximo: com a quarta Escala, o limite sobe para 200 e o golpe único só fica abaixo do orçamento a partir do NV 25 (Tabela 3). Se isso incomodar, dê a monstros desse tipo um multiplicador, em vez de mais Escalas.
- Custos de controle e efeitos especiais: são palpites. Vale jogar alguns Encontros e ajustar.
- Dano Mágico: a cobertura de 0,35 do Dano Mágico (Apêndice) deve ser revista quando o rascunho definir os valores típicos de Resistência Mágica.

## 10. Resumo dos Valores no NV 20

| Valor                                               | NV 20         |
| --------------------------------------------------- | ------------- |
| PVs Máximos de um PDJ / do grupo                    | 193,5 / 774   |
| Dano líquido do monstro por Rodada ao grupo         | 77            |
| Dano bruto do monstro por Rodada, alvo único / área | 127 / 277     |
| Dano por Ataque de um PDJ / por Rodada              | 111,5 / 217,5 |
| PVs do monstro mediano                              | 3.480         |
| CA típica / máxima                                  | 50 / 55       |
| BA típico / máximo                                  | 42 / 47       |
| CA / BA do monstro                                  | 50 / 42       |
| CD típica / Mod. médio das Salvaguardas             | 36 / +1       |
| Fator cura:dano                                     | 1 \| 2        |