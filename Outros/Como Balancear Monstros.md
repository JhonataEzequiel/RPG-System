Este documento ensina a criar monstros balanceados com contas simples, que cabem em uma calculadora de bolso. Os números são os mesmos do rascunho de Balanceamento (por exemplo, no NV 20: CA 50, BA 42, 193,5 PVs por PDJ). De onde as tabelas saem está no Apêndice, e o Mestre não precisa lê-lo.

## 1. A Ideia em um Minuto

- Um monstro de NV X é um desafio mediano para 4 PDJs de NV X. Ele leva 4 Rodadas para cair e drena 20% dos recursos do grupo, que equivalem a 10% dos PVs Máximos do grupo por Rodada.
- O dia padrão tem 4 Encontros medianos. A quantidade de Descansos Curtos fica a critério do Mestre.
- Todo monstro tem duas metades: **PVs** (quanto tempo demora para cair) e **Dano** (quanto machuca por Rodada). O que define o NV é o produto das duas. Um monstro com o triplo dos PVs e um terço do dano tem o mesmo NV de um equilibrado.
- Por isso, **defesas extras gastam PVs** (CA alta, Resistências) e **controle e efeitos especiais gastam dano**. O passo a passo da seção 3 faz exatamente isso, e a seção 5 confere o resultado.

## 2. Tabelas

### Níveis fracionários

Um monstro de NV 1 vale 4 PDJs de NV 1. Os Níveis fracionários são frações dele:

|NV|Equivale a|
|---|---|
|1/8|meio PDJ de NV 1|
|1/4|um PDJ de NV 1|
|1/2|dois PDJs de NV 1|
|1|quatro PDJs de NV 1 (um Encontro mediano)|

Nos Níveis fracionários, os PVs, os PMs e o dano líquido são multiplicados pela fração (as Tabelas 1 e 2 já trazem isso). A CA, o BA e a CD são as do NV 1, e o BP das Salvaguardas é 2 (Nível 0 + 2). O Mestre pode baixar a CA de criaturas frágeis em até 3 pontos, e o ajuste entra na conta do Fator de Defesa (seção 4).

### Tabela 1 - Estatísticas base

Copie a linha do NV escolhido. Todos os valores são para um monstro sem Resistências, contra 4 PDJs típicos do mesmo NV.

As Salvaguardas do monstro seguem a regra dos PDJs (Capítulo 1.5): **Modificador do Atributo + BP**. O BP delas é o Nível + 2, ou seja, o da coluna BP, e 2 nos NVs fracionários. A coluna Mod. médio é a média dos sete Modificadores esperada para o NV, e serve de régua para o Fator de Defesa (seção 4).

|NV|BP|CA|BA|PVs|PMs|CD|Mod. médio|
|---|---|---|---|---|---|---|---|
|1/8|3|14|11|25|2|14|-2|
|1/4|3|14|11|55|3|14|-2|
|1/2|3|14|11|110|5|14|-2|
|1|3|14|11|210|9|14|-3|
|2|4|16|12|260|15|15|-3|
|3|5|18|14|330|20|16|-2|
|4|6|19|16|400|30|18|-2|
|5|7|22|17|500|35|19|-2|
|6|8|23|19|590|45|20|-2|
|7|9|25|20|700|50|21|-2|
|8|10|27|22|820|60|22|-1|
|9|11|29|24|950|70|23|-1|
|10|12|31|25|1.130|80|25|-1|
|11|13|33|27|1.280|90|26|-1|
|12|14|35|29|1.450|100|27|-1|
|13|15|37|30|1.630|110|28|0|
|14|16|38|32|1.820|120|29|0|
|15|17|41|33|2.080|130|30|0|
|16|18|42|35|2.300|140|31|0|
|17|19|44|37|2.540|150|33|0|
|18|20|46|38|2.800|170|34|+1|
|19|21|48|40|3.090|180|35|+1|
|20|22|50|42|3.480|190|36|+1|

### Tabela 2 - Dano

