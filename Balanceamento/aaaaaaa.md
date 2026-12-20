Este documento calcula, em moedas, quanto valem os efeitos de Armas, Armaduras, Escudos e outros itens. O objetivo não é fornecer um balanceamento 100% correto a ser seguido à risca, mas uma ideia de como cada efeito contribui para o todo.

## 0. Regras básicas

**Arredondamento dos Preços (Regra Principal)**: ao finalizar o cálculo, arredonde o resultado de acordo com a faixa de preço:

- menor que 1 PO: use PP e PC, por exemplo, 9 PP 3 PC;
- de 1 PO a 100 PO: use apenas PO;
- maior que 100 PO: use PL e PO. Por exemplo, 100 PO continuam sendo 100 PO, enquanto 205 PO viram 20 PL 5 PO.

A regra de PL e PO vale para os preços apresentados aos jogadores. Como este é um documento de cálculo, os valores aqui podem ser escritos apenas em PO, mesmo acima de 100 PO.

Arredonde sempre pela matemática básica, e não pela regra de arredondamento do Capítulo 1. O custo mínimo de um item é 1 PC. Existem Objetos que custam 0, como uma pedra ou uma folha, mas eles não entram nos cálculos de itens que o jogador pode adquirir.

**Cura, dano e Mana**: como regra geral, curar custa 1,5x o custo de causar dano, porque curar pode impedir que outros recursos sejam gastos. Por exemplo, um mago pode evitar conjurar uma Magia defensiva se tiver uma Poção de Cura. Poções de Cura também podem evitar a morte de personagens e tornariam o combate muito tedioso se pudessem ser tomadas constantemente a um preço baixo. Recuperar Mana custa 2x o valor da cura, totalizando 3x o valor do dano, pois a Mana é muito mais versátil, podendo ser usada para diversas coisas. Resumindo:

|Valor 1 de|Custo|
|---|---|
|1 de Dano causado|1x|
|1 PV recuperado|1,5x|
|1 PM recuperado|3x|

**Bloqueios e dano**: se causar 1 de um tipo de dano custa X, 1 de Bloqueio a um tipo de dano específico custa 1,25x, pois o Bloqueio é passivo e não requer Teste para ser utilizado. Para 1 de Bloqueio Físico ou Mágico, a proporção é de 2x, para 1 de Bloqueio Físico e Mágico ao mesmo tempo, de 3x, e para 1 de todos os Bloqueios (Físico, Mágico, Ácido e Venenoso) ao mesmo tempo, de 5,5x. Resumindo:

|Valor por 1 de dano causado|1 de Bloqueio específico|1 de Bloqueio Físico ou Mágico|1 de Bloqueio Físico e Mágico|1 de todos os Bloqueios|
|---|---|---|---|---|
|1x|1,25x|2x|3x|5,5x|

## 1. Custo base

A moeda base usada é 1 PO. Um item de 1 PC não tem efeito mecânico algum, como a vestimenta básica. Os preços de +1 de Precisão e de +1 em Desviar são iguais e arbitrários, visando um jogo mais barato nos Níveis baixos e mais caro nos Níveis altos.

|Bônus de Precisão e de Desviar|Preço|Bônus de Precisão e de Desviar|Preço|
|---|---|---|---|
|+1|1 PO|+6|250 PO|
|+2|5 PO|+7|500 PO|
|+3|15 PO|+8|750 PO|
|+4|50 PO|+9|1.000 PO|
|+5|150 PO|+10|1.500 PO|

Esses são os preços recomendados caso um item conceda esses valores de uma vez. Se dois itens concedem +1 cada, o preço é 2 PO, e se um único item concede +2, o preço é 5 PO. A grande maioria dos itens não concede bônus do gênero como efeito adicional, então esses preços servem mais como precaução.

### 1.1 Descontos

Alguns efeitos ruins conferem descontos aos itens:

|Efeito|Desconto|
|---|---|
|Desvantagem em uma Perícia|reduz 1/8 do custo total|
|-1,5 metro de Deslocamento|reduz 1/12 do custo total|
|-1 em Desviar|reduz 1/12 do custo total|
|Requer 1 de Vigor e não é um Ataque/Arma/Item Arremessável|reduz 1/12 do custo total|
|Requer uma Salvaguarda para ter efeito e não é um Ataque/Arma/Item Arremessável|reduz 1/16 do custo total|
|Uma vez por Descanso Curto/por qualquer Descanso|reduz 1/8 do custo total|
|Uma vez por Descanso Longo|reduz 1/6 do custo total|
|Uma vez por Encontro|reduz 1/12 do custo total|
|Uma vez por Alvo|reduz 1/12 do custo total|

