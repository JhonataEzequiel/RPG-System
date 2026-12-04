Este documento ensina a criar monstros balanceados com contas simples, que cabem em uma calculadora de bolso. Os números batem com o rascunho de Balanceamento (por exemplo, no NV 20: CA 50, BA 42, 193,5 PVs por PDJ; e, no NV 1: CA 18, BA 5, 9 PVs e 8 de dano por Turno, conforme as Considerações Sobre o Balanceamento de PDJs). De onde as tabelas saem está no Apêndice, e o Mestre não precisa lê-lo. Os Níveis 21 a 30 estão em "Como Balancear Monstros Além do NV 20".

## 1. A Ideia em um Minuto

- Um monstro de NV X é um desafio mediano para 4 PDJs de NV X. Ele leva 4 Rodadas para cair e drena 20% dos recursos do grupo, que equivalem a 10% dos PVs Máximos do grupo por Rodada.
- O dia padrão tem 4 Encontros medianos. A quantidade de Descansos Curtos fica a critério do Mestre.
- Todo monstro tem duas metades: **PVs** (quanto tempo demora para cair) e **Dano** (quanto machuca por Rodada). O que define o NV é o produto das duas. Um monstro com o triplo dos PVs e um terço do dano tem o mesmo NV de um equilibrado.
- Por isso, **defesas extras gastam PVs** (CA alta, Resistências) e **controle e efeitos especiais gastam dano**. O passo a passo da seção 3 faz exatamente isso, e a seção 5 confere o resultado.
- O dano, o BA e a CA do monstro vêm de **Escalas ocultas**, ligadas aos Atributos dele (seção 3). O jogador e o Mestre nunca veem as Escalas: a ficha traz só o resultado, como "Grau 6 + 12".

## 2. Tabelas

### Níveis fracionários

Um monstro de NV 1 vale 4 PDJs de NV 1. Os Níveis fracionários são frações dele:

|NV|Equivale a|
|---|---|
|1/8|meio PDJ de NV 1|
|1/4|um PDJ de NV 1|
|1/2|dois PDJs de NV 1|
|1|quatro PDJs de NV 1 (um Encontro mediano)|

Nos Níveis fracionários, os PVs, os PMs e o dano líquido são multiplicados pela fração (as Tabelas 1 e 2 já trazem isso). A CA, o BA e a CD são as do NV 1, e o BP das Salvaguardas é 2 (Nível 0 + 2). Os Níveis fracionários não reduzem a CA nem o BA de forma substancial (CA 13 e BA 10, os do NV 1): a diferença de poder entre eles vem dos PVs e do dano, para que os monstros de Nível baixo não fiquem todos parecidos. Mesmo assim, o Mestre pode baixar a CA de criaturas frágeis em até 3 pontos (e o BA, com moderação), e o ajuste entra na conta do Fator de Defesa (seção 4) e na chance de acerto (Tabela 2).

### Tabela 1 - Estatísticas base

Copie a linha do NV escolhido. Todos os valores são para um monstro sem Resistências, contra 4 PDJs típicos do mesmo NV.

As Salvaguardas do monstro seguem a regra dos PDJs (Capítulo 1.5): **Modificador do Atributo + BP**. O BP delas é o Nível + 2, ou seja, o da coluna BP, e 2 nos NVs fracionários. A coluna Mod. médio é a média dos sete Modificadores esperada para o NV, e serve de régua para o Fator de Defesa (seção 4).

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

**Saltos de poder**: o Limite de Atributo libera um novo valor par de Atributo, e com ele mais um ponto de Modificador e de Escala, nos NVs 1, 2, 6, 10 e 14. O NV 14 é o salto mais forte, porque libera as Habilidades que pedem 10 de Atributo. Por isso, os PVs da Tabela 1 dão um salto extra no NV 14: eles ficam cerca de 8% acima da curva suave, e esse excesso diminui aos poucos até sumir no NV 20. O valor é um exemplo, e não uma regra exata.

### Tabela 2 - Chance de acerto

Cada Teste de Ataque do monstro sofre as Penalidades de Ataque do Capítulo 1.6, mas elas diminuem com o Nível: a primeira (-5) deixa de valer no NV 14, e a segunda (-10, que vira -5), no NV 17. A tabela mostra a chance de cada Teste em uma Rodada em que o monstro só ataca, com o BA da Tabela 1.