- **Dano líquido por Rodada (N)**: o dano que o monstro deve causar ao grupo por Rodada, depois de subtrair a Resistência.
- **R dos PDJs**: a Resistência Física típica dos PDJs. Cada instância de dano paga R separadamente.
- **Dano por acerto**: o dano de cada acerto para entregar N, caso o monstro faça 1, 2 ou 3 Ataques por Rodada (Papel Equilibrado). Os Ataques acertam 65% das vezes (BA da Tabela 1).
- **Dano por alvo em área**: o dano em cada alvo de uma Habilidade de área, em que a Salvaguarda reduz o dano à metade no sucesso e o monstro atinge 4 alvos.
- **Teto por instância**: nenhuma instância de dano passa disso, para não chegar perto da Morte Direta.

|NV|Dano líquido por Rodada (N)|R dos PDJs|Dano por acerto com 1 Ataque|Dano por acerto com 2 Ataques|Dano por acerto com 3 Ataques|Dano por alvo em área|Teto por instância|
|---|---|---|---|---|---|---|---|
|1/8|0,5|2|2,8|2,4|2,3|2,2|14|
|1/4|0,9|2|3,4|2,7|2,5|2,3|14|
|1/2|1,8|2|4,8|3,4|2,9|2,6|14|
|1|3,7|2|7,7|4,8|3,9|3,2|14|
|2|6,1|3|12,4|7,7|6,1|5,0|23|
|3|8,6|4|17,2|10,6|8,4|6,8|32|
|4|11,3|5|22,4|13,7|10,8|8,6|42|
|5|14,4|7|29,2|18,1|14,4|11,6|54|
|6|17,4|9|35,8|22,4|17,9|14,6|65|
|7|20,5|11|42,5|26,8|21,5|17,6|77|
|8|23,8|12|48,6|30,3|24,2|19,7|89|
|9|27,2|14|55,8|34,9|27,9|22,8|102|
|10|31,4|17|65,3|41,2|33,1|27,1|118|
|11|35,1|20|74,0|47,0|38,0|31,3|132|
|12|39,0|22|82,0|52,0|42,0|34,6|146|
|13|43,0|25|91,2|58,1|47,1|38,9|161|
|14|47,1|27|99,5|63,2|51,2|42,2|177|
|15|52,4|32|112,6|72,3|58,9|48,9|197|
|16|56,9|35|122,5|78,8|64,2|53,4|213|
|17|61,5|38|132,6|85,3|69,5|57,8|231|
|18|66,2|41|142,8|91,9|74,9|62,4|248|
|19|71,1|45|154,4|99,7|81,5|67,9|267|
|20|77,4|50|169,1|109,5|89,7|75,0|290|

### Tabela 3 - Faixas de Resistência

Uma Resistência vale em proporção ao dano por acerto dos PDJs, e não em valor absoluto: a mesma Resistência 20 que praticamente anula um PDJ de NV 5 é só um desconto de 44% no NV 10. Por isso, escolha a Resistência por faixa. A tabela mostra o valor em pontos de cada faixa em cada NV.

|NV|Leve (20%)|Média (40%)|Alta (60%)|Máxima (80%)|
|---|---|---|---|---|
|1/8|2|4|7|9|
|1/4|2|4|7|9|
|1/2|2|4|7|9|
|1|2|4|7|9|
|2|3|5|8|10|
|3|3|6|10|13|
|4|4|8|11|15|
|5|5|9|14|18|
|6|5|11|16|22|
|7|6|12|19|25|
|8|7|14|21|28|
|9|8|16|23|31|
|10|9|18|27|36|
|11|10|20|30|40|
|12|11|22|33|44|
|13|12|24|37|49|
|14|13|26|40|53|
|15|15|30|44|59|
|16|16|32|48|64|
|17|17|35|52|70|
|18|19|38|56|75|
|19|20|40|61|81|
|20|22|45|67|90|

Resistências na faixa Máxima já são o limite: acima disso, o monstro trava o combate. Valores entre faixas usam a faixa mais próxima.

## 3. Passo a Passo