Caso um desconto da tabela apareça mais de uma vez, cada repetição é aplicada como um novo desconto, sobre o resultado do anterior, até que o conjunto das repetições reduza no máximo 1/2 do custo. O mesmo vale para o Vigor: requerer mais de 1 de Vigor aplica o desconto de 1 de Vigor N vezes, sendo N a quantidade de Vigor exigida. Requisitos e Peso seguem outra regra, somando a fração a cada ponto (veja as seções 1.1.1 e 1.1.2).

Os descontos por fração, incluindo os das seções 1.1.1 e 1.1.2, são multiplicativos: depois de calculado todo o resto, aplique o primeiro desconto ao custo total, o segundo ao resultado do primeiro, e assim por diante. A ordem não altera o resultado. Juntos, eles podem reduzir o preço em no máximo 75%.

**Preço final = max(Preço bruto x (1 − desconto 1) x (1 − desconto 2) x …, 25% do Preço bruto)**

Por exemplo, um item de 64 PO com dois descontos de 1/8 custa 64 x 7/8 = 56 PO após o primeiro e 56 x 7/8 = 49 PO após o segundo.

#### 1.1.1 Requisitos

Quanto maior o requisito, menor o custo. Um requisito de valor X reduz X/24 do custo total, ou seja, cada ponto de requisito reduz 1/24. Todos os pontos de requisito do item são somados em um único desconto.

#### 1.1.2 Peso

Quanto maior o Peso, menor o custo. Cada unidade de Peso reduz 1/32 do custo total. Todas as unidades são somadas em um único desconto.

## 2. Efeitos concedidos por itens

### 2.1 Efeitos permanentes (Passivas)

Aqui não entram o dano causado por Armas nem o Bloqueio concedido por Armaduras e Escudos, apenas Passivas que estejam ativas o tempo todo. Por exemplo, um colar que, quando usado, adiciona +1 de dano a Ataques Físicos.

|Efeito|Preço|Justificativa e acréscimos|
|---|---|---|
|+1 de dano|2 PO|Parece adequado|
|+1 de Bloqueio Físico|4 PO|O custo é superior ao do dano por ter um impacto maior, já que o Bloqueio é passivo, não custa Vigor e não pode ser evitado, ao contrário de um Ataque, que pode ser Desviado|
|+1 de Bloqueio Mágico|4 PO|Igual ao Bloqueio Físico|
|+1 de Bloqueio Físico e Mágico|6 PO|3x o dano|
|+1 de um Bloqueio isolado|2 PO 5 PP|Fração do que os Bloqueios gerais concedem|
|+1 de todos os Bloqueios (Físico, Mágico, Ácido e Venenoso)|11 PO|Bloqueio Físico e Mágico (6 PO) mais os Bloqueios a Dano Ácido e a Dano Venenoso (2 x 2 PO 5 PP)|
|+1,5 metro de alcance Corpo a Corpo|10 PO|O preço triplica a cada iteração, ou seja, +4,5 metros custaria 90 PO|
|+1,5 metro de alcance de Ataque à Distância (até 9 metros é gratuito para Armas à Distância, assim como depois de 48 metros)|1 PO|Parece justo, em geral|
|+1,5 metro de Deslocamento|300 PO|Preço linear|
|+1 em um Teste de Perícia|8 PO|Preço cúbico: parte-se de X = 2, elevado ao cubo, e cada +1 aumenta o X em 1. Por exemplo, +2 custa 3 ao cubo, ou seja, 27 PO|
|1 de Regeneração de PV|45 PO|Mesmo preço de um efeito desses que dure mais de 1 hora|
|1 de Regeneração de PM|90 PO|2x a Regeneração de PV|

### 2.2 Efeitos instantâneos

Efeitos que ocorrem uma única vez e não perduram, como o de uma Poção no momento em que é consumida. Itens Consumíveis também entram aqui. Por isso, são mais baratos: causar 1 de dano, por exemplo, é diferente de ter +1 de dano como Passiva.

|Efeito|Preço|Justificativa e acréscimos|
|---|---|---|
|1 de Dano (alvo único)|5 PP|Preço base, que parece justificável|
|1 de Cura (alvo único)|7 PP 5 PC|1,5x o dano em alvo único|
|1 PM restaurado|1 PO 5 PP|Mana tem mais implicações do que apenas 1 PV|
|1 de Dano causado (por 1,5 metro de área)|7 PP 5 PC|1,5x o dano em alvo único|
|1 de PV Temporário|22 PO 5 PP|Mesmo preço de um efeito desses que dure mais de 1 hora|
|1 de PM Temporário|45 PO|2x o PV Temporário|

Cada 1,5 metro a mais no raio da Área de um dano em área multiplica o preço base por 1,5. Por exemplo, 3 metros de raio custam 1,5x o preço de 1,5 metro (2,25x o do alvo único), e 4,5 metros custam 2,25x o de 1,5 metro (3,375x o do alvo único). Para precificar um dano em área, multiplique o preço de dano da tabela acima por esse fator. Resumindo:

**Preço = Y x 1,5^(X ÷ 1,5)**, em que Y é 5 PP a cada ponto de dano e X é o raio da Área em metros (múltiplo de 1,5).

### 2.3 Efeitos duradouros, mas não permanentes

Esses efeitos custam uma fração dos permanentes. Quando existe um preço permanente correspondente, ele é o teto: um efeito temporário nunca custa mais que o permanente. A exceção são os bônus de Precisão e de Desviar: como os preços permanentes da seção 1 são arbitrários e baixos de propósito, os efeitos temporários seguem a tabela abaixo e podem custar mais que o permanente.

O Dano Contínuo é mais forte que o dano normal e, para cada ponto, custa 1,5x o preço do dano instantâneo, pois, uma vez atingido, o alvo continua recebendo dano sem poder resistir com uma Salvaguarda, Desviar dele ou reduzi-lo com Bloqueios. A Regeneração é similar, já que o efeito é passivo, não requerendo Vigor nem sequer uma Ação Livre. O Dano Persistente em Área não é Dano Contínuo (veja a seção 2.4).

Os multiplicadores de preço por duração são: 1 Rodada, 1x; 2 Rodadas, 1,5x; 3 Rodadas, 2x; 4 Rodadas, 3x; 1 Encontro, 5x; 1 hora, 15x; mais de 1 hora, 30x. Esses valores são o padrão, mas alguns itens podem se diferenciar. Como 1 Encontro conta como 4 Rodadas, o Dano Contínuo, a Regeneração e os PVs Temporários usam o multiplicador 4x nessa duração.

|Efeito|Preço por 1 Rodada|Preço por 2 Rodadas|Preço por 3 Rodadas|Preço por 4 Rodadas|Preço por 1 Encontro|Preço por 1 hora|Preço por mais de 1 hora|
|---|---|---|---|---|---|---|---|
|1 de Dano Contínuo|7 PP 5 PC|1 PO 1 PP 3 PC|1 PO 5 PP|2 PO 2 PP 5 PC|3 PO|11 PO 2 PP 5 PC|22 PO 5 PP|
|1 de PV Temporário|7 PP 5 PC|1 PO 1 PP 3 PC|1 PO 5 PP|2 PO 2 PP 5 PC|3 PO|11 PO 2 PP 5 PC|22 PO 5 PP|
|1 de PM Temporário|1 PO 5 PP|2 PO 2 PP 5 PC|3 PO|4 PO 5 PP|7 PO 5 PP|22 PO 5 PP|45 PO|
|1 de Vigor Temporário|1 PO 2 PP 5 PC|1 PO 5 PP|1 PO 7 PP 5 PC|2 PO|2 PO 5 PP|3 PO 7 PP 5 PC|5 PO|
|1 de Regeneração de PV|1 PO 5 PP|2 PO 2 PP 5 PC|3 PO|4 PO 5 PP|6 PO|22 PO 5 PP|45 PO|
|1 de Regeneração de PM|3 PO|4 PO 5 PP|6 PO|9 PO|12 PO|45 PO|90 PO|
|+1 de Precisão|3 PO|4 PO 5 PP|6 PO|9 PO|15 PO|45 PO|90 PO|
|+1 em Desviar|3 PO|4 PO 5 PP|6 PO|9 PO|15 PO|45 PO|90 PO|
|+1 de Bloqueio isolado|8 PC|1 PP 3 PC|1 PP 7 PC|2 PP 5 PC|4 PP 2 PC|1 PO 2 PP 5 PC|2 PO 5 PP|
|+1 de Bloqueio Físico ou Mágico|1 PP 3 PC|2 PP|2 PP 7 PC|4 PP|6 PP 7 PC|2 PO|4 PO|
|+1 de todos os Bloqueios (Físico, Mágico, Ácido e Venenoso)|3 PP 7 PC|5 PP 5 PC|7 PP 3 PC|1 PO 1 PP|1 PO 8 PP 3 PC|5 PO 5 PP|11 PO|
|Aumenta em 1 o valor de um Atributo|5 PO|7 PO 5 PP|10 PO|15 PO|25 PO|120 PO|240 PO|
|+1,5 metro de Deslocamento|10 PO|15 PO|20 PO|30 PO|50 PO|150 PO|300 PO|
|Recebe uma Condição positiva|10 PO|15 PO|20 PO|30 PO|50 PO|150 PO|300 PO|
|Outros efeitos menores|4 PP|6 PP|8 PP|1 PO 2 PP|2 PO|7 PO 5 PP|15 PO|

Outros efeitos menores são efeitos situacionais ou de utilidade, sem impacto direto no combate e que não são Condições, como respirar debaixo d'água, escalar paredes ou enxergar no escuro.

