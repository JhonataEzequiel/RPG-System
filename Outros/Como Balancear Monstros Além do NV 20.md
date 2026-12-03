Este documento é a continuação do Balanceamento de Monstros para os Níveis 21 a 30. Tudo o que não está aqui (Papéis, preço dos extras, Valor de Encontro e dificuldades) funciona como no original. Aqui estão só as tabelas novas e as poucas regras que mudam. As contas já estão feitas e arredondadas: não é preciso calcular nada além do passo a passo.

## 1. O Que Muda Depois do Nível 20

O NV continua significando o mesmo: um monstro de NV X é um desafio mediano para 4 PDJs de NV X, cai em 4 Rodadas e drena 20% dos recursos do grupo.

- Depois do NV 20, as **Escalas continuam crescendo** (Capítulo 2.1), então os PDJs seguem ganhando dano, Resistência e CA junto com o BP. Por isso, os monstros de NV 21 a 30 ganham dano e PVs em ritmo parecido.
- Do NV 20 ao 30, os PVs do monstro sobem cerca de 30% (3.480 para 4.570), e o dano líquido por Rodada sobe cerca de 75% (77 para 135). Ou seja, os monstros batem mais forte e duram um pouco mais.
- O Poder cresce só cerca de 1,09 por Nível (contra 1,2 no NV 15 a 20). **A cada 8 NVs, o Poder dobra.**
- Os valores são os de um PDJ típico. Um PDJ que ponha os PAs novos em um só Atributo de Escala passa muito da tabela (veja a seção 7).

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
- **Dano por acerto**: o dano de cada acerto para entregar N com 1, 2 ou 3 Ataques por Rodada (Papel Equilibrado). Um Ataque de Uma Ação são 3 Ataques por Rodada.
- **Por alvo em área**: o dano em cada alvo de uma área com Salvaguarda que reduz à metade.
- **Teto**: nenhuma instância de dano passa disso.

|NV|N|R|1 Ataque|2 Ataques|3 Ataques|Por alvo em área|Teto|
|---|---|---|---|---|---|---|---|
|20 (ref.)|77|50|169|110|90|75|290|
|21|83|52|179|115|94|78|310|
|22|88|53|189|121|98|82|330|
|23|93|55|199|127|103|85|350|
|24|99|57|209|133|107|89|370|
|25|105|58|220|139|112|92|395|
|26|111|60|230|145|117|96|415|
|27|117|62|241|151|122|99|435|
|28|123|63|252|158|126|103|460|
|29|129|65|264|164|131|107|485|
|30|135|67|275|171|136|110|510|

### Tabela 3 - Faixas de Resistência

Escolha a Resistência por faixa. Cada faixa é uma porcentagem do dano dos PDJs. A faixa Máxima é o limite.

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

1. **NV e Papel**: escolha o NV e o Papel (tabela do original). Copie a linha da Tabela 1.
2. **PVs**: PVs da tabela × fator de PVs do Papel. Se o monstro tiver defesas extras, divida pelo Fator de Defesa.
3. **Dano por acerto**: pegue o valor da Tabela 2 para a quantidade de Ataques e faça: **(valor − R) × fator de dano do Papel + R**. Se o monstro tiver controle ou efeitos especiais, divida o (valor − R) pelo Fator de Extras antes.
4. **Ficha**: escreva o dano como **Grau 10 + BD**, com BD = dano por acerto − 16. Arredonde os PVs para o múltiplo de 5.
5. **Extras**: CA, Resistências, Fraquezas, controle e efeitos especiais valem como na seção 4 do original, sem mudança. Só a Resistência usa a Tabela 3 daqui.

Para área, use a coluna "Por alvo em área" no lugar do valor do passo 3. Nenhuma instância passa do Teto.

## 4. Conferindo um Monstro

Se você seguiu o passo a passo, o monstro já está certo. Confira só os monstros improvisados, calculando o **Índice**:

**Índice = (PVs ÷ PVs da Tabela 1) × Fator de Defesa × (dano líquido ÷ N) × Fator de Extras**

O dano líquido por Rodada é **0,65 × (dano − R)** para cada Ataque, ou **3,1 × (dano por alvo − R)** em área com Salvaguarda que reduz à metade (2,2 se a Salvaguarda nega).