1. **NV e Papel**: escolha o NV e um Papel (tabela a seguir). Copie a linha da Tabela 1 (CA, BA, PVs, PMs, CD e Mod. médio).
    
2. **PVs**: multiplique os PVs da Tabela 1 pelo fator de PVs do Papel.
    
3. **Dano**: pegue o N da Tabela 2 e multiplique pelo fator de dano do Papel. Isso é o seu orçamento de dano líquido. O monstro tem 3 Ações por Rodada, então meça o orçamento pela Rodada em que ele só ataca (um Ataque de Uma Ação são 3 Ataques por Rodada). Para cada Ataque, o dano por acerto é:
    
    **dano por acerto = orçamento ÷ (0,65 × quantidade de Ataques por Rodada) + R**
    
    Para um dano em área com Salvaguarda que reduz à metade, o dano por alvo é **orçamento ÷ 3,1 + R**. Se a Salvaguarda nega o efeito, use ÷ 2,2.
    
4. **Defesas e extras**: se o monstro tiver CA diferente da tabela, Atributos que deixem a média dos Modificadores fora do Mod. médio, Resistências, Fraquezas, controle ou efeitos especiais, olhe a seção 4. Defesas reduzem os PVs, e controle e efeitos reduzem o dano. Ou seja, divida os PVs pelo Fator de Defesa e o orçamento de dano pelo Fator de Extras, e só depois refaça a fórmula do passo 3.
    
5. **Conferência**: calcule o Índice de Poder (seção 5). Ele deve ficar entre 0,8 e 1,25.
    
6. **Ficha**: escreva a ficha no Layout de Monstros. Arredonde os PVs para o múltiplo de 5 mais próximo.
    

Regras de apoio:

- Os Ataques do monstro não sofrem Penalidades de Ataque. A conta já considera isso.
- Se o BA do monstro for maior que o da tabela, a chance de acerto sobe 0,05 por ponto (troque o 0,65 da fórmula). Cada ponto de BA vale cerca de 8% de dano.
- Nenhuma instância de dano passa do teto por instância.
- Um monstro conjurador tem os PMs da Tabela 1, e os custos de Mana de um Encontro não passam disso.
- A razão entre PVs e dano nunca passa de 2 para cima nem para baixo do perfil equilibrado. Fora disso, o ritmo do combate muda (cai em uma Rodada, ou arrasta sem ameaça).

### Papéis

|Papel|Fator de PVs|Fator de dano|Descrição|
|---|---|---|---|
|Equilibrado|x1|x1|Cai em 4 Rodadas e bate na mesma medida.|
|Canhão de Vidro|x0,5|x2|Cai rápido e bate forte. É o limite de fragilidade.|
|Muralha|x2|x0,5|Demora para cair e bate pouco. É o limite de resistência.|
|Enxame|x1|x1|Muitos Ataques pequenos. Use a mesma fórmula com mais Ataques por Rodada: o dano por acerto sobe sozinho por causa do R.|
|Controlador|x1|x0,6|Parte do orçamento vai para Condições (seção 4).|
|Conjurador|x0,8|x1|Usa Magias e Habilidades com Mana.|

## 4. Preço dos Extras

Cada extra multiplica o Poder do monstro por um fator. **Fator de Defesa** é o produto dos fatores de CA, Salvaguardas, Resistência, Fraqueza e outros PVs. **Fator de Extras** é 1 mais a soma das porcentagens de controle e de efeitos especiais.

### CA fora da tabela

|CA menos a da tabela|-4|-3|-2|-1|+1|+2|+3|+4|+5|+6|
|---|---|---|---|---|---|---|---|---|---|---|
|Fator|0,76|0,81|0,87|0,93|1,08|1,18|1,30|1,44|1,62|1,86|

### Resistências e Fraquezas

Escolha a faixa na Tabela 3 e leia o fator. Resistências de tipos diferentes se multiplicam entre si.

|Resistência|Leve|Média|Alta|Máxima|
|---|---|---|---|---|
|Dano Físico (Cortante, Perfurante e de Impacto juntos)|1,14|1,32|1,56|1,92|
|Dano Mágico (todos os tipos)|1,08|1,16|1,27|1,39|
|Um tipo de Dano Físico|1,05|1,11|1,18|1,25|
|Todos os tipos|1,25|1,67|2,50|evite|