|NV|1º Teste|2º Teste|3º Teste|Total com 3 Testes|
|---|---|---|---|---|
|1/8 a 13|0,65|0,40|0,15|1,20|
|14 a 16|0,65|0,65|0,40|1,70|
|17 ou mais|0,65|0,65|0,65|1,95|

- Um monstro tem 3 Ações, então faz no máximo 3 Testes por Rodada (um Ataque de Uma Ação por Teste).
- Uma **instância** é uma aplicação de dano. Uma Habilidade pode causar várias instâncias com um **único Teste**, como em "causa 3 instâncias de dano": todas acertam ou erram juntas, e cada uma paga a Resistência. Acertos esperados = chance dos Testes × instâncias de cada Teste. Duas instâncias em um Teste valem 0,65 × 2 = 1,30, sem Penalidade.
- Um **Conjurador puro** (Papel Conjurador, que só ataca com Habilidades de Magia) usa sempre a linha "1/8 a 13", em qualquer NV. Ele tem uma variedade de Habilidades que supre o que as Penalidades tirariam.
- Cada ponto de BA acima ou abaixo da Tabela 1 soma ou subtrai 0,05 da chance de cada Teste (de 0,05 a 1,00).

### Tabela 3 - Dano

- **Dano líquido por Rodada (N)**: o dano que o monstro deve causar ao grupo por Rodada, depois de subtrair a Resistência.
- **R dos PDJs**: a Resistência Física típica dos PDJs. Cada instância de dano paga R separadamente.
- **Dano por instância**: o dano de cada instância para entregar N com 1, 2 ou 3 Ataques por Rodada, ou com 4 instâncias em um Teste só (Papel Equilibrado). É N ÷ total de acertos da Tabela 2 + R.
- **Dano por alvo em área**: o dano em cada alvo de uma Habilidade de área, em que a Salvaguarda reduz o dano à metade no sucesso e o monstro atinge 4 alvos.
- **Teto por instância**: nenhuma instância de dano passa disso, para não chegar perto da Morte Direta.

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

### Tabela 4 - Atributo ofensivo e Treino

O **Atributo típico** é o do Atributo ligado à Escala principal do monstro (seção 3). **Passos** é metade dele. O **Treino** é o BA e a CA que o monstro tem fora das Escalas, como as Habilidades dos PDJs. O **BD máximo** é o que três Escalas S entregam nesse Atributo.

|NV|Atributo típico|Passos|Treino de BA|Treino de CA|BD máximo|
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

### Tabela 5 - BD e passos por Atributo

Cada Escala em um Atributo A dá o BD da coluna do posto dela (D a S). Some o BD de cada Escala do monstro. Os passos da última coluna de BA e CA valem uma vez só, pela Escala de maior Atributo.

|Atributo|Passos de BD|Passos de BA e CA|D|C|B|A|S|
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

### Tabela 6 - Faixas de Resistência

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

A Resistência de um monstro só vai até a faixa **Média** (seção 3, "Resistências ficam à parte"). As faixas Alta e Máxima servem para Fraquezas. Valores entre faixas usam a faixa mais próxima.

## 3. Passo a Passo

1. **NV e Papel**: escolha o NV e um Papel (tabela a seguir). Copie a linha da Tabela 1 (CA, BA, PVs, PMs, CD e Mod. médio) e a da Tabela 4.
    
2. **PVs**: multiplique os PVs da Tabela 1 pelo fator de PVs do Papel.
    
3. **Dano**: pegue o N da Tabela 3 e multiplique pelo fator de dano do Papel. Isso é o seu orçamento de dano líquido. Meça o orçamento pela Rodada em que o monstro só ataca. O dano por instância é:
    
    **dano por instância = orçamento ÷ acertos esperados + R**
    
    Os acertos esperados são os da Tabela 2 (a soma das chances dos Testes, vezes as instâncias de cada Teste). Para um dano em área com Salvaguarda que reduz à metade, o dano por alvo é **orçamento ÷ 3,1 + R**. Se a Salvaguarda nega o efeito, use ÷ 2,2.
    
4. **Escalas, Grau e BD**: escreva o dano como Grau + BD. Escolha o Grau (o recomendado de Armas por Nível é 5 + NV/4, com teto 10, e é só um teto: se o dano for menor que o Grau, baixe o Grau) e faça **BD = dano por instância - média do Grau** (Capítulo 1.5). Depois escolha as Escalas pela Tabela 5 até chegar perto desse BD.
    