|Índice|O que fazer|
|---|---|
|0,9 a 1,1|Está no NV certo.|
|Abaixo de 0,9|Está fraco. Aumente os PVs ou o dano, ou desça um NV.|
|Acima de 1,1|Está forte. Reduza os PVs ou o dano, ou suba um NV.|

A faixa é mais estreita que a do original (0,8 a 1,25) porque aqui um Nível vale só 9% de Poder. Para saber quanto pular: Índice 1,25 equivale a 2 a 3 NVs acima, e Índice 0,8 a 2 a 3 NVs abaixo.

## 5. Exemplos

**A) Equilibrado, NV 25.** PVs 4.020. Ataca 3 vezes por Rodada, e a Tabela 2 dá 112 por acerto: Grau 10 + 96. Dano líquido: 3 × 0,65 × (112 − 58) = 105. Índice 1,0.

**B) Defesa pesada, NV 25.** Resistência Física Máxima (103, fator 1,92) e CA 62 (+4, fator 1,44). Fator de Defesa 1,92 × 1,44 = 2,76. PVs: 4.020 ÷ 2,76 ≈ 1.455. Com o mesmo ataque do exemplo A, é NV 25. Se ele tivesse 2.000 PVs, o Índice seria 2.000 ÷ 4.020 × 2,76 = 1,37, ou seja, cerca de 3 a 4 NVs acima.

**C) Canhão de Vidro, NV 30.** PVs 4.570 × 0,5 = 2.285. Um Ataque por Rodada: (275 − 67) × 2 + 67 = 483, que cabe no Teto de 510. Ficha: Grau 10 + 467. É o limite recomendado, e um PDJ frágil morre de um acerto.

**D) Controle, NV 25.** Incapacitado por 2 Rodadas em 3 alvos, uma vez por Encontro, custa 3,4% × 2 × 3 = 20%, ou seja, Fator de Extras 1,2. Com 3 Ataques, o (valor − R) de 112 − 58 = 54 vira 54 ÷ 1,2 = 45, e o dano por acerto é 45 + 58 = 103.

**E) Enxame, NV 30.** PVs 4.570 e 6 Ataques por Rodada. A coluna de 3 Ataques dá 136, e com 6 Ataques o (valor − R) é a metade: (136 − 67) ÷ 2 + 67 = 101 por acerto. Se improvisar 6 Ataques de 80, o dano líquido cai para 6 × 0,65 × 13 = 51 e o Índice para 0,38, ou seja, vários Níveis abaixo.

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
- **Dano Mágico**: a cobertura de 0,35 é a do original e deve ser revista junto com ele.

## Apêndice - De Onde Vêm os Números

Só serve para refazer as tabelas. Usa o PDJ típico do original, com as fórmulas dele no NV 20 (ex = NV − 20).

- **PAs**: 30 + ex. Um terço dos PAs novos vai para cada parte: Constituição, Atributo da Arma e Atributo da Armadura.
- **Escalas**: sem teto. Cada ponto de Atributo na Arma vale +7,5 de BD (três Escalas S) e +1 de BA. Cada ponto na Armadura vale +5 de Resistência Física e +0,75 de CA.
- **PVs do PDJ**: 8 + c + (NV − 1) × (4,5 + c), com c = 5 + ex ÷ 6.
- **Dano por acerto do PDJ (H)**: 16,5 + 75 + NV + 2,5 × ex. **R**: 50 + 1,67 × ex.
- **CA do PDJ**: 10 + BP + 7,5 + (7 + 0,3 × ex) + 0,15 × NV + 0,25 × ex. **BA do PDJ**: BP + 10 + (10 + 0,25 × ex) + 0,33 × ex.
- **Do monstro**: PVs = 4 Rodadas × 4 PDJs × 1,95 acertos × H. N = 10% × 4 × PVs do PDJ. CA = BA do PDJ + 8. BA = CA do PDJ − 8. CD = 8 + BP + (3 + 0,15 × NV).
- **Teto**: 1,5 × PVs do PDJ. **Faixas de Resistência**: 20%, 40%, 60% e 80% de H.
- **Valor de Encontro**: o mesmo método do original, com o Poder de cada NV (PVs × N) da seção 2.

|NV|PVs do PDJ|H|R|
|---|---|---|---|
|20|194|112|50|
|25|262|129|58|
|30|339|147|67|