|Fraqueza|Leve|Média|Alta|Máxima|
|---|---|---|---|---|
|Dano Físico|0,89|0,81|0,74|0,68|
|Dano Mágico|0,93|0,88|0,83|0,78|
|Um tipo de Dano Físico|0,95|0,91|0,87|0,83|
|Todos os tipos|0,83|0,71|0,63|0,56|

- **Imunidade**: Dano Físico x2,2; Dano Mágico x1,5; um tipo de Dano Físico x1,3. Imunidade a todos os tipos não existe.
- **Um tipo específico de Dano Mágico**: Resistência, Fraqueza ou Imunidade a um único tipo Elemental, Luminoso, Sombrio, Ácido, Venenoso, Psíquico ou Sanguíneo vale no máximo x1,08, então pode ser ignorada na conta (mas vale na ambientação). Se o grupo for todo de fogo, por exemplo, trate Dano Ígneo como Dano Mágico.
- **Regeneração**: some 3 vezes o valor por Rodada aos PVs. Cura única e PVs Temporários: some o valor curado aos PVs.
- **Imune a todas as Condições Negativas**: x1,1.
- **Salvaguardas acima ou abaixo da média**: some os sete Modificadores do monstro, divida por 7 e compare com o Mod. médio da Tabela 1. Cada ponto de diferença (arredondado) vale cerca de 1% dos PVs, ou seja, o fator é 1 + 0,01 x diferença. Por exemplo, um monstro de NV 5 (Mod. médio -2) com média de Modificadores +0,14 está 2 pontos acima, e o fator é 1,02.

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
|Voo ou Deslocamento muito superior (contra grupo sem Ataques à Distância)|+15%|
|Invisível ou Furtivo à vontade|+10%|
|Teletransporte curto sem custo|+5%|
|Reação extra por Rodada|+5%|
|Imune a Ataques Corpo a Corpo ou a Ataques à Distância|+25%|

## 5. Conferindo um Monstro

O **Índice de Poder** compara o monstro com a tabela do NV dele:

**Índice = (PVs ÷ PVs da Tabela 1) x Fator de Defesa x (dano líquido ÷ N da Tabela 2) x Fator de Extras**

O dano líquido é o dano que realmente chega, depois da Resistência dos PDJs, em uma Rodada em que o monstro gasta as 3 Ações:

- **Ataque**: 0,65 x (dano - R), para cada Ataque.
- **Área com Salvaguarda que reduz à metade**: 3,1 x (dano por alvo - R). Se a Salvaguarda nega o efeito, use 2,2.
- **Dano Contínuo**: cada instância dentro das 4 Rodadas conta (dano - R), sem chance de erro. Dano Contínuo pequeno quase não vale nada contra Resistência.
- **Habilidades com limite de usos**: conte só as vezes em que elas serão usadas em um Encontro (4 Rodadas).
- O dano mínimo de uma instância é 1 (Capítulo 1.7).

O mais importante é que **cada instância de dano paga a Resistência separadamente**. Um monstro que bate pouco e muitas vezes vale muito menos do que parece.

|Índice|O que fazer|
|---|---|
|0,8 a 1,25|Está no NV certo.|
|Abaixo de 0,8|Está fraco. Aumente os PVs ou o dano, ou desça um NV.|
|Acima de 1,25|Está forte. Reduza os PVs ou o dano, ou suba um NV.|

Para achar o NV de um monstro que já existe, escolha um NV de partida e calcule o Índice. Se ele passar de 1,25 ou ficar abaixo de 0,8, troque o NV e refaça a conta com a linha do novo NV, porque a régua muda. Para saber quanto pular, cada NV a mais multiplica o Poder por cerca de 1,75 entre os NVs 1 e 5, 1,4 entre os 5 e 10, 1,25 entre os 10 e 15 e 1,2 entre os 15 e 20. Se a conta oscilar entre dois NVs, o monstro vale o meio-termo, e o NV final arredonda para cima.