Os preços de Bloqueio partem do preço permanente da seção 2.1, que é o teto: o valor de mais de 1 hora é igual ao permanente, e os demais seguem os multiplicadores acima.

Os PVs Temporários custam metade da Regeneração, pois não contam como instância de cura, ou seja, não diminuem o poder da Condição Morrendo nem se beneficiam de Habilidades e efeitos que melhorem as curas.

O Vigor Temporário é gasto uma única vez e não é renovado a cada Rodada, como o Vigor Máximo. Por isso, o preço dele cresce devagar com a duração, em vez de seguir os multiplicadores acima. Os valores seguem a proporção usada nos demais efeitos temporários entre PMs e PO, de 2,5 PO para cada PM do documento Custos de Mana, e usam o preço de 1 Encontro como base para 1 hora (1,5x) e mais de 1 hora (2x). Sem duração especificada, o Vigor Temporário dura 1 Encontro.

### 2.4 Dano Persistente em Área

Dano causado ao final de cada Turno apenas enquanto a Criatura permanecer na área. Não é Dano Contínuo, pois basta sair da área para que ele deixe de ser causado. Cada instância é cobrada como dano instantâneo em área, uma por Rodada de duração, sem acréscimo. Para a duração de 1 Encontro, contam-se 4 instâncias.

## 3. Valor das Armas

Armas possuem Níveis, assim como as Criaturas. Uma Arma começa no NV 1 e pode ir até o NV 10.

### 3.1 Dano Base no NV 1 e dano à Postura

O Dano Base de uma Arma é um valor fixo, sem rolagem, entre 1 e 15. As Armas custam 2, 3 ou 4 de Vigor por Ataque, e o Traço de Classe delas (veja a seguir) indica a faixa de Dano Base recomendada.

O dano de um Ataque é **Dano Base + Escalas + Outros Bônus de Dano**.

Toda Criatura começa com 30 de Postura. O dano que uma Arma causa à Postura é determinado pelo seu Traço de Classe. Um Traço de Classe pode ser um desses três: Leve, Média e Pesada.

Normalmente, os danos à Postura ficam nessa faixa:

| Traço de Classe | Vigor | Postura por golpe | Postura por Vigor gasto | Vigor gasto para quebrar 30 |
| --------------- | ----- | ----------------- | ----------------------- | --------------------------- |
| Leve            | 2     | 3 a 4             | 1,5 a 2                 | 16 a 20                     |
| Média           | 3     | 6 a 8             | 2 a 2,7                 | 12 a 15                     |
| Pesada          | 4     | 12 a 15           | 3 a 3,75                | 8 a 12                      |

Os Traços de Classe são exclusivos entre si, ou seja, não se pode ter mais de um na mesma Arma.

É possível que uma Arma tenha um dano à Postura mais alto ou mais baixo do que os exemplos da tabela anterior, e isso deverá ser refletido no preço (veja a seção 3.1.1).

Como uma Arma mais pesada gasta mais Vigor por Ataque, o Dano Base recomendado também sobe com o Traço de Classe, para que o dano por Vigor gasto fique parecido entre as categorias. Normalmente, o Dano Base no NV 1 fica nessa faixa:

|Traço de Classe|Vigor|Dano Base|Dano Base por Vigor gasto|
|---|---|---|---|
|Leve|2|1 a 6|0,5 a 3|
|Média|3|4 a 10|1,3 a 3,3|
|Pesada|4|8 a 15|2 a 3,75|

Essas faixas servem de referência, e não de regra: nem toda Arma precisa segui-las.

#### 3.1.1 Preço do Dano Base e do dano à Postura

Cada ponto de Dano Base custa 1 PO 5 PP.

Cada +1 de dano à Postura acima da faixa do Traço de Classe da Arma soma 2 PO ao preço, e cada -1 abaixo dela subtrai 2 PO. O valor é um pouco superior ao do ponto de Dano Base.

#### 3.1.2 Armas com vários tipos

Algumas Armas causam mais de um tipo de dano simultaneamente. O Dano Base de cada tipo é definido na própria Arma, e a soma pode ser igual ou um pouco superior à de uma Arma de um só tipo, já que o Bloqueio é aplicado a cada tipo isoladamente. O preço é o da soma dos valores individuais de dano.

Algumas Armas não causam múltiplos tipos ao mesmo tempo, mas permitem escolher na hora do Ataque. Neste caso, aplica-se uma taxa pela versatilidade de 3 PO por tipo adicional.

### 3.2 Escalas

Uma Arma pode ter até duas Escalas, cada uma com uma letra, de E a S, e associada a um Atributo. Ela não pode ter duas Escalas em um único Atributo. Cada Escala adiciona ao dano um bônus a cada valor par do Atributo associado (2, 4, 6 etc.). O tipo de dano do bônus é um dos tipos que a Arma pode causar, à escolha do jogador. Esses bônus são cumulativos entre si, ou seja, se uma Arma tiver Escala em Força, e o PDJ tiver Força 4, ele recebe os bônus de Força 2 e Força 4. Por exemplo, uma Escala C (+3) em Força, com Força 6, concede +9 de dano (3 + 3 + 3).

