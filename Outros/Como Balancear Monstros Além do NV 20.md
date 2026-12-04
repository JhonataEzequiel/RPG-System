Este documento é a continuação do Balanceamento de Monstros para os Níveis 21 a 30. Tudo o que não está aqui (Papéis, Escalas ocultas, a Tabela 5 de BD por Atributo, preço dos extras, Valor de Encontro e dificuldades) funciona como no original. Aqui estão só as tabelas novas e as poucas regras que mudam. As contas já estão feitas e arredondadas: não é preciso calcular nada além do passo a passo.

As Considerações Sobre o Balanceamento de PDJs (âncoras do NV 1, tabela de Tier dos itens, saltos de poder e Níveis fracionários) mexem nos Níveis 1 a 19 do original, mas não no NV 20, que é o ponto de partida deste documento (CA 50, BA 42, 3.480 PVs, Grau 10 e Armadura e Arma no +10). Por isso, todas as tabelas abaixo continuam valendo sem alteração.

## 1. O Que Muda Depois do Nível 20

O NV continua significando o mesmo: um monstro de NV X é um desafio mediano para 4 PDJs de NV X, cai em 4 Rodadas e drena 20% dos recursos do grupo.

- Depois do NV 20, as **Escalas continuam crescendo** (Capítulo 2.1), então os PDJs seguem ganhando dano, Resistência e CA junto com o BP. Por isso, os monstros de NV 21 a 30 ganham dano e PVs em ritmo parecido.
- Do NV 20 ao 30, os PVs do monstro sobem cerca de 30% (3.480 para 4.570), e o dano líquido por Rodada sobe cerca de 75% (77 para 135). Ou seja, os monstros batem mais forte e duram um pouco mais.
- O Poder cresce só cerca de 1,09 por Nível (contra 1,2 no NV 15 a 20). **A cada 8 NVs, o Poder dobra.**
- Os valores são os de um PDJ típico. Um PDJ que ponha os PAs novos em um só Atributo de Escala passa muito da tabela (veja a seção 7).
- As Penalidades de Ataque já não pesam: a partir do NV 17 os três Testes de um monstro têm chance 0,65 (Tabela 2 do original). Só o Conjurador puro continua com as Penalidades.
- **A partir do NV 26, espera-se 4 instâncias de dano por Turno.** Uma instância é uma aplicação de dano, e uma Habilidade pode causar várias com um único Teste (Layout de Monstros). Por exemplo, uma Habilidade de Duas Ações com 3 instâncias e uma de Uma Ação com 1 instância. A coluna "4 instâncias" da Tabela 2 já dá o dano de cada uma.
- As Escalas ocultas valem como no original, até Atributo 20. O **BD máximo é 150** (três Escalas S em Atributo 20), e por isso o golpe único dos Níveis altos não cabe. Na Tabela 2, os valores marcados com (*) pedem BD acima de 150: use outra coluna, ou aceite um dano um pouco abaixo do orçamento.

## 2. Tabelas

### Tabela 1 - Estatísticas base

Todos os valores são para um monstro sem Resistências, contra 4 PDJs típicos do mesmo NV. As Salvaguardas são **Modificador + BP** (BP = Nível + 2). Os Atributos de um monstro podem chegar a 20.

|NV|BP|CA|BA|PVs|PMs|CD|Mod. médio|
|---|---|---|---|---|---|---|---|
|20 (ref.)|22|50|42|3.480|190|36|+1|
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

### Tabela 2 - Dano

- **N**: o dano líquido que o monstro deve causar ao grupo por Rodada, depois da Resistência.
- **R**: a Resistência Física típica dos PDJs. Cada instância de dano paga R.
- **Dano por instância**: o dano de cada instância para entregar N com 1, 2 ou 3 Ataques por Rodada, ou com 4 instâncias em um Teste só (Papel Equilibrado). Um Ataque de Uma Ação são 3 Ataques por Rodada. Nos NVs 21 a 30 a chance de cada Teste é 0,65, então o dano é N ÷ (0,65 x instâncias) + R.
- **Por alvo em área**: o dano em cada alvo de uma área com Salvaguarda que reduz à metade.
- **Teto**: nenhuma instância de dano passa disso.

