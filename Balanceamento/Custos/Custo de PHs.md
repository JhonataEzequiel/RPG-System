Este documento calcula o preço, em PHs, de certos efeitos. O objetivo não é fornecer um balanceamento 100% correto a ser seguido à risca, mas uma ideia de como cada efeito contribui para o todo. Somente neste documento PH é usado como sigla, para facilitar a leitura. No Guia do Jogador, o termo é Pontos de Habilidade.

**Arredondamento dos Preços (Regra Principal)**: ao finalizar o cálculo dos preços, arredonde o resultado para o inteiro mais próximo, com 0,5 subindo. Use sempre a matemática básica, e não a regra de arredondamento do Capítulo 1. O custo de uma Habilidade vai de 1 a 3 PHs.

## 1. Custo base

A moeda base é 1 PH. Alguns valores já são definidos pelas regras do Capítulo 2 e servem de âncora para o resto.

|Efeito|Preço|
|---|---|
|Proficiência, no grau Treinado (Armaduras, Armas Corpo a Corpo, Armas à Distância, Ataques Mágicos)|1 PH|
|Perito em uma Perícia, no grau Treinado|1 PH|
|Aumentar o Dado de Vida ou de Mana em 1 grau em relação ao dado anterior|1 PH|
|+1 Ponto de Atributo|1 PH|

Efeitos que dependem do Bônus de Proficiência, do Nível ou de um valor de Atributo usam os valores de referência do Nível 10: Bônus de Proficiência 12 (grau Treinado), Nível 10 e valor 8 (o Limite de Atributo do Nível 10).

Uma Habilidade com vários efeitos soma o preço de cada um.

### 1.1 Descontos

Alguns efeitos ruins e restrições conferem descontos às Habilidades. Os descontos percentuais são multiplicativos: aplique o primeiro ao Preço Bruto, o segundo ao resultado do primeiro, e assim por diante. A ordem não altera o resultado. Um acréscimo percentual também multiplica (um acréscimo de 1/10 multiplica o valor por 1,1).

Por exemplo, uma Habilidade de 4 PH que requer 1 de Vigor (1/4) e só vale uma vez por Turno (1/4) custa 4 x 3/4 x 3/4 = 2,25 PH, arredondados para 2 PH.

**Custo de Vigor**

| Efeito                | Desconto                 |
| --------------------- | ------------------------ |
| Requer uma Ação Livre | sem desconto             |
| Requer 1 de Vigor     | reduz 1/8 do custo total |

**Custo de Mana e Limite de Usos**

| Efeito                              | Desconto                                  |
| ----------------------------------- | ----------------------------------------- |
| Custo de Mana                       | reduz 1/24 do custo total por PM, até 1/2 |
| Uma vez por Encontro                | reduz 1/8 do custo total                  |
| Uma vez por Descanso Curto ou Longo | reduz 1/6 do custo total                  |
| Uma vez por Descanso Longo          | reduz 1/4 do custo total                  |
| Uma vez por alvo                    | reduz 1/12 do custo total                 |

**Salvaguardas**

| Efeito                                                                                                                                                          | Desconto                       |
| --------------------------------------------------------------------------------------------------------------------------------------------------------------- | ------------------------------ |
| Requer uma Salvaguarda: o Sucesso reduz o efeito à metade (ou o nega parcialmente), o Sucesso Crítico o nega, e a Falha e a Falha Crítica o aplicam por inteiro | reduz 1/8 do custo total       |
| Requer uma Salvaguarda: o Sucesso e o Sucesso Crítico negam o efeito, e a Falha e a Falha Crítica o aplicam por inteiro                                         | reduz 1/4 do custo total       |
| Requer uma Salvaguarda como na primeira linha, mas a Falha Crítica dobra o efeito                                                                               | acrescenta 1/12 do custo total |

Para qualquer outra combinação de resultados, calcule o fator pela fórmula de Fator das Salvaguardas do documento Custos de Mana, usando preços em PH, e o preço é multiplicado por esse fator.

**Restrições**