5. **BA e CA**: **BA = BP + Treino de BA + passos de BA e CA** e **CA = 10 + BP + Treino de CA + passos de BA e CA**, com os passos do maior Atributo ligado a uma Escala. Se esse Atributo for o típico da Tabela 4, o resultado é o da Tabela 1.
    
6. **Defesas e extras**: se o monstro tiver CA diferente da tabela, Atributos que deixem a média dos Modificadores fora do Mod. médio, Resistências, Fraquezas, controle ou efeitos especiais, olhe a seção 4. Defesas reduzem os PVs, e controle e efeitos reduzem o dano. Ou seja, divida os PVs pelo Fator de Defesa e o orçamento de dano pelo Fator de Extras, e só depois refaça o passo 3.
    
7. **Conferência**: calcule o Índice de Poder (seção 5). Ele deve ficar entre 0,8 e 1,25.
    
8. **Ficha**: escreva a ficha no Layout de Monstros. Arredonde os PVs para o múltiplo de 5 mais próximo.
    

### Escalas ocultas

As Escalas de monstro funcionam como as dos PDJs (Capítulo 4), mas não dependem de item nem de treinamento, e **nunca aparecem na ficha**.

- Um monstro de NV 1 ou mais tem de 1 a 3 Escalas, cada uma em um Atributo diferente da ficha, com posto de D (1) a S (5). Monstros fracionários não têm Escalas e têm BD 0.
- Cada valor ímpar do Atributo (1, 3, 5...) dá BD igual ao posto. Cada valor par (2, 4, 6...) dá +1 de BA e +1 de CA, só uma vez, pelo maior Atributo ligado a uma Escala.
- Atributo alto precisa fazer sentido: um monstro cujo golpe usa Força 14 é forte de verdade, e não um monstro com um número grande no dano.
- Magias e Habilidades de Mana usam o Atributo de conjuração (Arcano, Vínculo ou Carisma) do mesmo jeito.
- O BD máximo de cada Nível está na Tabela 4. Se o BD pedido passar dele (um Canhão de Vidro com 1 Ataque, por exemplo), use 2 Ataques ou várias instâncias. Subir o Atributo acima do típico também funciona, mas o BA e a CA sobem junto e entram na conta (seção 4).
- Atributo acima do típico não tem teto prático, mas a conferência pega o excesso: BA maior sobe a chance de acerto, e Salvaguardas altas sobem o Fator de Defesa.

### Resistências ficam à parte

As Escalas de monstro **nunca concedem Resistência**, ao contrário das Armaduras dos PDJs. O motivo é prático: se o monstro tivesse Resistência crescendo com o Atributo, ela cancelaria o BD do jogador, e o guerreiro veria a espada de "Grau 6 + 12" virar quase nada. Por isso:

- **Defesa genérica** vai em PVs ou CA. O Fator de Defesa da seção 4 já faz essa troca.
- **Resistência** é identidade do monstro (um Esqueleto resistente a Dano Venenoso, um Golem resistente a Dano Físico) e vai **até a faixa Média** da Tabela 6: o jogador mantém pelo menos 60% do golpe.
- **Imunidades** continuam raras (veja o Layout de Monstros).
- A Resistência dos PDJs continua subtraindo do dano dos monstros. Isso já está nas tabelas (o dano por instância é o orçamento mais R).

Regras de apoio:

- Nenhuma instância de dano passa do teto por instância.
- Um monstro conjurador tem os PMs da Tabela 1, e os custos de Mana de um Encontro não passam disso. Cada Magia do monstro é uma Habilidade própria, com as Metamagias já nos números finais (Layout de Monstros).
- A razão entre PVs e dano nunca passa de 2 para cima nem para baixo do perfil equilibrado. Fora disso, o ritmo do combate muda (cai em uma Rodada, ou arrasta sem ameaça).

### Papéis

|Papel|Fator de PVs|Fator de dano|Descrição|
|---|---|---|---|
|Equilibrado|x1|x1|Cai em 4 Rodadas e bate na mesma medida.|
|Canhão de Vidro|x0,5|x2|Cai rápido e bate forte. É o limite de fragilidade.|
|Muralha|x2|x0,5|Demora para cair e bate pouco. É o limite de resistência.|
|Enxame|x1|x1|Muitas instâncias pequenas. Use Habilidades com várias instâncias por Teste: o dano por instância sobe sozinho por causa do R, e as Penalidades de Ataque não pesam.|
|Controlador|x1|x0,6|Parte do orçamento vai para Condições (seção 4).|
|Conjurador|x0,8|x1|Usa Magias e Habilidades com Mana. Se for puro, usa a linha "1/8 a 13" da Tabela 2 em qualquer NV.|