Normalmente, uma Arma é evoluída aos poucos ao longo da Campanha para alcançar Escalas e Níveis maiores. No entanto, nada impede o Mestre de conceder uma Arma com Escalas e NV altos como Tesouro, por exemplo. Por isso, as Escalas têm preços individuais, que não refletem o dano que podem causar, mas a raridade, a mão de obra e o preço dos Materiais normalmente necessários para evoluí-las.

| Escala | Bônus de dano por valor par do Atributo | Preço           |
| ------ | --------------------------------------- | --------------- |
| E      | +1                                      | Inclusa na Arma |
| D      | +2                                      | 500 PO          |
| C      | +3                                      | 1.500 PO        |
| B      | +4                                      | 5.000 PO        |
| A      | +5                                      | 10.000 PO       |
| S      | +6                                      | 20.000 PO       |

A letra máxima de uma Escala depende unicamente do Nível da Arma: quanto maior o Nível, mais fortes as Escalas possíveis. Uma Arma sempre começa com pelo menos uma Escala E em um Atributo.

O preço de uma Escala é o que se paga ao comprar uma Arma já com ela e não depende das letras anteriores. Ele é igual ou ligeiramente superior ao custo acumulado de evoluir a Escala passo a passo a partir da E, somando as Pedras de Afinidade e o ferreiro de cada letra intermediária (veja a seção 3.3.2). A diferença é intencional: comprar uma Arma pronta sai mais caro do que ir atrás dos Materiais, o que incentiva a exploração. Por exemplo, uma Escala S custa 20.000 PO ao comprar a Arma pronta, enquanto evoluí-la passo a passo custa 19.000 PO.

Efeitos temporários em Atributos não alteram o bônus das Escalas.

A primeira Escala (E) já está inclusa no preço da Arma. Cada Escala além da primeira soma 500 PO, o mesmo que custa adicioná-la no ferreiro, além do preço da letra dela. Por exemplo, uma Arma com Escala C e Escala D custa 1.500 PO + 500 PO + 500 PO = 2.500 PO a mais do que a mesma Arma só com a Escala E.

### 3.3 Aprimoramento de Armas

Aprimorar uma Arma aumenta o Dano Base dela e torna possíveis Escalas mais poderosas. Cada aprimoramento leva 8 horas, independentemente do NV da Arma, e exige Materiais. Há cinco tipos de Materiais para aprimorar Armas:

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

1. **Progressão esperada, não obrigatória**: o jogador pode aprimorar a Arma antes ou depois do Nível recomendado.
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

#### 3.3.1 Aumento do Dano Base

O Nível da Arma concede um aumento fixo ao Dano Base dela. Esse aumento é metade do Nível novo da Arma, arredondado para baixo.

|Nível|Acréscimo|Dano Base total (exemplo com Dano Base 8)|
|---|---|---|
|NV1|—|8|
|NV2|+1|9|
|NV3|+1|10|
|NV4|+2|12|
|NV5|+2|14|
|NV6|+3|17|
|NV7|+3|20|
|NV8|+4|24|
|NV9|+4|28|
|NV10|+5|33|

#### 3.3.2 Pedras de Afinidade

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

Assim como no aprimoramento de Armas, o ferreiro cobra apenas pela mão de obra, entre 1/4 e 1/3 do custo total, pois conseguir a Pedra de Afinidade é mais difícil do que encontrar um ferreiro habilidoso. O custo acumulado é o que se gasta ao evoluir uma Escala passo a passo a partir da E, somando o custo de cada letra intermediária. Ele é menor ou igual ao preço de comprar uma Arma já com a Escala, na tabela da seção 3.2. Adicionar uma Escala nova custa o mesmo que E → D (500 PO no total), e trocar o Atributo custa 450 PO no total, com o ferreiro cobrando menos por levar metade do tempo.

## 4. Valor das Armaduras

Armaduras concedem Bloqueio Físico e Bloqueio Mágico a quem as veste e possuem Níveis e Escalas, assim como as Armas. Uma Armadura começa no NV 1 e pode ir até o NV 10. Tudo o que esta seção não definir de outra forma segue o que foi estabelecido para as Armas na seção 3.

### 4.1 Bloqueio base no NV 1 e Postura

Toda Armadura possui um valor de Bloqueio Físico e um de Bloqueio Mágico no NV 1, cada um entre 1 e 15. Os dois podem ser diferentes entre si. Esses valores são o Bloqueio base da Armadura.