|NV|N|R|1 Ataque|2 Ataques|3 Ataques|4 instâncias|Por alvo em área|Teto|
|---|---|---|---|---|---|---|---|---|
|20 (ref.)|77|50|169|110|90|80|75|290|
|21|83|52|179 (*)|115|94|84|78|310|
|22|88|53|189 (*)|121|98|87|82|330|
|23|93|55|199 (*)|127|103|91|85|350|
|24|99|57|209 (*)|133|107|95|89|370|
|25|105|58|220 (*)|139|112|98|92|395|
|26|111|60|230 (*)|145|117|103|96|415|
|27|117|62|241 (*)|151|122|107|99|435|
|28|123|63|252 (*)|158|126|110|103|460|
|29|129|65|264 (*)|164|131|115|107|485|
|30|135|67|275 (*)|171 (*)|136|119|110|510|

### Tabela 3 - Atributo ofensivo e Treino

Todo monstro de NV 21 a 30 tem Atributo típico 20, com 10 passos de BA e CA, e o BA e a CA da Tabela 1 saem de **BP + Treino + 10** (BA) e **10 + BP + Treino + 10** (CA).

| NV        | Atributo típico | Passos | Treino de BA | Treino de CA | BD máximo |
| --------- | --------------- | ------ | ------------ | ------------ | --------- |
| 20 (ref.) | 20              | 10     | 10           | 8            | 150       |
| 21        | 20              | 10     | 10           | 9            | 150       |
| 22        | 20              | 10     | 11           | 9            | 150       |
| 23        | 20              | 10     | 12           | 10           | 150       |
| 24        | 20              | 10     | 12           | 10           | 150       |
| 25        | 20              | 10     | 13           | 11           | 150       |
| 26        | 20              | 10     | 14           | 12           | 150       |
| 27        | 20              | 10     | 14           | 12           | 150       |
| 28        | 20              | 10     | 15           | 13           | 150       |
| 29        | 20              | 10     | 16           | 13           | 150       |
| 30        | 20              | 10     | 16           | 14           | 150       |

### Tabela 4 - Faixas de Resistência

Escolha a Resistência por faixa. Cada faixa é uma porcentagem do dano dos PDJs. A Resistência de um monstro vai **só até a faixa Média**: as Escalas de monstro nunca concedem Resistência, e uma Resistência maior anularia o BD do jogador. As faixas Alta e Máxima servem para Fraquezas.

|NV|Leve|Média|Alta|Máxima|
|---|---|---|---|---|
|20 (ref.)|22|45|67|90|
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

## 3. Passo a Passo

1. **NV e Papel**: escolha o NV e o Papel (tabela do original). Copie a linha da Tabela 1 e a da Tabela 3.
2. **PVs**: PVs da tabela x fator de PVs do Papel. Se o monstro tiver defesas extras, divida pelo Fator de Defesa.
3. **Dano por instância**: pegue o valor da Tabela 2 para a quantidade de Ataques (ou as 4 instâncias) e faça: **(valor - R) x fator de dano do Papel + R**. Se o monstro tiver controle ou efeitos especiais, divida o (valor - R) pelo Fator de Extras antes. Um Conjurador puro usa a linha "1/8 a 13" da Tabela 2 do original, com a fórmula orçamento ÷ acertos + R.
4. **Ficha**: escreva o dano como **Grau 10 + BD**, com BD = dano por instância - 16 (Grau 10 vale 16,5). Escolha as Escalas pela Tabela 5 do original até chegar nesse BD (até 150). Arredonde os PVs para o múltiplo de 5.
5. **Extras**: CA, Resistências, Fraquezas, controle e efeitos especiais valem como na seção 4 do original, sem mudança. A Resistência usa a Tabela 4 daqui, até a faixa Média.

Para área, use a coluna "Por alvo em área" no lugar do valor do passo 3. Nenhuma instância passa do Teto.

## 4. Conferindo um Monstro