## 4. Preço dos Extras

Cada extra multiplica o Poder do monstro por um fator. **Fator de Defesa** é o produto dos fatores de CA, Salvaguardas, Resistência, Fraqueza e outros PVs. **Fator de Extras** é 1 mais a soma das porcentagens de controle e de efeitos especiais.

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

| Fraqueza               | Leve | Média | Alta | Máxima |
| ---------------------- | ---- | ----- | ---- | ------ |
| Dano Físico            | 0,89 | 0,81  | 0,74 | 0,68   |
| Dano Mágico            | 0,93 | 0,88  | 0,83 | 0,78   |
| Um tipo de Dano Físico | 0,95 | 0,91  | 0,87 | 0,83   |
| Todos os tipos         | 0,83 | 0,71  | 0,63 | 0,56   |

- **Imunidade**: Dano Físico x2,2; Dano Mágico x1,5; um tipo de Dano Físico x1,3. Imunidade a todos os tipos não existe.
- **Um tipo específico de Dano Mágico**: Resistência, Fraqueza ou Imunidade a um único tipo Elemental, Luminoso, Sombrio, Ácido, Venenoso, Psíquico ou Sanguíneo vale no máximo x1,08, então pode ser ignorada na conta (mas vale na ambientação). Se o grupo for todo de fogo, por exemplo, trate Dano Ígneo como Dano Mágico.
- **Regeneração**: some 3 vezes o valor por Rodada aos PVs. Cura única e PVs Temporários: some o valor curado aos PVs.
- **Imune a todas as Condições Negativas**: x1,1.
- **Salvaguardas acima ou abaixo da média**: some os sete Modificadores do monstro, divida por 7 e compare com o Mod. médio da Tabela 1. Cada ponto de diferença (arredondado) vale cerca de 1% dos PVs, ou seja, o fator é 1 + 0,01 x diferença. Por exemplo, um monstro de NV 5 (Mod. médio -2) com média de Modificadores +0,14 está 2 pontos acima, e o fator é 1,02. O Atributo alto das Escalas entra nessa média.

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

| Efeito                                                                    | Custo |
| ------------------------------------------------------------------------- | ----- |
| Voo ou Deslocamento muito superior (contra grupo sem Ataques à Distância) | +15%  |
| Invisível ou Furtivo à vontade                                            | +10%  |
| Teletransporte curto sem custo                                            | +5%   |
| Reação extra por Rodada                                                   | +5%   |
| Imune a Ataques Corpo a Corpo ou a Ataques à Distância                    | +25%  |

## 5. Conferindo um Monstro

O **Índice de Poder** compara o monstro com a tabela do NV dele:

**Índice = (PVs ÷ PVs da Tabela 1) x Fator de Defesa x (dano líquido ÷ N da Tabela 3) x Fator de Extras**

O dano líquido é o dano que realmente chega, depois da Resistência dos PDJs, em uma Rodada em que o monstro gasta as 3 Ações:

- **Ataque**: para cada Teste, chance (Tabela 2, com o BA real do monstro) x instâncias x (dano da instância - R).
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

Para achar o NV de um monstro que já existe, escolha um NV de partida e calcule o Índice. Se ele passar de 1,25 ou ficar abaixo de 0,8, troque o NV e refaça a conta com a linha do novo NV, porque a régua muda. Para saber quanto pular, cada NV a mais multiplica o Poder por cerca de 1,9 entre os NVs 1 e 5, 1,4 entre os 5 e 10, 1,3 entre os 10 e 15 e 1,2 entre os 15 e 20. Se a conta oscilar entre dois NVs, o monstro vale o meio-termo, e o NV final arredonda para cima.

## 6. Exemplos

Todos os monstros a seguir são NV 5 (CA 21, BA 17, PVs 420, N 14,1, R 7, BP 7, Atributo típico 6, Treino de BA 7 e de CA 1). Com 3 Ataques, a soma das chances é 1,20, e o dano por instância é 14,1 ÷ 1,20 + 7 = 18,75, ou seja, 19. Os exemplos B a E têm a média dos Modificadores igual ao Mod. médio, então as Salvaguardas não mudam o Fator de Defesa deles.