## 6. Exemplos

Todos os monstros a seguir são NV 5 (CA 22, BA 17, PVs 500, N 14,4, R 7, BP 7). Os exemplos B a E têm a média dos Modificadores igual ao Mod. médio, então as Salvaguardas não mudam o Fator de Defesa deles.

**A) Brutamontes, o equilibrado.** PVs 500. Ele ataca 3 vezes por Rodada com uma Maçada de Uma Ação, então o dano por acerto é o da Tabela 2 (14,4). Escrito em Grau, fica Grau 4 + 9 (14,5). O dano líquido é 3 x 0,65 x (14,5 - 7) = 14,6. Os Modificadores dele (+2, -1, +3, 0, -2, 0, -1) dão as Salvaguardas +9, +6, +10, +7, +5, +7 e +6 (Modificador + BP 7). A média dos Modificadores é +0,14, 2 pontos acima do Mod. médio do NV 5 (-2), então o fator das Salvaguardas é 1,02. O Índice é (500 ÷ 500) x 1,02 x (14,6 ÷ 14,4) = 1,03. É NV 5.

**B) Guardião de Adamantina, defesa pesada.** Resistência Física Máxima (18 pontos, x1,92) e CA 26 (+4, x1,44). O Fator de Defesa é 1,92 x 1,44 = 2,76, então os PVs são 500 ÷ 2,76 = 180. Com o mesmo ataque do Brutamontes, é NV 5. Se ele tivesse 250 PVs, o Índice seria 250 ÷ 500 x 2,76 = 1,38, e ele valeria NV 6. A defesa compensa a perda de PVs, mas só enquanto a Resistência for proporcional ao dano dos PDJs: lançado contra um grupo de NV 10, a mesma Resistência 18 já seria só a faixa Leve.

**C) Canhão de Vidro.** PVs 250 (x0,5) e orçamento de dano 28,8 (x2). Com 1 Ataque por Rodada: 28,8 ÷ 0,65 + 7 = 51 de dano por acerto, que cabe no teto de 54. Em Grau, Grau 5 + 45. Mesmo NV com metade dos PVs e o dobro do dano, que é o limite recomendado.

**D) Enxame.** PVs 500 e 6 Ataques por Rodada. A fórmula dá 14,4 ÷ (0,65 x 6) + 7 = 10,7 por acerto. Se o Mestre improvisasse 6 Ataques de 9, o dano líquido seria 6 x 0,65 x (9 - 7) = 7,8, o Índice 0,54, e o monstro cairia um NV, apesar de parecer mais perigoso no papel.

**E) Controle.** Um monstro NV 5 com Incapacitado por 2 Rodadas em 2 alvos, uma vez por Encontro, tem Fator de Extras 1,14. O orçamento de dano cai de 14,4 para 14,4 ÷ 1,14 = 12,6.

## 7. Montando Encontros

Cada monstro tem um **Valor de Encontro** em relação ao NV do grupo. Um monstro do mesmo NV do grupo vale 1. Cada NV acima multiplica o valor por cerca de 1,25, e cada NV abaixo divide por 1,25. Isso já considera que um monstro de NV mais alto acerta mais e é acertado menos.

|NV do monstro menos NV do grupo|-6|-5|-4|-3|-2|-1|0|+1|+2|+3|+4|+5|+6|
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
|Valor do monstro|0,25|0,3|0,4|0,5|0,65|0,8|1|1,25|1,5|1,8|2,25|2,75|3,4|

Monstros mais de 6 NVs abaixo do grupo praticamente não ameaçam, e servem de ambientação. Monstros de NV fracionário valem uma fração do valor de um monstro de NV 1 contra aquele grupo, e valem pouco para grupos de NV 4 ou mais:

|NV do grupo|1/8|1/4|1/2|
|---|---|---|---|
|1|0,12|0,25|0,5|
|2|0,08|0,16|0,32|
|3|0,06|0,11|0,22|
|5|0,03|0,06|0,12|
|10|0,01|0,02|0,03|