| Efeito                                                                       | Desconto                  |
| ---------------------------------------------------------------------------- | ------------------------- |
| Só vale para um tipo de Ataque (Corpo a Corpo, à Distância / Físico, Mágico) | reduz 1/6 do custo total  |
| Só vale com Armas de um tipo de dano                                         | reduz 1/5 do custo total  |
| Só vale com uma Arma específica                                              | reduz 1/4 do custo total  |
| Só vale com um item equipado (Escudo, Armadura etc.)                         | reduz 1/8 do custo total  |
| Só vale contra um tipo de Criatura                                           | reduz 2/5 do custo total  |
| Só vale fora de combate                                                      | reduz 1/4 do custo total  |
| Só vale uma vez por Turno ou Rodada                                          | reduz 1/12 do custo total |
| Só vale no primeiro Ataque do Turno                                          | reduz 1/6 do custo total  |
| Só vale com Vantagem ou com a Condição Furtivo                               | reduz 1/4 do custo total  |
| Só vale com menos da metade dos seus PVs                                     | reduz 1/3 do custo total  |

Sempre aplique os descontos percentuais acima antes dos descontos fixos que vêm a seguir.

Uma penalidade imposta a você desconta, do custo total, metade do preço do bônus equivalente.

#### 1.1.1 Requisitos

Quanto maior o requisito, menor o custo. Os Requisitos de Atributos se somam.

|Requisito|Desconto fixo|
|---|---|
|Atributo de valor X|desconta X vezes 0,1 PH|
|Habilidade|desconta 0,2 PH por PH de custo da Habilidade|

Por exemplo, uma Habilidade que exige 5 de Destreza e 5 de Força desconta 1 PH.

### 1.2 Graus de Proficiência

Cada grau acima de Treinado soma 1 ao Bônus de Proficiência. O preço de aumentar um grau é o de um bônus de +1 equivalente da seção 2.1. Os preços de Ataques já incluem o desconto de 1/4 por valerem para um só tipo de Ataque, e não recebem esse desconto de novo.

| Aumentar em 1 grau a Proficiência em                                | Preço   |
| ------------------------------------------------------------------- | ------- |
| uma Perícia                                                         | 0,12 PH |
| um tipo de Ataque (Corpo a Corpo, à Distância, Mágico ou Desarmado) | 0,6 PH  |
| Desviar                                                             | 1 PH    |
| Salvaguardas de um Atributo                                         | 0,15 PH |
| todas as Salvaguardas                                               | 1,05 PH |

## 2. Efeitos

### 2.1 Efeitos permanentes (Passivas)

|Efeito|Preço|
|---|---|
|+1 de Precisão|0,8 PH|
|+1 em Desviar|1 PH|
|+1 de dano (em qualquer fonte, seja Ataque Físico ou Mágico, ou outra fonte)|0,1 PH|
|+1 de dano em Ataques Críticos|0,03 PH|
|+1 de CD de Salvaguardas causadas|0,6 PH|
|+1 de Bônus de Teste em Salvaguardas de um Atributo|0,15 PH|
|+1 de Bloqueio (isolado)|0,15 PH|
|+1 de Bloqueio (Físico ou Mágico)|0,25 PH|
|+1 de Bloqueio (Físico e Mágico)|0,375 PH|
|+1 de todos os Bloqueios (Físico, Mágico, Ácido e Venenoso)|0,675 PH|
|+1 em Teste de Perícia|0,12 PH|
|+1 em um Atributo|1 PH|
|+1 no Atributo de menor valor|0,5 PH|
|+1 de Vigor Máximo|1 PH|
|+1,5 metro de Deslocamento Terrestre|0,3 PH|
|+1,5 metro de alcance Corpo a Corpo|0,6 PH|
|+1,5 metro de alcance de Ataques à Distância (a partir de +30 metros é gratuito)|0,1 PH|
|+1 PV Máximo|0,05 PH|
|+1 PM Máximo|0,15 PH|
|+1 PV Máximo por Nível|0,5 PH|
|+1 PM Máximo por Nível|1 PH|
|1 de Regeneração de PV (por Turno)|1 PH|
|1 de Regeneração de PM (por Turno)|2 PH|
|1 PV Temporário por Descanso|0,03 PH|
|1 PM Temporário por Descanso|0,06 PH|
|+1 Idioma|0,1 PH|
|+1,5 metro de Visão no Escuro|0,08 PH|
|+1,5 metro de Visão na Penumbra|0,03 PH|
|+1,5 metro de Deslocamento Aquático|0,15 PH|
|+1,5 metro de Deslocamento Vertical|0,15 PH|
|+1,5 metro de Deslocamento Subterrâneo|0,3 PH|
|+1,5 metro de Deslocamento Aéreo|0,3 PH|
|Imunidade a dano de Queda Livre|0,1 PH|
|Efeito utilitário menor|0,3 PH|