**A) Brutamontes, o equilibrado.** PVs 420. Ele ataca 3 vezes por Rodada com uma Maçada de Uma Ação, então o dano por instância é 19. O Grau recomendado é 6 (média 7), e o BD é 19 - 7 = 12. Pela Tabela 5, Força 6 com Escala A dá BD 12 (3 passos x 4). A Força 6 dá 3 passos de BA e CA: BA = 7 + 7 + 3 = 17 e CA = 10 + 7 + 1 + 3 = 21, os da tabela. A ficha diz "Grau 6 + 12". O dano líquido é 1,20 x (19 - 7) = 14,4. Os Modificadores dele (+2, -1, +3, 0, -2, 0, -1) dão as Salvaguardas +9, +6, +10, +7, +5, +7 e +6 (Modificador + BP 7). A média dos Modificadores é +0,14, 2 pontos acima do Mod. médio do NV 5 (-2), então o fator das Salvaguardas é 1,02. O Índice é (420 ÷ 420) x 1,02 x (14,4 ÷ 14,1) = 1,04. É NV 5.

**B) Guardião, defesa pesada.** Resistência Física Média (8 pontos, x1,32) e CA 25 por armadura natural (+4, x1,44). O Fator de Defesa é 1,32 x 1,44 = 1,90, então os PVs são 420 ÷ 1,90 = 221, ou 220. Com o mesmo ataque do Brutamontes (dano líquido 14,4), o Índice é 220 ÷ 420 x 1,90 x (14,4 ÷ 14,1) = 1,02, e é NV 5. Se ele tivesse 300 PVs, o Índice seria 300 ÷ 420 x 1,90 x (14,4 ÷ 14,1) = 1,39, e ele valeria NV 6. A Resistência só vai até a Média: uma defesa maior vem de PVs e CA. Lançado contra um grupo de NV 10, a mesma Resistência 8 já seria só a faixa Leve.

**C) Canhão de Vidro.** PVs 210 (x0,5) e orçamento de dano 28,2 (x2). Com 2 Ataques por Rodada, o total de acertos é 1,05, e o dano por instância é 28,2 ÷ 1,05 + 7 = 33,9, ou seja, 34. Grau 6 + 27, com Escalas A e S em Força 6 e Destreza 6 (12 + 15 = 27). O dano líquido é 1,05 x (34 - 7) = 28,4, e o Índice é 210 ÷ 420 x (28,4 ÷ 14,1) = 1,01. Mesmo NV com metade dos PVs e o dobro do dano, que é o limite recomendado. Com 1 Ataque, o dano seria 50 e o BD 43, quase no BD máximo do NV 5 (45): nessa altura prefira 2 Ataques.

**D) Enxame.** PVs 420. Ele usa 3 Ataques de Uma Ação, cada um com 2 instâncias, então os acertos esperados são 1,20 x 2 = 2,4. O dano por instância é 14,1 ÷ 2,4 + 7 = 12,9, escrito como Grau 4 + 8 (13,5). O dano líquido é 2,4 x (13,5 - 7) = 15,6, e o Índice é 1,11. Se o Mestre improvisasse 2 instâncias de 9, o dano líquido seria 2,4 x 2 = 4,8, o Índice 0,34, e o monstro cairia vários NVs, apesar de parecer mais perigoso no papel.

**E) Controle.** Um monstro NV 5 com Incapacitado por 2 Rodadas em 2 alvos, uma vez por Encontro, tem Fator de Extras 1,14. O orçamento de dano cai de 14,1 para 14,1 ÷ 1,14 = 12,4, e com 3 Ataques o dano por instância é 12,4 ÷ 1,20 + 7 = 17,3.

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
- **Chefes sozinhos**: um monstro único gasta só 3 Ações e 1 Reação por Rodada contra 4 PDJs. Para não ficar sem ameaça, dê a ele Reações extras, um Turno extra por Rodada ou Habilidades com várias instâncias (com a fórmula do passo 3).

## 8. Pontos para Testar