**Valor do Encontro**: some o valor de todos os monstros. A dificuldade cresce com o quadrado, porque um monstro a mais aumenta o dano e também o tempo para derrotar o conjunto. Para 4 PDJs:

|Dificuldade|Soma dos valores|Drenagem de recursos|Conta como|
|---|---|---|---|
|Fácil|0,7|10%|meio Encontro mediano|
|Mediano|1|20%|1 Encontro mediano|
|Difícil|1,4|40%|2 Encontros medianos|
|Mortal|2|80%|4 Encontros medianos|

O orçamento do dia é de 4 Encontros medianos, por exemplo 4 Medianos, ou 2 Medianos, 1 Difícil e 1 Fácil. Descansos Curtos devolvem recursos, e o Mestre pode somar mais Encontros ao dia na mesma medida.

- **Tamanho do grupo**: para k PDJs, multiplique as somas da tabela por k ÷ 4 (3 PDJs: 0,75; 5 PDJs: 1,25).
- **Exemplo**: 4 PDJs de NV 5 contra 1 monstro de NV 7 (+2, valor 1,5) é um Encontro um pouco acima do Difícil. Contra 2 monstros de NV 3 (-2, valor 0,65 cada, 1,3 no total), é um Encontro Mediano a Difícil.
- **Criaturas Lendárias**: valem 2 (Mortal) para um grupo do mesmo NV.
- **Chefes sozinhos**: um monstro único gasta só 3 Ações e 1 Reação por Rodada contra 4 PDJs. Para não ficar sem ameaça, dê a ele Reações extras, um Turno extra por Rodada ou vários Ataques pequenos (com a fórmula do passo 3, sem exagerar na quantidade de Ataques, por causa do R).

## 8. Pontos para Testar

- **Níveis baixos**: o modelo gera um PDJ de NV 1 com 9 PVs e um monstro de NV 1 com 210 PVs. Isso vem das premissas do rascunho (Grau 5 e duas Armas já no NV 1). Se for demais, reduza o fator de BD das Armas no começo.
- **Acertos por Rodada**: a progressão de 1,2 a 1,95 acertos do PDJ é uma estimativa de quando as Habilidades anulam as Penalidades de Ataque.
- **Custos de controle e efeitos especiais**: são palpites. Vale jogar alguns Encontros e ajustar.
- **Dano Mágico**: a cobertura de 0,35 do Dano Mágico deve ser revista quando o rascunho definir os valores típicos de Resistência Mágica.
- **Acima do NV 20**: ainda não coberto. O BP e o LA continuam crescendo (Capítulo 2.1), então dá para estender as tabelas com o mesmo modelo.

## Apêndice - De Onde Vêm os Números

Esta parte serve apenas para refazer as tabelas caso uma premissa mude. Ela usa um PDJ típico, cujos valores no NV 20 batem com o rascunho de Balanceamento. Os números são médias suavizadas, sem os degraus dos Níveis em que se ganha 2 PAs.