O preço é de 4 PO por ponto de Bloqueio Físico e 4 PO por ponto de Bloqueio Mágico. Os pontos concedidos em ambos ao mesmo tempo seguem o preço do Bloqueio Físico e Mágico, ou seja, 6 PO por par de pontos em vez de 8 PO. Resumindo:

**Preço do Bloqueio = 4 PO x Bloqueio Físico + 4 PO x Bloqueio Mágico − 2 PO x o menor dos dois Bloqueios**

Por exemplo, uma Armadura com 10 de Bloqueio Físico e 5 de Bloqueio Mágico tem Preço do Bloqueio de 40 PO + 20 PO − 10 PO = 50 PO, antes dos descontos.

Uma Armadura também possui um Traço de Classe, e as opções são as mesmas das Armas: Leve, Média e Pesada. Ela concede uma quantidade de Postura, que aumenta a Postura que o PDJ possui enquanto estiver com a Armadura vestida.

Normalmente, a Postura concedida no NV 1 fica nessa faixa:

|Traço de Classe|Postura concedida|Postura total (30 + Armadura)|
|---|---|---|
|Leve|4 a 6|34 a 36|
|Média|8 a 12|38 a 42|
|Pesada|15 a 20|45 a 50|

Essas faixas servem de referência, e não de regra: nem toda Armadura precisa segui-las.

Cada ponto de Postura concedido custa 1 PO, somado ao Preço do Bloqueio:

**Preço base = Preço do Bloqueio + 1 PO x Postura concedida**

### 4.2 Penalidade para Desviar

Algumas Armaduras reduzem a capacidade de Desviar de quem as veste. Cada -1 em Desviar concede um desconto de 1/12 do custo total. A regra de repetição dos descontos vale normalmente: com -2 em Desviar, o desconto de 1/12 é aplicado duas vezes em sequência, com -3, três vezes, e assim por diante, até reduzir no máximo 1/2 do custo.

Esse desconto é multiplicativo com os de Requisitos e de Peso, e o teto de 75% continua valendo.

### 4.3 Níveis das Armaduras

O Nível de uma Armadura não influencia o Bloqueio dela, mas sim a Postura concedida. O Bloqueio adicional vem das Escalas, na seção 4.4. O bônus de Postura é igual ao aumento de Dano Base que uma Arma recebe ao subir de Nível (veja a seção 3.3.1), ou seja, o acréscimo é igual à metade do Nível novo da Armadura, arredondada para baixo.

Aprimorar o Nível de uma Armadura funciona exatamente como aprimorar uma Arma (veja a seção 3.3): os mesmos Materiais, nas mesmas quantidades, o mesmo preço do ferreiro, as mesmas 8 horas por aprimoramento e a mesma progressão esperada por Nível do personagem. O custo acumulado também é o mesmo: 5.000 PO do NV 1 ao NV 10. Esse valor é somado ao preço de uma Armadura de NV 1 para obter o preço da mesma Armadura no NV indicado. Assim como na Arma, esses preços indicam raridade e esforço, e não o valor do bônus de Postura.

Subir o Nível da Armadura também aumenta a letra máxima das Escalas dela, conforme a tabela de Escala máxima permitida da seção 3.3.

### 4.4 Escalas

Uma Armadura pode ter até duas Escalas, e cada uma possui uma letra de E a S e um Atributo associado, como nas Armas. A diferença é que, em vez de dano, as Escalas da Armadura concedem Bloqueio. O bônus de Bloqueio segue o mesmo cálculo do bônus de dano das Escalas das Armas (veja a seção 3.2): ele é concedido a cada valor par do Atributo associado.

Cada Escala de uma Armadura é Física ou Mágica. Uma Escala Física concede Bloqueio Físico, e uma Escala Mágica concede Bloqueio Mágico. Uma Armadura com duas Escalas pode ter duas Físicas, duas Mágicas ou uma de cada.

Os preços das Escalas são os mesmos da tabela da seção 3.2, e o tipo da Escala, Físico ou Mágico, não altera o preço. Uma Armadura sempre começa com pelo menos uma Escala E em um Atributo, e essa Escala já está inclusa no preço dela. Cada Escala além da primeira soma 500 PO, além do preço da letra dela.

### 4.5 Pedras de Afinidade em Armaduras

As Escalas das Armaduras são aprimoradas com as mesmas Pedras de Afinidade, pelos mesmos preços e custos de ferreiro da seção 3.3.2. A diferença está no que um Fragmento de Afinidade permite fazer: com 1 Fragmento, você pode adicionar uma Escala nova, trocar o Atributo associado a uma Escala ou trocar o tipo de uma Escala entre Física e Mágica. Trocar o Atributo e o tipo ao mesmo tempo é possível e requer apenas um Fragmento.