Se você seguiu o passo a passo, o monstro já está certo. Confira só os monstros improvisados, calculando o **Índice**:

**Índice = (PVs ÷ PVs da Tabela 1) x Fator de Defesa x (dano líquido ÷ N) x Fator de Extras**

O dano líquido por Rodada é **0,65 x instâncias x (dano - R)** para cada Teste de Ataque, ou **3,1 x (dano por alvo - R)** em área com Salvaguarda que reduz à metade (2,2 se a Salvaguarda nega).

|Índice|O que fazer|
|---|---|
|0,9 a 1,1|Está no NV certo.|
|Abaixo de 0,9|Está fraco. Aumente os PVs ou o dano, ou desça um NV.|
|Acima de 1,1|Está forte. Reduza os PVs ou o dano, ou suba um NV.|

A faixa é mais estreita que a do original (0,8 a 1,25) porque aqui um Nível vale só 9% de Poder. Para saber quanto pular: Índice 1,25 equivale a 2 a 3 NVs acima, e Índice 0,8 a 2 a 3 NVs abaixo.

## 5. Exemplos

**A) Equilibrado, NV 25.** PVs 4.020. Ataca 3 vezes por Rodada, e a Tabela 2 dá 112 por instância: Grau 10 + 96. Dano líquido: 3 x 0,65 x (112 - 58) = 105. Índice 1,0.

**B) Defesa pesada, NV 25.** Resistência Física Média (52, fator 1,32) e CA 62 (+4, fator 1,44). Fator de Defesa 1,32 x 1,44 = 1,90. PVs: 4.020 ÷ 1,90 = 2.115. Com o mesmo ataque do exemplo A, é NV 25. Se ele tivesse 2.800 PVs, o Índice seria 2.800 ÷ 4.020 x 1,90 = 1,32, ou seja, cerca de 3 NVs acima.

**C) Canhão de Vidro, NV 30.** PVs 4.570 x 0,5 = 2.285. Com 4 instâncias, o dano seria (119 - 67) x 2 + 67 = 171, que passa do BD máximo. Ele fica no limite das Escalas: Grau 10 + 150 (166,5). Dano líquido: 2,6 x (166,5 - 67) = 259. Índice 0,5 x (259 ÷ 135) = 0,96. É o limite recomendado, e um PDJ frágil morre com duas instâncias.

**D) Controle, NV 25.** Incapacitado por 2 Rodadas em 3 alvos, uma vez por Encontro, custa 3,4% x 2 x 3 = 20%, ou seja, Fator de Extras 1,2. Com 3 Ataques, o (valor - R) de 112 - 58 = 54 vira 54 ÷ 1,2 = 45, e o dano por instância é 45 + 58 = 103.

**E) Enxame, NV 30.** PVs 4.570. Ele usa 3 Ataques de Uma Ação, cada um com 2 instâncias, então os acertos esperados são 1,95 x 2 = 3,9. O dano por instância é 135 ÷ 3,9 + 67 = 102: Grau 10 + 85. Dano líquido: 3,9 x (101,5 - 67) = 135, Índice 1,0. Se o Mestre improvisasse 6 instâncias de 80, o dano líquido seria 3,9 x 13 = 51 e o Índice 0,38, ou seja, vários Níveis abaixo.

## 6. Montando Encontros

Valem a tabela de dificuldade (Fácil 0,7, Mediano 1, Difícil 1,4, Mortal 2), o orçamento de 4 Encontros medianos por dia, o ajuste por tamanho do grupo e as Criaturas Lendárias (valem 2) do original. Muda só o Valor do monstro por diferença de NV:

|NV do monstro menos NV do grupo|Grupo de NV 21 a 30|Grupo de NV 16 a 20|
|---|---|---|
|-6|0,45|-|
|-5|0,5|-|
|-4|0,6|-|
|-3|0,7|-|
|-2|0,8|-|
|-1|0,9|-|
|0|1|-|
|+1|1,15|1,15|
|+2|1,25|1,35|
|+3|1,45|1,6|
|+4|1,6|1,8|
|+5|1,85|2,05|
|+6|2,1|2,4|