Efeitos utilitários menores são efeitos situacionais, sem impacto direto no combate e que não são Condições, como respirar debaixo d'água, escalar paredes ou falar com animais.

#### Equivalências

- **Vantagem ou Desvantagem**: valem 3 pontos do bônus equivalente. Por exemplo, Vantagem em Testes de uma Perícia vale 3 x 0,12 PH.
- **Imunidade a um tipo de dano**: custa 4 PH (ou seja, tem que ter algum desconto).
- **Imunidade a uma Condição negativa**: custa metade do preço da Condição por 1 Rodada (seção 2.5). Em Condições com valores, usa-se o preço do maior valor.

#### Resultados garantidos

Alguns efeitos garantem o resultado de Testes. Um efeito que diga que o alvo sempre falha ou sempre é bem-sucedido garante uma Falha ou um Sucesso normais, e apenas um efeito que cite o crítico garante uma Falha Crítica ou um Sucesso Crítico (Capítulo 1.5). Os preços partem de pontos equivalentes do Bônus de Teste: Falha ou Sucesso garantidos valem 8 pontos, e um crítico garantido vale 12 pontos (1,5 vez). Cada ponto custa o preço do bônus equivalente da seção 2.1, e os resultados custam o mesmo quando beneficiam ou prejudicam. Os preços a seguir são permanentes, e efeitos temporários seguem a seção 2.5.

|Efeito|Uma Perícia|Desviar|Salvaguardas de um Atributo|Uma Salvaguarda específica|
|---|---|---|---|---|
|Sempre Falha|0,96 PH|8 PH|1,2 PH|0,6 PH|
|Sempre Sucesso|0,96 PH|8 PH|1,2 PH|0,6 PH|
|Sempre Falha Crítica|1,44 PH|12 PH|1,8 PH|0,9 PH|
|Sempre Sucesso Crítico|1,44 PH|12 PH|1,8 PH|0,9 PH|

"Desviar" inclui todos os Testes para Desviar do alvo, contra Ataques Físicos e Mágicos. "Uma Salvaguarda específica" é uma única Salvaguarda, como a próxima que o alvo fizer ou a causada por um efeito específico, e custa metade do preço das Salvaguardas de um Atributo.

### 2.2 Efeitos de Magia

|Efeito|Preço|
|---|---|
|+1 Magia conhecida|0,25 PH|
|Reduz em 1 PM o custo de todas as suas Magias|1,8 PH|
|Reduz em 1 PM o custo das suas Magias de uma categoria|0,9 PH|
|+1 de cura em todas as suas Magias de cura|0,5 PH|
|Metamagia Amplificar em alvo único sem custo adicional de PMs|1 PH|
|Metamagia Amplificar em Área ou Múltiplos Alvos sem custo adicional de PMs|3 PH|
|Outra Metamagia sem custo adicional de PMs|0,5 PH por PM do custo da Metamagia|

### 2.3 Efeitos instantâneos

Efeitos que ocorrem uma única vez e não perduram, causados normalmente por Habilidades Ativas. O preço é por uso.

Os preços de cura e Mana usados aqui são derivados do Custo de Moedas.

|Valor 1 de|Custo|
|---|---|
|1 de Dano causado|1x|
|1 PV recuperado|1,5x|
|1 PM recuperado|3x|

|Efeito|Preço|
|---|---|
|1 de dano|0,1 PH|
|1 instância adicional do dano de um Ataque, no mesmo Ataque|2 PH|
|1 de cura|0,15 PH|
|1 PM restaurado|0,3 PH|
|Empurrar ou puxar o alvo à força (1,5 metro)|0,1 PH|
|Teletransporte (1,5 metro)|0,1 PH|
|Remover uma Condição negativa|metade do preço da Condição por 1 Encontro (em Condições com valores, veja a observação a seguir)|
|1 PV em um servo invocado|0,04 PH|
|1 em Desviar de um servo invocado|0,1 PH|
|1 de Bloqueio em um servo invocado|0,06 PH|
|1 de dano em um servo invocado|0,04 PH|
|1 de Precisão de um servo invocado|0,1 PH|
|1,5 metro de Deslocamento em um servo invocado|0,1 PH|
|1 de Vigor de um servo invocado por Rodada|0,8 PH|