- **Níveis baixos**: o NV 1 usa as âncoras das Considerações (PDJ com CA 18, BA 5, 9 PVs e 8 de dano por Turno, com Grau 3 e +2 de BD), e o monstro de NV 1 sai com 130 PVs, CA 13 e BA 10. Vale conferir em mesa se o grupo derruba esse monstro em cerca de 4 Rodadas, já que os 4 PDJs somam apenas 36 PVs. O BA do monstro (10) supõe 65% de acerto contra a CA média de 18.
- **Saltos de poder**: o salto extra de PVs no NV 14 (cerca de 8%, diminuindo até o NV 20) é um palpite. Se os PDJs do NV 14 passarem fácil pelos monstros, aumente o salto, e, se sofrerem demais, diminua. Os NVs 1, 2, 6 e 10 também têm saltos menores, que a curva suave não mostra.
- **Itens**: a curva do PDJ típico segue a tabela de Tier dos itens das Considerações (Grau da Arma igual ao Tier). Se o Mestre der menos Pedras de Aprimoramento do que o previsto, os PDJs ficam mais fracos que a tabela, e os monstros, mais fortes do que o NV indica.
- **Treino e Atributo típico**: a divisão entre Treino e passos de Atributo é uma escolha de apresentação. Se os monstros ficarem fracos ou fortes demais em BA e CA, mexa no Treino, e não nas Escalas.
- **Penalidades dos monstros**: as chances da Tabela 2 supõem que o monstro sempre ataca nas 3 Ações. Vale conferir em mesa se monstros com Ataques e Habilidades misturados ficam no NV esperado.
- **Instâncias**: um Teste com várias instâncias é tudo ou nada. Se isso deixar o combate swingy demais, limite a 3 instâncias por Teste abaixo do NV 17.
- **Custos de controle e efeitos especiais**: são palpites. Vale jogar alguns Encontros e ajustar.
- **Dano Mágico**: a cobertura de 0,35 do Dano Mágico deve ser revista quando o rascunho definir os valores típicos de Resistência Mágica.

## Apêndice - De Onde Vêm os Números

Esta parte serve apenas para refazer as tabelas caso uma premissa mude. Ela usa um PDJ típico, cujos valores no NV 1 e no NV 20 batem com as Considerações Sobre o Balanceamento de PDJs e com o rascunho de Balanceamento. Os números dos Níveis intermediários são médias suavizadas, sem os degraus dos Níveis em que se ganha 2 PAs.