|Atividade|Tempo necessário|Materiais necessários|Preço cobrado pelo ferreiro|
|---|---|---|---|
|Aprimorar uma Escala existente para a próxima letra|8 h|Depende da letra da Escala|Depende da letra da Escala|
|Adicionar uma Escala nova (máximo de 2)|8 h|1x Fragmento de Afinidade|150 PO|
|Trocar o Atributo e/ou o tipo de uma Escala|4 h|1x Fragmento de Afinidade|100 PO|

Adicionar uma Escala nova custa 500 PO no total, e trocar o Atributo, o tipo ou os dois ao mesmo tempo custa 450 PO no total.

## 5. Valor dos Escudos

Escudos concedem Bloqueio Físico e Bloqueio Mágico de maneira passiva, assim como as Armaduras, e melhoram a Guarda de quem os usa. Eles possuem Níveis, como as Armas e as Armaduras, mas não possuem Escalas. Aprimorar o Nível de um Escudo custa metade do que custa aprimorar uma Armadura.

### 5.1 Bloqueio base no NV 1

Todo Escudo possui um valor de Bloqueio Físico e um de Bloqueio Mágico. Os dois podem ser diferentes entre si, e qualquer um deles pode ser 0. O preço desses valores segue a mesma regra das Armaduras (veja a seção 4.1):

**Preço do Bloqueio = 4 PO x Bloqueio Físico + 4 PO x Bloqueio Mágico − 2 PO x o menor dos dois Bloqueios**

### 5.2 Níveis dos Escudos

O Nível do Escudo adiciona Bloqueio Físico ou Mágico a ele, na mesma progressão das Armas (para o Dano Base) e das Armaduras (para a Postura), ou seja, metade do Nível novo, arredondada para baixo. A cada Nível de Escudo, o jogador escolhe entre o Físico e o Mágico, mas não pode escolher os dois ao mesmo tempo.

Aprimorar um Escudo leva as mesmas 8 horas, usa os mesmos Materiais da seção 3.3 e segue a mesma progressão esperada por Nível do personagem. O custo, porém, é metade do de uma Armadura: 2.500 PO do NV 1 ao NV 10, contra 5.000 PO. Cada aprimoramento pede apenas 1 Material, e o ferreiro cobra uma parcela menor do total do que nas Armas e Armaduras.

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

O custo acumulado é o valor a somar ao preço de um Escudo de NV 1 para obter o preço do mesmo Escudo no NV indicado.

### 5.3 Guarda reforçada

Ao entrar em Guarda com um Escudo, o valor concedido pela Guarda dobra (veja o Capítulo 1.6). Em vez de somar o valor de Força, com mínimo de 0, ao Bloqueio Físico, ao Bloqueio Mágico, ao Bloqueio a Dano Ácido e ao Bloqueio a Dano Venenoso, o Escudo soma o dobro dele. Na prática, é um bônus extra igual ao valor de Força, que só vale durante a Guarda.

Como o bônus depende da Força de quem usa o Escudo, o preço parte de uma Força de referência de 8 no Nível 10, que é o Limite de Atributo desse Nível. Um bônus de +8 em todos os Bloqueios (Físico, Mágico, Ácido e Venenoso) durante 1 Encontro custa cerca de 14 PO 6 PP 7 PC, pois o mesmo bônus permanente custaria 8 x 11 PO = 88 PO (seção 2.1), e um efeito de 1 Encontro custa 1/6 do permanente (5x contra 30x, como na seção 2.3). Arredondado, o preço é de 15 PO.

Esse preço é fixo e igual para todos os Escudos, já que todos dobram a Guarda da mesma forma. O custo de 1 de Vigor para entrar em Guarda é pago com ou sem Escudo, então a Guarda reforçada não concede o desconto por Vigor da seção 1.1. Como o preço é fixo, a Guarda reforçada vale mais para quem tem Força alta, mas essas pessoas também têm mais ouro disponível em Níveis maiores.

### 5.4 Preço final

O preço base de um Escudo de NV 1 é o preço do Bloqueio (seção 5.1) somado aos 15 PO da Guarda reforçada (seção 5.3). Depois disso, aplicam-se os descontos por Requisitos e por Peso da seção 1.1, junto com qualquer outro desconto que caiba ao Escudo. Para um Escudo de Nível maior, soma-se a esse preço o custo acumulado da seção 5.2.

**Preço base = Preço do Bloqueio + 15 PO**

### 5.5 Tipos de Escudo

Cada Escudo também tem um dos três Traços de Classe: Leve, Médio ou Pesado. Eles não entram no cálculo do preço e servem apenas como referência para as Habilidades.

## 6. Valor das Runas

Runas são o que torna um item mágico. Todo item mágico é, no fim, um item com Runas: um efeito mágico transcrito nele por um ferreiro mágico. Esta seção define apenas os limites e os preços. A lista de efeitos disponíveis fica no Capítulo 4.x - Runas.

### 6.1 Limite de Runas