- **PAs**: PA = 6 + NV + ⌊NV/5⌋. No NV 20 são 30 PAs, divididos em três partes iguais (Constituição, Atributo da Arma e Atributo da Armadura). Cada Escala avança PA/6 degraus.
- **Rank médio das Escalas**: r = 1 + 4 x (NV - 1) / 19, de D (1) a S (5).
- **PVs do PDJ**: 8 + c + (NV - 1) x (4,5 + c), com c = PA/6.
- **CA do PDJ**: 10 + BP + PA/4 + Armadura + 0,15 x NV, com Armadura = 4 + 3 x (NV - 1)/19.
- **BA do PDJ**: BP + PA/3 + NV/2.
- **Dano por acerto do PDJ (H)**: média do Grau + 3 x r x PA/6 + NV. O Grau segue o recomendado de Armas por Nível (5 + NV/4, teto 10), suavizado entre as faixas.
- **Acertos por Rodada do PDJ**: 1,2 + 0,75 x (NV - 1)/19.
- **R (Resistência Física típica)**: 2 x r x PA/6.
- **N (dano líquido do monstro)**: 10% x 4 x PVs do PDJ. É o orçamento da Tabela 2.
- **PVs do monstro**: 4 Rodadas x 4 PDJs x acertos por Rodada x H.
- **CA do monstro**: BA do PDJ + 8. **BA do monstro**: CA do PDJ - 8. Assim os dois lados acertam 65% das vezes.
- **CD**: 8 + BP + (3 + 0,15 x NV), que falha cerca de 55% das vezes contra as Salvaguardas dos PDJs. **Salvaguarda média dos PDJs**: BP + PA/6 - 4, arredondada. O **Mod. médio** da Tabela 1 é essa Salvaguarda menos o BP das Salvaguardas (Nível + 2, ou 2 nos NVs fracionários).
- **Poder**: PVs efetivos x dano líquido esperado por Rodada. O Poder de referência de cada NV é PVs da Tabela 1 x N da Tabela 2.
- **Cobertura das Resistências** (parte do dano dos PDJs que cada tipo atinge, usada na Tabela de fatores da seção 4): todos os tipos 1,00; Dano Físico 0,60; Dano Mágico 0,35; um tipo de Dano Físico 0,25; um Dano Elemental 0,08; Luminoso ou Sombrio 0,05; Ácido, Venenoso, Psíquico ou Sanguíneo 0,03. O fator de uma Resistência é 1 ÷ (1 - cobertura x R/H), e o de uma Fraqueza é 1 ÷ (1 + cobertura x W/H).
- **Valor de Encontro (interno)**: a Ameaça é w = raiz quadrada de (Poder ÷ 774). O valor da seção 7 é w do monstro ÷ w do grupo x raiz de ((0,65 + 0,05 x Δ) ÷ (0,65 - 0,05 x Δ)), em que Δ é a diferença de NV, em média sobre os NVs 4 a 18. A Ameaça nunca é mostrada ao Mestre nem aos jogadores, e por isso não aparece em nenhuma tabela do Guia dos Monstros.

### Tabela de referência do PDJ típico

|NV|PVs|CA|BA|H|Acertos por Rodada|Dano por Rodada|R|
|---|---|---|---|---|---|---|---|
|1|9|19|6|11|1,20|13|2|
|2|15|20|8|13|1,24|17|3|
|3|20|22|10|16|1,28|21|4|
|4|30|24|11|19|1,32|25|5|
|5|35|25|14|23|1,36|31|7|
|6|45|27|15|27|1,40|37|9|
|7|50|28|17|31|1,44|44|11|
|8|60|30|19|35|1,48|51|12|
|9|70|32|21|39|1,52|59|14|
|10|80|33|23|45|1,56|70|17|
|11|90|35|25|50|1,59|80|20|
|12|100|37|27|55|1,63|91|22|
|13|110|38|29|61|1,67|102|25|
|14|120|40|30|66|1,71|114|27|
|15|130|41|33|74|1,75|130|32|
|16|140|43|34|80|1,79|144|35|
|17|150|45|36|87|1,83|159|38|
|18|170|46|38|94|1,87|175|41|
|19|180|48|40|101|1,91|193|45|
|20|190|50|42|112|1,95|217|50|

### Sistemas consultados

As descrições são de memória e vale conferir nos livros antes de citar.

- **D&D 5e**: o Nível de Desafio é a média entre um CR defensivo e um ofensivo, e a Resistência vira PVs efetivos por multiplicador. Aproveitamos os PVs efetivos e o ajuste de CA, mas trocamos a média por um produto, porque com a média um monstro de PVs extremos e dano baixo ficaria em um Nível errado.
- **Pathfinder 2e**: orçamento de Encontro por dificuldade para 4 PDJs e valor por diferença de Nível, de -4 a +4. A ideia virou a tabela da seção 7.
- **Lanchester (modelo de atrito)**: o dano total sofrido em um combate é proporcional ao produto do tempo que o grupo leva para vencer e do dano por Rodada do inimigo. Isso justifica Poder = PVs x dano e a soma ao quadrado da seção 7.