- **Âncoras do NV 1**: PDJ médio com CA 18, BA 5 (BP 3 + duas Escalas D), 9 PVs e PMs (d8 e 2 de Constituição) e dano de 6,5 por acerto (Grau 3 e +2 de BD), ou 7,8 por Turno com 1,20 acertos (usamos 8 na conta dos PVs do monstro: 4 Rodadas x 4 PDJs x 8 = 128, arredondado para 130). O teto do NV 1 é CA 25 e BA 11, e o chão da CA é 10 (sem Armadura, o BP não entra). O monstro de NV 1 tem CA 13 e BA 10, para acertar 65% das vezes.
- **PAs**: PA = 6 + NV + ⌊NV/5⌋. No NV 20 são 30 PAs, divididos em três partes iguais (Constituição, Atributo da Arma e Atributo da Armadura).
- **Passos do PDJ típico**: s = 1 + 4 x (NV - 1) / 19, de 1 (Atributo 2 no NV 1) a 5 (Atributo 10 no NV 20). Cada Escala avança s degraus, e o Modificador de Constituição também vale s.
- **Postos das Escalas**: a soma dos postos das Escalas da Arma vai de 2 (duas Escalas D) no NV 1 a 15 (três Escalas S) no NV 20, ou seja, 2 + 13 x (NV - 1) / 19. Na Armadura, vai de 2 a 10 (duas Escalas S), ou seja, 2 + 8 x (NV - 1) / 19.
- **Tier dos itens**: a tabela de Tier das Considerações dá o Grau da Arma. A Armadura típica tem 4 + 3 x (Tier - 3) / 7 de CA, a média entre uma Armadura barata e uma boa (4 no NV 1 e 7 no NV 20).
- **PVs do PDJ**: 8 + s + (NV - 1) x (4,5 + s).
- **CA do PDJ**: 10 + BP + Armadura + (1 + 6,5 x (NV - 1)/19, das Escalas) + 3 x (NV - 1)/19 (Habilidades).
- **BA do PDJ**: BP + 2 x s + 10 x (NV - 1)/19 (Habilidades).
- **Dano por acerto do PDJ (H)**: média do Grau do Tier + soma dos postos da Arma x s + 20 x (NV - 1)/19 (Habilidades e outros bônus, em média). No NV 20 isso dá 16,5 + 75 + 20 = 111,5.
- **Acertos por Rodada do PDJ**: 1,2 + 0,75 x (NV - 1)/19.
- **R (Resistência Física típica)**: soma dos postos da Armadura x s.
- **N (dano líquido do monstro)**: 10% x 4 x PVs do PDJ. É o orçamento da Tabela 3.
- **PVs do monstro**: 4 Rodadas x 4 PDJs x acertos por Rodada x H (no NV 1, x 8), multiplicado pelo fator de salto: 1 até o NV 13, 1,08 no NV 14, diminuindo em 0,0133 por NV até 1 no NV 20.
- **CA do monstro**: BA do PDJ + 8. **BA do monstro**: CA do PDJ - 8. Assim os dois lados acertam 65% das vezes no primeiro Teste.
- **Chances da Tabela 2**: 0,65 no primeiro Teste. O segundo e o terceiro têm -0,25 e -0,50 (as Penalidades de -5 e -10, a 0,05 por ponto). Do NV 14 a primeira Penalidade some, e do NV 17 a segunda.
- **Atributo típico**: o NV arredondado para cima ao par, de 2 a 20, com exceção do NV 1, que usa 1 (CA 13 pede Treino de CA 0 e nenhum passo). Os passos são metade dele. Treino de BA = BA da Tabela 1 - BP - passos. Treino de CA = CA da Tabela 1 - 10 - BP - passos. O BD máximo é 3 Escalas S: 3 x 5 x ⌈Atributo ÷ 2⌉.
- **CD**: 8 + BP + (3 + 0,15 x NV), que falha cerca de 55% das vezes contra as Salvaguardas dos PDJs. **Salvaguarda média dos PDJs**: BP + PA/6 - 4, arredondada. O **Mod. médio** da Tabela 1 é essa Salvaguarda menos o BP das Salvaguardas (Nível + 2, ou 2 nos NVs fracionários).
- **Poder**: PVs efetivos x dano líquido esperado por Rodada. O Poder de referência de cada NV é PVs da Tabela 1 x N da Tabela 3.
- **Cobertura das Resistências** (parte do dano dos PDJs que cada tipo atinge, usada na Tabela de fatores da seção 4): todos os tipos 1,00; Dano Físico 0,60; Dano Mágico 0,35; um tipo de Dano Físico 0,25; um Dano Elemental 0,08; Luminoso ou Sombrio 0,05; Ácido, Venenoso, Psíquico ou Sanguíneo 0,03. O fator de uma Resistência é 1 ÷ (1 - cobertura x R/H), e o de uma Fraqueza é 1 ÷ (1 + cobertura x W/H).
- **Valor de Encontro (interno)**: a Ameaça é w = raiz quadrada de (Poder ÷ 774). O valor da seção 7 é w do monstro ÷ w do grupo x raiz de ((0,65 + 0,05 x Δ) ÷ (0,65 - 0,05 x Δ)), em que Δ é a diferença de NV, em média sobre os NVs 4 a 18. Com o Poder novo, os valores diferem em até 7% da tabela da seção 7, então ela foi mantida. A Ameaça nunca é mostrada ao Mestre nem aos jogadores, e por isso não aparece em nenhuma tabela do Guia dos Monstros.

### Tabela de referência do PDJ típico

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

### Sistemas consultados

As descrições são de memória e vale conferir nos livros antes de citar.

- **D&D 5e**: o Nível de Desafio é a média entre um CR defensivo e um ofensivo, e a Resistência vira PVs efetivos por multiplicador. Aproveitamos os PVs efetivos e o ajuste de CA, mas trocamos a média por um produto, porque com a média um monstro de PVs extremos e dano baixo ficaria em um Nível errado.
- **Pathfinder 2e**: orçamento de Encontro por dificuldade para 4 PDJs e valor por diferença de Nível, de -4 a +4. A ideia virou a tabela da seção 7.
- **Lanchester (modelo de atrito)**: o dano total sofrido em um combate é proporcional ao produto do tempo que o grupo leva para vencer e do dano por Rodada do inimigo. Isso justifica Poder = PVs x dano e a soma ao quadrado da seção 7.