A quantidade de Runas que um item aceita depende do tipo dele.

**Armas, Armaduras e Escudos**: o limite depende do Nível do item, conforme a tabela a seguir. Antes do NV 5, o item não aceita Runas.

|NV do item|Limite de Runas|
|---|---|
|1–4|0|
|5–6|1|
|7–9|2|
|10|3|

**Outros itens**: aceitam apenas 1 Runa. O Mestre decide quando conceder esses itens e quais são.

O limite restringe a quantidade de Runas, e não a raridade. Qualquer item que aceite uma Runa pode recebê-la em qualquer raridade, desde que o jogador consiga pagar. Assim, uma Arma NV 5 pode receber uma Runa Lendária.

### 6.2 Raridades e preços

Toda Runa possui uma de três raridades, e o preço cresce de acordo com ela e reflete o poder da Runa.

- **Runa Rara**: um item raro, mas não absurdamente caro, acessível a quem já está bem avançado na Campanha.
- **Runa Mítica**: bem mais poderosa que a Rara, com um preço que reflete isso.
- **Runa Lendária**: extremamente rara, com um preço enorme.

O custo total de uma Runa é o preço da própria Runa somado ao da transcrição (veja a seção 6.3).

| Raridade | Preço da Runa | Transcrição | Custo total |
| -------- | ------------- | ----------- | ----------- |
| Comum    | 10 PO         | 10 PO       | 35 PO       |
| Incomum  | 100 PO        | 50 PO       | 150 PO      |
| Rara     | 1.500 PO      | 500 PO      | 2.000 PO    |
| Mítica   | 8.000 PO      | 3.000 PO    | 11.000 PO   |
| Lendária | 30.000 PO     | 5.000 PO    | 35.000 PO   |

Como referência, o custo total de cada raridade supera o preço de comprar uma Arma ou Armadura já com uma Escala de força equivalente (veja a seção 3.2): a Rara supera a Escala C (1.500 PO), a Mítica supera a Escala A (10.000 PO) e a Lendária supera a Escala S (20.000 PO).

### 6.3 Ferreiro mágico e transcrição

Apenas um ferreiro mágico pode transcrever Runas. Ele é um mago especializado em ferraria, capaz de extrair o poder mágico de uma Runa e colocá-lo em um item. O jogador diz qual efeito deseja, dentre os efeitos da lista do Capítulo 4.x - Runas, e o ferreiro mágico o transcreve no item. A Runa é consumida na transcrição.

A transcrição leva 1 hora, qualquer que seja a Runa, e é muito custosa para a mente do ferreiro mágico. Por isso, e pelo conhecimento necessário para realizá-la, o preço cobrado é bem superior ao de aprimorar uma Arma comum: é sempre o dobro da mão de obra que um ferreiro comum cobra para aprimorar a Escala de referência da raridade (veja a seção 3.3.2).

|Raridade|Escala de referência|Ferreiro comum|Transcrição|
|---|---|---|---|
|Rara|C (D → C)|250 PO|500 PO|
|Mítica|A (B → A)|1.500 PO|3.000 PO|
|Lendária|S (A → S)|2.500 PO|5.000 PO|

Assim como nos demais serviços de ferreiro, o jogador leva a Runa, e o ferreiro mágico cobra apenas pela transcrição. Quem não tiver a Runa pode comprá-la pelo preço da tabela da seção 6.2, caso algum comerciante a venda.

### 6.4 Transbordar

Ao receber 3 Runas, no caso de Armas, Armaduras e Escudos, ou 1 Runa, no caso dos demais itens, o item fica Transbordando e não pode receber mais Runas, pois o seu poder mágico já é grande demais.

Transbordar não substitui o limite por Nível da seção 6.1. Uma Arma NV 5 com 1 Runa atingiu o limite dela, mas não está Transbordando e pode receber mais Runas ao ser aprimorada.

### 6.5 Remover Runas

Um ferreiro mágico também pode remover uma Runa de um item. A remoção custa metade do preço da transcrição da raridade da Runa, e a Runa removida é perdida para sempre, não podendo ser reaproveitada em outro item. Ao remover uma Runa, um item Transbordando deixa de estar Transbordando.

|Raridade|Preço da remoção|
|---|---|
|Rara|250 PO|
|Mítica|1.500 PO|
|Lendária|2.500 PO|

### 6.6 Preço final

O preço de um item com Runas é o preço do item somado ao custo total de cada Runa transcrita nele.

**Preço do item com Runas = Preço do item + soma dos custos totais das Runas**

Por exemplo, uma Arma NV 10 com duas Escalas S e 3 Runas Lendárias custa, além do preço de uma Arma NV 1 com Escala E, 5.000 PO do Nível, 20.000 PO + 500 PO + 20.000 PO das Escalas e 3 x 35.000 PO das Runas, totalizando 150.500 PO.