Instâncias adicionais de um Ataque, como em "causa o dano de 3 Ataques", compartilham o mesmo Ataque, e um único Teste para Desviar vale para todas. A primeira instância é paga pelo custo de Vigor do Ataque, e cada uma das demais custa 2 PH antes dos descontos.

Em Condições com valores, remover a Condição inteira usa o preço do valor que o alvo tem, e reduzir o valor custa metade da diferença entre o preço do valor atual e o do valor reduzido, por 1 Encontro.

### 2.4 Efeitos persistentes

Efeitos que se aplicam uma vez por Rodada durante a duração. Eles não seguem a tabela de fatores da seção 2.5.

Os multiplicadores de preço por duração são: 1 Rodada, 1x; 2 Rodadas, 1,5x; 3 Rodadas, 2x; 4 Rodadas, 3x; 1 Encontro, 5x; 1 hora, 15x; mais de 1 hora, 30x. Esses valores são o padrão, mas alguns efeitos podem se diferenciar. Como 1 Encontro conta como 4 Rodadas, o Dano Contínuo, o Dano Persistente em Área e a Regeneração usam o multiplicador 4x nessa duração.

|Efeito|1 Rodada|2 Rodadas|3 Rodadas|4 Rodadas|1 Encontro|
|---|---|---|---|---|---|
|1 de Dano Contínuo|0,1 PH|0,15 PH|0,2 PH|0,3 PH|0,4 PH|
|1 de Dano Persistente em Área (multiplica pela Área)|0,1 PH|0,15 PH|0,2 PH|0,3 PH|0,4 PH|
|1 de Regeneração de PV|0,15 PH|0,225 PH|0,3 PH|0,45 PH|0,6 PH|
|1 de Regeneração de PM|0,3 PH|0,45 PH|0,6 PH|0,9 PH|1,2 PH|
|1 PV Temporário|0,12 PH|0,18 PH|0,24 PH|0,36 PH|0,6 PH|
|1 PM Temporário|0,24 PH|0,36 PH|0,48 PH|0,72 PH|1,2 PH|
|1 de Vigor Temporário|0,1 PH|0,12 PH|0,14 PH|0,16 PH|0,2 PH|

O Vigor Temporário é gasto uma única vez e não é renovado a cada Rodada, como o Vigor Máximo. Por isso, o preço dele cresce devagar com a duração, em vez de seguir os multiplicadores acima. O valor de 1 Rodada, 0,1 PH, é o mesmo de +1 de Vigor Máximo por 1 Rodada (seção 2.5), e a duração maior soma apenas a flexibilidade de escolher quando gastá-lo. Para durações maiores que 1 Encontro, o preço é de 0,3 PH por 1 hora e de 0,4 PH por mais de 1 hora. Sem duração especificada, o Vigor Temporário dura 1 Encontro.

### 2.5 Efeitos temporários e Condições

Os bônus e as penalidades temporários da seção 2.1 custam o preço permanente multiplicado pelo fator da duração.

|Duração|Fator|
|---|---|
|1 Rodada|0,1x|
|2 Rodadas|0,2x|
|3 Rodadas|0,3x|
|4 Rodadas|0,4x|
|1 Encontro|0,7x|
|1 hora|0,9x|
|Mais de 1 hora|1x|

As Condições aplicadas a outras Criaturas seguem a tabela a seguir. Cada preço é o equivalente permanente da Condição, calculado com os preços da seção 2.1 (Vantagem e Desvantagem valem 3 pontos), multiplicado pelo fator de duração da tabela anterior. Os equivalentes usados são: Caído, 4,7 PH; Agarrado, 2,8 PH; Incapacitado, 19 PH; Petrificado, 28,5 PH; Furtivo e Invisível, 3 PH cada. Os cálculos usam um Deslocamento de referência de 9 metros e cerca de 100 PVs Máximos, como no Nível 10.

|Condição aplicada|1 Rodada|2 Rodadas|3 Rodadas|4 Rodadas|1 Encontro|
|---|---|---|---|---|---|
|Caído|0,47 PH|0,94 PH|1,41 PH|1,88 PH|3,29 PH|
|Agarrado|0,28 PH|0,56 PH|0,84 PH|1,12 PH|1,96 PH|
|Incapacitado|1,9 PH|3,8 PH|5,7 PH|7,6 PH|13,3 PH|
|Petrificado|2,85 PH|5,7 PH|8,55 PH|11,4 PH|19,95 PH|
|Furtivo|0,3 PH|0,6 PH|0,9 PH|1,2 PH|2,1 PH|
|Invisível|0,3 PH|0,6 PH|0,9 PH|1,2 PH|2,1 PH|