- Para grupos de NV 20 ou menos contra monstros de NV 20 ou menos, use a tabela do original.
- Grupos mistos: use o NV médio, arredondado para cima.
- Monstros 6 ou mais NVs abaixo do grupo ainda ameaçam um pouco (0,45, contra 0,25 no original).
- Exemplo: 4 PDJs de NV 25 contra 1 monstro de NV 27 (+2, valor 1,25) é um Encontro entre Mediano e Difícil.

## 7. Pontos para Testar

- **Build focada**: uma Escala S em um Atributo 20 dá +50 de BD (Arma) ou +50 de Resistência Física (Armadura). Um PDJ que ponha os 10 PAs novos no Atributo da Arma passa de 138 para cerca de 210 de dano por acerto, bem acima do típico. Se isso acontecer na mesa, os monstros vão cair mais rápido do que a tabela prevê.
- **Distribuição dos PAs**: a premissa é um terço dos PAs novos em cada parte (Constituição, Arma e Armadura). Mais PAs em Constituição aumentam o N, e menos o diminuem.
- **Itens Especiais**: não entram na conta. Se o grupo tiver muitos, aumente o dano e a Resistência dos monstros em uns 10% no NV 30.
- **BD máximo**: o limite de 150 deixa o golpe único abaixo do orçamento a partir do NV 21. Se isso incomodar, dê a monstros desse tipo um multiplicador, em vez de mais Escalas.
- **4 instâncias por Turno**: vale testar se o dano em muitas instâncias pequenas cai demais contra PDJs com Resistência acima da típica.
- **Itens depois do NV 20**: a tabela de Tier das Considerações termina no +10 no NV 20, então, daqui em diante, os itens não crescem mais (Grau 10 e CA +10 já são os tetos), e todo o ganho dos PDJs vem das Escalas, do BP e das Habilidades. É o que as fórmulas do apêndice já supõem.
- **Dano Mágico**: a cobertura de 0,35 é a do original e deve ser revista junto com ele.

## Apêndice - De Onde Vêm os Números

Só serve para refazer as tabelas. Usa o PDJ típico do original, com as fórmulas dele no NV 20 (ex = NV - 20).

- **PAs**: 30 + ex. Um terço dos PAs novos vai para cada parte: Constituição, Atributo da Arma e Atributo da Armadura.
- **Escalas**: sem teto. Cada ponto de Atributo na Arma vale +7,5 de BD (três Escalas S) e +1 de BA. Cada ponto na Armadura vale +5 de Resistência Física e +0,75 de CA.
- **PVs do PDJ**: 8 + c + (NV - 1) x (4,5 + c), com c = 5 + ex ÷ 6.
- **Dano por acerto do PDJ (H)**: 16,5 + 75 + NV + 2,5 x ex. **R**: 50 + 1,67 x ex.
- **CA do PDJ**: 10 + BP + 7,5 + (7 + 0,3 x ex) + 0,15 x NV + 0,25 x ex. **BA do PDJ**: BP + 10 + (10 + 0,25 x ex) + 0,33 x ex.
- **Do monstro**: PVs = 4 Rodadas x 4 PDJs x 1,95 acertos x H. N = 10% x 4 x PVs do PDJ. CA = BA do PDJ + 8. BA = CA do PDJ - 8. CD = 8 + BP + (3 + 0,15 x NV).
- **Atributo típico**: 20 em todos os NVs desta tabela, com 10 passos. Treino de BA = BA - BP - 10. Treino de CA = CA - 10 - BP - 10. BD máximo = 3 x 5 x 10 = 150.
- **4 instâncias**: N ÷ (0,65 x 4) + R, que é N ÷ 2,6 + R.
- **Teto**: 1,5 x PVs do PDJ. **Faixas de Resistência**: 20%, 40%, 60% e 80% de H.
- **Valor de Encontro**: o mesmo método do original, com o Poder de cada NV (PVs x N) da seção 2.

|NV|PVs do PDJ|H|R|
|---|---|---|---|
|20|194|112|50|
|25|262|129|58|
|30|339|147|67|