As Condições com valores seguem a tabela a seguir. O preço de cada valor já inclui os efeitos dos valores anteriores, e os equivalentes permanentes, antes do fator de duração, são:

- **Amedrontado**: 0,8 PH por ponto de penalidade na Precisão e 0,3 PH por 1,5 metro de Deslocamento reduzido (no valor 4, o Deslocamento chega a 0, contado como 9 metros). Valores 1 a 4: 1,9 PH; 4,1 PH; 6,6 PH; 8,2 PH.
- **Atordoado**: 2,35 PH por ponto de valor, que é a penalidade em todos os Testes. Valores 1 a 5: 2,35 PH; 4,7 PH; 7,05 PH; 9,4 PH; 11,75 PH.
- **Debilitado**: 0,12 PH por ponto de penalidade nos valores de 1 a 3 (0,36 PH; 0,6 PH; 0,84 PH). Os valores 4 e 5 são os resultados garantidos de uma Perícia (0,96 PH e 1,44 PH). A Voz não tem valores e custa 0,96 PH.
- **Encantado**: 4,2 PH no valor 1 e 8,4 PH no valor 2.

|Condição aplicada|1 Rodada|2 Rodadas|3 Rodadas|4 Rodadas|1 Encontro|
|---|---|---|---|---|---|
|Amedrontado 1|0,19 PH|0,38 PH|0,57 PH|0,76 PH|1,33 PH|
|Amedrontado 2|0,41 PH|0,82 PH|1,23 PH|1,64 PH|2,87 PH|
|Amedrontado 3|0,66 PH|1,32 PH|1,98 PH|2,64 PH|4,62 PH|
|Amedrontado 4|0,82 PH|1,64 PH|2,46 PH|3,28 PH|5,74 PH|
|Atordoado 1|0,24 PH|0,47 PH|0,71 PH|0,94 PH|1,65 PH|
|Atordoado 2|0,47 PH|0,94 PH|1,41 PH|1,88 PH|3,29 PH|
|Atordoado 3|0,71 PH|1,41 PH|2,12 PH|2,82 PH|4,94 PH|
|Atordoado 4|0,94 PH|1,88 PH|2,82 PH|3,76 PH|6,58 PH|
|Atordoado 5|1,18 PH|2,35 PH|3,53 PH|4,7 PH|8,23 PH|
|Debilitado (Sentido) 1|0,04 PH|0,07 PH|0,11 PH|0,14 PH|0,25 PH|
|Debilitado (Sentido) 2|0,06 PH|0,12 PH|0,18 PH|0,24 PH|0,42 PH|
|Debilitado (Sentido) 3|0,08 PH|0,17 PH|0,25 PH|0,34 PH|0,59 PH|
|Debilitado (Sentido) 4|0,1 PH|0,19 PH|0,29 PH|0,38 PH|0,67 PH|
|Debilitado (Sentido) 5|0,14 PH|0,29 PH|0,43 PH|0,58 PH|1,01 PH|
|Debilitado (Voz)|0,1 PH|0,19 PH|0,29 PH|0,38 PH|0,67 PH|
|Encantado 1|0,42 PH|0,84 PH|1,26 PH|1,68 PH|2,94 PH|
|Encantado 2|0,84 PH|1,68 PH|2,52 PH|3,36 PH|5,88 PH|

A Condição Morto não tem preço neste documento, pois o custo máximo de uma Habilidade é 3 PHs, e matar uma Criatura diretamente custaria muito mais que isso.

A Condição Exausto dura até um Descanso Longo. O preço é pelo valor de exaustão aplicado, já incluindo os efeitos dos valores anteriores, e segue o mesmo cálculo com fator 1x, já que a duração é de mais de 1 hora.

|Valor de exaustão|Preço|
|---|---|
|1|7 PH|
|2|7,9 PH|
|3|19,6 PH|
|4|26,9 PH|
|5|27,8 PH|

### 2.6 Área, alvos e alcance

O multiplicador de Área vale para o preço de todos os efeitos que afetam as Criaturas dentro dela.

O multiplicador depende do peso de Área de cada efeito, que mede o quanto ele pesa no combate. Quanto mais leve o efeito, mais devagar o preço cresce com o tamanho da Área. Uma Habilidade com efeitos de pesos diferentes aplica a cada um o seu próprio multiplicador.

- **Pleno**: dano, cura, restauração de Mana, Dano Contínuo, Dano Persistente em Área, Regeneração, PVs, PMs e Vigor Temporários, Bloqueios, Bloqueios negativos, Imunidades e as Condições Agarrado, Atordoado, Encantado, Incapacitado, Petrificado, Exausto.
- **Reduzido**: as demais Condições, bônus e penalidades (Bônus de Teste, Precisão, Desviar, Atributos, Perícias e Salvaguardas), Deslocamento, empurrar, puxar e teletransporte.
- **Mínimo**: efeitos utilitários, como os efeitos utilitários menores da seção 2.1.

Multiplicadores:

- **Pleno**: 50% a mais por 1,5 metro de raio equivalente até 9 metros, e 20% a mais por 1,5 metro a partir daí. Exemplo: 9 metros = 4x.
- **Reduzido**: 30% a mais por 1,5 metro de raio equivalente até 9 metros, e 12% a mais por 1,5 metro a partir daí. Exemplo: 4,5 metros = 1,9x.
- **Mínimo**: 20% a mais por 1,5 metro de raio equivalente até 9 metros, e 8% a mais por 1,5 metro a partir daí. Exemplo: 9 metros = 2,2x.

|Raio equivalente|Pleno|Reduzido|Mínimo|
|---|---|---|---|
|1,5 metro|1,5x|1,3x|1,2x|
|3 metros|2x|1,6x|1,4x|
|4,5 metros|2,5x|1,9x|1,6x|
|6 metros|3x|2,2x|1,8x|
|7,5 metros|3,5x|2,5x|2x|
|9 metros|4x|2,8x|2,2x|
|Cada 1,5 metro a mais|+0,2x|+0,12x|+0,08x|

Tipos de Área:

- **Esfera e Cilindro**: o raio equivalente é o próprio raio.
- **Cone e Cubo**: o raio equivalente é metade do comprimento (Cone) ou do lado (Cubo), arredondado para cima ao múltiplo de 1,5 metro mais próximo, com mínimo de 1,5 metro.
- **Linha**: o raio equivalente é 1,5 metro para cada 9 metros de comprimento (arredondando para cima), mais 1,5 metro caso a largura seja de 3 metros ou mais.
- **Múltiplos Alvos**: o preço total dos efeitos é multiplicado pela quantidade de alvos escolhidos.

|Alcance|Preço|
|---|---|
|Adjacente e até 9 metros|Gratuito|
|Cada 1,5 metro além de 9 metros|0,08 PH|

Em efeitos de Múltiplos Alvos, o preço de alcance é multiplicado pela quantidade de alvos. Em efeitos de Área, o alcance é pago uma única vez, até o ponto de origem.

## 3. Preço final

Para impedir preços muito baixos ou negativos, o preço final **nunca fica abaixo de 25% do preço bruto**. Ou seja, descontos só funcionam até certo ponto.

A fórmula é:

**Preço Final = max(Preço Bruto x (1 − desconto 1) x (1 − desconto 2) x … − Descontos Fixos, 25% do Preço Bruto)**

Em seguida, aplica-se o arredondamento descrito no início deste documento, com mínimo de 1 PH e máximo de 3 PHs por Habilidade. As Habilidades de Raça são uma exceção (veja a seção 4).

Uma Intensificação (veja o Layout de Habilidades) soma ao preço da Habilidade o preço do efeito adicional, com o desconto do Custo de Mana adicional.

## 4. Habilidades de Raça

O orçamento de Habilidades de uma Raça é de 3 PHs, somando todas as Habilidades de Raça dela. Diferentemente das demais Habilidades, o arredondamento é feito uma única vez, no final:

1. Calcule o Preço Final de cada Habilidade de Raça pela fórmula da seção 3, sem arredondar e sem aplicar o mínimo de 1 PH nem o máximo de 3 PHs.
2. Some os resultados de todas as Habilidades de Raça da Raça.
3. Arredonde apenas o total, conforme a regra do início deste documento. O resultado deve ser 3 PHs, ou seja, a soma deve ficar entre 2,5 e 3,49.

Assim, uma Habilidade muito barata, como uma que custaria 0,15 PH, não precisa ocupar 1 PH inteiro do orçamento.