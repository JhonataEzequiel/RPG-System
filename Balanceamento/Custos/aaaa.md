Este documento calcula, em moedas, quanto valem os efeitos de Armas, Armaduras, Escudos e outros itens. O objetivo não é fornecer um balanceamento 100% correto a ser seguido à risca, mas uma ideia de como cada efeito contribui para o todo.

## 0. Regras básicas

**Arredondamento dos Preços (Regra Principal)**: ao finalizar o cálculo, arredonde o resultado de acordo com a faixa de preço:

- menor que 1 PO: use PP e PC, por exemplo, 9 PP 3 PC;
- de 1 PO a 100 PO: use apenas PO;
- maior que 100 PO: use PL e PO. Por exemplo, 100 PO continuam sendo 100 PO, enquanto 205 PO viram 20 PL 5 PO.

Arredonde sempre pela matemática básica, e não pela regra de arredondamento do Capítulo 1. O custo mínimo de um item é 1 PC. Existem Objetos que custam 0, como uma pedra ou uma folha, mas eles não entram nos cálculos de itens que o jogador pode adquirir.

**Cura, dano e Mana**: como regra geral, curar custa 1,5x o custo de causar dano, porque curar pode impedir que outros recursos sejam gastos. Por exemplo, um mago pode evitar conjurar uma Magia defensiva se tiver uma Poção de Cura. Poções de Cura também podem evitar a morte de personagens e tornariam o combate muito chato se pudessem ser tomadas constantemente a um preço baixo. Recuperar Mana custa 2x o valor da cura, totalizando 3x o valor do dano, pois a Mana é muito mais versátil, podendo ser usada para diversas coisas. Resumindo:

|Valor 1 de|Custo|
|---|---|
|5 de Dano Causado|1x|
|5 PVs recuperados|1,5x|
|PMs recuperados|3x|

**Bloqueios e dano**: se causar 1 de um tipo de dano custa X, 1 de Bloqueio a um tipo de dano específico custa 1,25x, pois o Bloqueio é passivo e não requer Teste para ser utilizado. Para 1 de Bloqueio Físico ou Mágico, a proporção é de 2x, para 1 de Bloqueio Físico e Mágico ao mesmo tempo, de 3x, e para 1 de todos os Bloqueios (Físico, Mágico, Ácido e Venenoso) ao mesmo tempo, de 5,5x. Resumindo:

|Valor por 5 de dano causado|5 de Bloqueio específico|5 de Bloqueio Físico ou Mágico|5 de Bloqueio Físico e Mágico|5 de todos os Bloqueios|
|---|---|---|---|---|
|1x|1,25x|2x|3x|5,5x|

## 1. Custo base

A moeda base usada é 1 PO. Um item de 1 PC não tem efeito mecânico algum, como a vestimenta básica. Os preços de +1 em Bônus de Teste de Ataque e de +1 em Evasão são iguais e arbitrários, visando um jogo mais barato nos Níveis baixos e mais caro nos Níveis altos.

|Bônus de Teste de Ataque e Evasão|Preço|Bônus de Teste de Ataque e Evasão|Preço|
|---|---|---|---|
|+1|1 PO|+6|250 PO|
|+2|5 PO|+7|500 PO|
|+3|15 PO|+8|750 PO|
|+4|50 PO|+9|1000 PO|
|+5|150 PO|+10|1500 PO|

Esses são os preços recomendados caso um item conceda esses valores de uma vez. Se dois itens concedem +1 cada, o preço é 2 PO, e se um único item concede +2, o preço é 5 PO. A grande maioria dos itens não concede bônus do gênero como efeito adicional, então esses preços servem mais como precaução.

### 1.1 Descontos

Alguns efeitos ruins conferem descontos aos itens:

|Efeito|Desconto|
|---|---|
|Desvantagem em uma Perícia|reduz 1/4 do custo total|
|-1,5 metro de Deslocamento|reduz 1/8 do custo total|
|-1 de Evasão|reduz 1/8 do custo total|
|Requer 2 de Vigor e não é um Ataque/Arma/Item Arremessável|reduz 1/4 do custo total|
|Requer 1 de Vigor e não é um Ataque/Arma/Item Arremessável|reduz 1/8 do custo total|
|Requer uma Salvaguarda para ter efeito e não é um Ataque/Arma/Item Arremessável|reduz 1/8 do custo total|
|Uma vez por Descanso Curto/por qualquer Descanso|reduz 1/4 do custo total|
|Uma vez por Descanso Longo|reduz 1/2 do custo total|
|Uma vez por Encontro|reduz 1/8 do custo total|
|Uma vez por Alvo|reduz 1/8 do custo total|

Caso um desconto da tabela apareça mais de uma vez, divide-se o denominador por 2 a cada repetição, até o máximo de 1/2 do custo total. Por exemplo, -3 metros de Deslocamento equivalem ao desconto de -1,5 metro aplicado duas vezes, ou seja, 1/4. Requisitos e Peso seguem outra regra, somando a fração a cada ponto (veja as seções 1.1.1 e 1.1.2).

Todos os descontos por fração, incluindo os das seções 1.1.1 e 1.1.2, são somados entre si e aplicados ao custo total, depois de calculado todo o resto. A soma deles pode reduzir o preço em no máximo 75%. Como todas as frações têm denominador que divide 32, o jeito mais fácil de somar é converter tudo para x/32: 1/16 vale 2/32, 1/8 vale 4/32, 1/4 vale 8/32 e 1/2 vale 16/32. O teto de 75% equivale a 24/32. Por exemplo, um item com requisito 4 (8/32), 6 de Peso (6/32) e -1,5 metro de Deslocamento (4/32) soma 18/32 de desconto, o que reduz o custo total em 56,25%.

#### 1.1.1 Requisitos

Quanto maior o requisito, menor o custo. Um requisito de valor X reduz X/16 do custo total, ou seja, cada ponto de requisito reduz 1/16.

#### 1.1.2 Peso

Quanto maior o Peso, menor o custo. Cada unidade de Peso reduz 1/32 do custo total.

## 2. Efeitos concedidos por itens

### 2.1 Efeitos permanentes (Passivas)

Aqui não entram o dano causado por Armas nem o Bloqueio concedido por Armaduras e Escudos, apenas Passivas que estejam ativas o tempo todo. Por exemplo, um colar que, quando usado, adiciona +1 de dano a Ataques Físicos.

|Efeito|Preço|Justificativa e acréscimos|
|---|---|---|
|+5 de dano|2 PO|Parece adequado|
|+5 de Bloqueio Físico|4 PO|O custo é superior ao do dano por ter um impacto maior, já que não precisa "acertar" um Teste para que o Bloqueio seja aplicado|
|+5 de Bloqueio Mágico|4 PO|Igual ao Bloqueio Físico|
|+5 de Bloqueio Físico e Mágico|6 PO|3x o dano|
|+5 de um Bloqueio isolado|2 PO 5 PP|Fração do que os Bloqueios gerais concedem|
|+5 de todos os Bloqueios (Físico, Mágico, Ácido e Venenoso)|11 PO|Bloqueio Físico e Mágico (6 PO) mais os Bloqueios a Dano Ácido e a Dano Venenoso (2 x 2 PO 5 PP)|
|+1,5 m de alcance corpo a corpo|10 PO|O preço triplica a cada iteração, ou seja, +4,5 m custaria 90 PO|
|+1,5 m de alcance de Ataque à distância (até 9 m é gratuito para Armas à Distância, assim como depois de 48 m)|1 PO|Parece justo, em geral|
|+1,5 m de Deslocamento|300 PO|Preço linear|
|+1 em um Teste de Perícia|8 PO|Preço cúbico: parte-se de X = 2, elevado ao cubo, e cada +1 aumenta o X em 1. Por exemplo, +2 custa 3 ao cubo, ou seja, 27 PO|
|5 de Regeneração de PV|45 PO|Mesmo preço de um efeito desses que dure mais de uma hora|
|1 de Regeneração de PM|90 PO|2x a Regeneração de PV|

### 2.2 Efeitos instantâneos

Efeitos que ocorrem uma única vez e não perduram, como o de uma Poção no momento em que é consumida. Itens Consumíveis também entram aqui. Por isso, são mais baratos: causar 1 de dano, por exemplo, é diferente de ter +1 de dano como Passiva.

|Efeito|Preço|Justificativa e acréscimos|
|---|---|---|
|5 de Dano (alvo único)|5 PP|Preço base, que parece justificável|
|5 de Cura (alvo único)|7 PP 5 PC|1,5x o dano em alvo único|
|1 PM restaurado|1 PO 5 PP|Mana tem mais implicações do que apenas 1 PV|
|5 de Dano causado (por 1,5 metro de área)|7 PP 5 PC|1,5x o dano em alvo único|
|5 de PV Temporário|22 PO 5 PP|Mesmo preço de um efeito desses que dure mais de uma hora|
|1 de PM Temporário|45 PO|2x o PV Temporário|

Cada 1,5 m a mais no raio da Área de um dano em área multiplica o preço base por 1,5. Por exemplo, 3 metros de raio custam 1,5x o preço de 1,5 metro (2,25x o do alvo único), e 4,5 metros custam 2,25x o de 1,5 metro (3,375x o do alvo único). Para precificar um dano em área, multiplique o preço de dano da tabela acima por esse fator. Resumindo:

**Preço = Y x 1,5^(X ÷ 1,5)**, em que Y é 5 PP a cada 5 pontos de dano e X é o raio da Área em metros (múltiplo de 1,5).

### 2.3 Efeitos duradouros, mas não permanentes

Esses efeitos custam uma fração dos permanentes. Quando existe um preço permanente correspondente, ele é o teto: um efeito temporário nunca custa mais que o permanente. A exceção são os Bônus de Teste de Ataque e a Evasão: como os preços permanentes da seção 1 são arbitrários e baixos de propósito, os efeitos temporários seguem a tabela abaixo e podem custar mais que o permanente.

O Dano Contínuo é mais forte que o dano normal e, para cada 5 pontos, custa 1,5x o preço do dano instantâneo, pois, uma vez atingido, o alvo continua recebendo dano sem poder resistir com uma Salvaguarda, com a Evasão ou com Bloqueios. A Regeneração é similar, já que o efeito é passivo, não requerendo Vigor nem sequer uma Ação Livre. O Dano Persistente em Área não é Dano Contínuo (veja a seção 2.4).

Os multiplicadores de preço por duração são: 1 Rodada, 1x; 2 Rodadas, 1,5x; 3 Rodadas, 2x; 4 Rodadas, 3x; 1 Encontro, 5x; 1 hora, 15x; mais de 1 hora, 30x. Esses valores são o padrão, mas alguns itens podem se diferenciar.

|Efeito|Preço por 1 Rodada|Preço por 2 Rodadas|Preço por 3 Rodadas|Preço por 4 Rodadas|Preço por 1 Encontro|Preço por 1 hora|Preço por mais de uma hora|
|---|---|---|---|---|---|---|---|
|5 de Dano Contínuo|7 PP 5 PC|1 PO 1 PP 3 PC|1 PO 5 PP|2 PO 2 PP 5 PC|3 PO 7 PP 5 PC|11 PO 2 PP 5 PC|22 PO 5 PP|
|5 de PV Temporário|7 PP 5 PC|1 PO 1 PP 3 PC|1 PO 5 PP|2 PO 2 PP 5 PC|3 PO 7 PP 5 PC|11 PO 2 PP 5 PC|22 PO 5 PP|
|1 de PM Temporário|1 PO 5 PP|2 PO 2 PP 5 PC|3 PO|4 PO 5 PP|7 PO 5 PP|22 PO 5 PP|45 PO|
|1 de Vigor Temporário|1 PO 2 PP 5 PC|1 PO 5 PP|1 PO 7 PP 5 PC|2 PO|2 PO 5 PP|3 PO 7 PP 5 PC|5 PO|
|5 de Regeneração de PV|1 PO 5 PP|2 PO 2 PP 5 PC|3 PO|4 PO 5 PP|7 PO 5 PP|22 PO 5 PP|45 PO|
|1 de Regeneração de PM|3 PO|4 PO 5 PP|6 PO|9 PO|15 PO|45 PO|90 PO|
|+1 em Bônus de Teste de Ataques|3 PO|4 PO 5 PP|6 PO|9 PO|15 PO|45 PO|90 PO|
|+1 na Evasão|3 PO|4 PO 5 PP|6 PO|9 PO|15 PO|45 PO|90 PO|
|+5 de Bloqueio isolado|8 PC|1 PP 3 PC|1 PP 7 PC|2 PP 5 PC|4 PP 2 PC|1 PO 2 PP 5 PC|2 PO 5 PP|
|+5 de Bloqueio Físico ou Mágico|1 PP 3 PC|2 PP|2 PP 7 PC|4 PP|6 PP 7 PC|2 PO|4 PO|
|+5 de todos os Bloqueios (Físico, Mágico, Ácido e Venenoso)|3 PP 7 PC|5 PP 5 PC|7 PP 3 PC|1 PO 1 PP|1 PO 8 PP 3 PC|5 PO 5 PP|11 PO|
|Aumenta em 1 o valor de um Atributo|5 PO|7 PO 5 PP|10 PO|15 PO|25 PO|120 PO|240 PO|
|+1,5 metro de Deslocamento|10 PO|15 PO|20 PO|30 PO|50 PO|150 PO|300 PO|
|Recebe uma Condição positiva|10 PO|15 PO|20 PO|30 PO|50 PO|150 PO|300 PO|
|Outros efeitos menores|4 PP|6 PP|8 PP|1 PO 2 PP|2 PO|7 PO 5 PP|15 PO|

Outros efeitos menores são efeitos situacionais ou de utilidade, sem impacto direto no combate e que não são Condições, como respirar debaixo d'água, escalar paredes ou enxergar no escuro.

Os preços de Bloqueio partem do preço permanente da seção 2.1, que é o teto: o valor de mais de uma hora é igual ao permanente, e os demais seguem os multiplicadores acima.

Os PVs Temporários custam metade da Regeneração, pois não contam como instância de cura, ou seja, não diminuem o poder da Condição Morrendo nem se beneficiam de Habilidades e efeitos que melhorem as curas.

O Vigor Temporário é gasto uma única vez e não é renovado a cada Rodada, como o Vigor Máximo. Por isso, o preço dele cresce devagar com a duração, em vez de seguir os multiplicadores acima. Os valores seguem a proporção usada nos demais efeitos temporários entre PMs e PO, de 2,5 PO para cada PM do documento Custos de Mana, e usam o preço de 1 Encontro como base para 1 hora (1,5x) e mais de uma hora (2x). Sem duração especificada, o Vigor Temporário dura 1 Encontro.

### 2.4 Dano Persistente em Área

Dano causado ao final de cada Turno apenas enquanto a Criatura permanecer na área. Não é Dano Contínuo, pois basta sair da área para que ele deixe de ser causado. Cada instância é cobrada como dano instantâneo em área, uma por Rodada de duração, sem acréscimo. Para a duração de 1 Encontro, contam-se 8 instâncias.

## 3. Valor das Armas

Armas possuem Níveis, assim como as Criaturas. Uma Arma começa no NV 1 e pode ir até o NV 10.

### 3.1 Dano base no NV 1

O Dano Base de uma Arma é um valor fixo, sem rolagem, entre 1 e 15 no NV 1 (10 a 78 no NV 10), qualquer que seja o custo de Vigor. As Armas custam 2, 3 ou 4 de Vigor.

O dano de um Ataque é **(Dano Base + Escalas) x (Vigor ÷ 2) + Outros Bônus de Dano que não sejam de Escalas**, arredondado para baixo.

#### 3.1.1 Preço do Dano Base

Cada ponto de Dano Base custa 1 PO 5 PP, qualquer que seja o custo de Vigor.

#### 3.1.2 Armas com vários tipos

Algumas Armas causam mais de um tipo de dano simultaneamente. O Dano Base de cada tipo é definido na própria Arma, e a soma pode ser igual ou um pouco superior à de uma Arma de um só tipo, já que o Bloqueio é aplicado a cada tipo isoladamente. O preço é o da soma dos valores. Por exemplo, uma Maça Estrela com 3 de Dano Perfurante e 3 de Dano de Impacto custa 9 PO.

Há uma taxa  para permitem escolher entre eles ao invés de causar os dois ao mesmo tempo. Isso se dá por conta da Arma que tenha dois tipos simultâneos ter que lidar com dois Bloqueios diferentes. A taxa é de 3 PO, e se chama taxa de versatilidade.

### 3.2 Escalas

Uma Arma pode ter até duas Escalas, cada uma com uma letra, de E a S, e associada a um Atributo. Cada Escala adiciona ao dano um bônus. Este bônus é adicionado a cada valor par de Atributo, e depende da letra da Escala. O tipo de dano do bônus é um dos tipos que a Arma pode causar, à escolha do jogador.

Normalmente, uma Arma é evoluída aos poucos ao longo da Campanha para alcançar Escalas e Níveis maiores. No entanto, nada impede o Mestre de conceder uma Arma com Escalas e NV altos como Tesouro, por exemplo. Por isso, as Escalas têm preços individuais, que não refletem o dano que podem causar, mas a raridade, a mão de obra e o preço dos Materiais normalmente necessários para evoluí-las.

| Escala | Bônus de danoconcedido nos valores pares do Atributo (2, 4, 6 etc.) | Preço           |
| ------ | ------------------------------------------------------------------- | --------------- |
| E      | +1                                                                  | Inclusa na Arma |
| D      | +2                                                                  | 500 PO          |
| C      | +3                                                                  | 1500 PO         |
| B      | +4                                                                  | 5000 PO         |
| A      | +5                                                                  | 10000 PO        |
| S      | +6                                                                  | 20000 PO        |

A letra máxima de uma Escala depende unicamente do Nível da Arma: quanto maior o Nível, mais fortes as Escalas possíveis. Uma Arma sempre começa com pelo menos uma Escala E em um Atributo.

O preço de uma Escala é o que se paga ao comprar uma Arma já com ela e não depende das letras anteriores. Ele é igual ou ligeiramente superior ao custo acumulado de evoluir a Escala passo a passo a partir da E, somando as Pedras de Afinidade e o ferreiro de cada letra intermediária (veja a seção 3.3.2). A diferença é intencional: comprar uma Arma pronta sai mais caro do que ir atrás dos Materiais, o que incentiva a exploração. Por exemplo, uma Escala S custa 20000 PO ao comprar a Arma pronta, enquanto evoluí-la passo a passo custa 19000 PO.

O bônus é somado ao Dano Base antes da multiplicação pelo Vigor (seção 3.1). Efeitos temporários em Atributos não o alteram.

A primeira Escala (E) já está inclusa no preço da Arma. Cada Escala além da primeira soma 500 PO, o mesmo que custa adicioná-la no ferreiro, além do preço da letra dela. Por exemplo, uma Arma com Escala C e Escala D custa 1500 PO + 500 PO + 500 PO = 2500 PO a mais do que a mesma Arma só com a Escala E.

### 3.3 Aprimoramento de Armas

Aprimorar uma Arma aumenta o dano base dela e torna possíveis Escalas mais poderosas. Cada aprimoramento leva 8 horas, independentemente do NV da Arma, e exige Materiais. Há cinco tipos de Materiais para aprimorar Armas:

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
|Pedras Primordiais|1000 PO|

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
|NV 5 → 6|Núcleo Mineral|2|150 PO|450 PO|1150 PO|
|NV 6 → 7|Núcleo Mineral|3|150 PO|600 PO|1750 PO|
|NV 7 → 8|Núcleo Ancestral|2|250 PO|750 PO|2500 PO|
|NV 8 → 9|Núcleo Ancestral|3|250 PO|1000 PO|3500 PO|
|NV 9 → 10|Pedra Primordial|1|500 PO|1500 PO|5000 PO|

O ferreiro cobra apenas pela mão de obra, e os Materiais são levados pelo jogador. Comprando os Materiais, o custo total é a soma dos Materiais com o ferreiro. O custo acumulado é o valor a somar ao preço de uma Arma de NV 1 para obter o preço da mesma Arma no NV indicado.

A progressão esperada por Nível do personagem é:

| Nível do personagem | Nível esperado da Arma |
| ------------------- | ---------------------- |
| 1–2                 | 1                      |
| 3–4                 | 2                      |
| 5–6                 | 3                      |
| 7–8                 | 4                      |
| 9–10                | 5                      |
| 11–12               | 6                      |
| 13–14               | 7                      |
| 15–16               | 8                      |
| 17–18               | 9                      |
| 19–20               | 10                     |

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

#### 3.3.1 Aumento de dano base

Sempre que subir o Nível da Arma o dano base aumenta em um total igual ao Nível atual da Arma dividido por dois. A tabela seria:

| Nível | Acréscimo | Dano total (exemplo base 8) |
| ----- | --------- | --------------------------- |
| NV1   | —         | 8                           |
| NV2   | +1        | 9                           |
| NV3   | +1        | 10                          |
| NV4   | +2        | 12                          |
| NV5   | +2        | 14                          |
| NV6   | +3        | 17                          |
| NV7   | +3        | 20                          |
| NV8   | +4        | 24                          |
| NV9   | +4        | 28                          |
| NV10  | +5        | 33                          |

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
|Aprimorar uma Escala existente para a próxima letra|8h|Depende da letra da Escala|Depende da letra da Escala|
|Adicionar uma Escala nova (máximo de 2)|8h|1x Fragmento de Afinidade|150 PO|
|Trocar o Atributo associado a uma Escala por outro|4h|1x Fragmento de Afinidade|100 PO|

|Item|Preço por unidade|
|---|---|
|Fragmentos de Afinidade|350 PO|
|Cristais de Afinidade|750 PO|
|Núcleos de Afinidade|1750 PO|
|Essências de Afinidade|3500 PO|
|Relíquias de Afinidade|7500 PO|

|Aprimoramento da Escala|Material|Quantidade necessária|Preço cobrado pelo ferreiro|Custo total comprando os Materiais|Custo acumulado|
|---|---|---|---|---|---|
|Escala E → D|Fragmento de Afinidade|1|150 PO|500 PO|500 PO|
|Escala D → C|Cristal de Afinidade|1|250 PO|1000 PO|1500 PO|
|Escala C → B|Núcleo de Afinidade|1|750 PO|2500 PO|4000 PO|
|Escala B → A|Essência de Afinidade|1|1500 PO|5000 PO|9000 PO|
|Escala A → S|Relíquia de Afinidade|1|2500 PO|10000 PO|19000 PO|

Assim como no aprimoramento de Armas, o ferreiro cobra apenas pela mão de obra, entre 1/4 e 1/3 do custo total, pois conseguir a Pedra de Afinidade é mais difícil do que encontrar um ferreiro habilidoso. O custo acumulado é o que se gasta ao evoluir uma Escala passo a passo a partir da E, somando o custo de cada letra intermediária. Ele é menor ou igual ao preço de comprar uma Arma já com a Escala, na tabela da seção 3.2. Adicionar uma Escala nova custa o mesmo que E → D (500 PO no total), e trocar o Atributo custa 450 PO no total, com o ferreiro cobrando menos por levar metade do tempo.

## 4. Valor das Armaduras

Armaduras concedem Bloqueio Físico e Bloqueio Mágico a quem as veste e possuem Níveis e Escalas, assim como as Armas. Uma Armadura começa no NV 1 e pode ir até o NV 10. Tudo o que esta seção não definir de outra forma segue o que foi estabelecido para as Armas na seção 3.

### 4.1 Bloqueio base no NV 1

Toda Armadura possui um valor de Bloqueio Físico e um de Bloqueio Mágico no NV 1, cada um entre 1 e 11. Os dois podem ser diferentes entre si. Esses valores são o Bloqueio base da Armadura.

O preço é de 4 PO por ponto de Bloqueio Físico e 4 PO por ponto de Bloqueio Mágico. Os pontos concedidos em ambos ao mesmo tempo seguem o preço do Bloqueio Físico e Mágico, ou seja, 6 PO por par de pontos em vez de 8 PO. Resumindo:

**Preço base = 4 PO x Bloqueio Físico + 4 PO x Bloqueio Mágico − 2 PO x o menor dos dois Bloqueios**

Por exemplo, uma Armadura com 10 de Bloqueio Físico e 5 de Bloqueio Mágico custa 40 PO + 20 PO − 10 PO = 50 PO antes dos descontos. Como a Armadura é passiva e não gasta Vigor, não existe multiplicador de preço por Vigor, como o da seção 3.1.1.

### 4.2 Penalidade de Evasão

Algumas Armaduras reduzem a Evasão de quem as veste. Cada 1 de Evasão reduzido concede um desconto de 1/8 do custo total (veja a seção 1.1), o mesmo de -1,5 metro de Deslocamento. A regra de repetição dos descontos vale normalmente: -2 de Evasão reduz 1/4 do custo total, e -3 ou mais reduz 1/2.

Esse desconto é somado aos de Requisitos e de Peso, e o teto de 75% continua valendo. Por exemplo, a Armadura de 50 PO do exemplo anterior, com requisito 4 (8/32), 6 de Peso (6/32) e -1 de Evasão (4/32), soma 18/32 de desconto. O preço final é 50 PO x 14/32 = 21,875 PO, ou seja, 22 PO.

### 4.3 Níveis das Armaduras

O Nível da Armadura funciona de maneira similar ao das Armas, mas afetando o Bloqueio Físico e o Bloqueio Mágico base dela. Por exemplo, uma Armadura com 10 de Bloqueio Físico e 5 de Bloqueio Mágico no NV 1 concede 100 de Bloqueio Físico e 50 de Bloqueio Mágico no NV 10. O Nível multiplica apenas o Bloqueio base, e não o bônus de Bloqueio das Escalas.

Aprimorar o Nível de uma Armadura funciona exatamente como aprimorar uma Arma (veja a seção 3.3): os mesmos Materiais, nas mesmas quantidades, o mesmo preço do ferreiro, as mesmas 8 horas por aprimoramento e a mesma progressão esperada por Nível do personagem. O custo acumulado também é o mesmo: 5000 PO do NV 1 ao NV 10. Esse valor é somado ao preço de uma Armadura de NV 1 para obter o preço da mesma Armadura no NV indicado. Assim como na Arma, esses preços indicam raridade e esforço, e não o valor do Bloqueio que o Nível concede.

Subir o Nível da Armadura também aumenta a letra máxima das Escalas dela, conforme a tabela de Escala máxima permitida da seção 3.3.

### 4.4 Escalas

Uma Armadura pode ter até duas Escalas, e cada uma possui uma letra de E a S e um Atributo associado, como nas Armas. A diferença é que, em vez de dano, as Escalas da Armadura concedem Bloqueio. O bônus é igual ao valor permanente do Atributo (efeitos temporários não o alteram) multiplicado pela letra: E concede 1x, D 2x, C 3x, B 4x, A 5x e S 6x o valor do Atributo.

Cada Escala de uma Armadura é Física ou Mágica. Uma Escala Física concede Bloqueio Físico, e uma Escala Mágica concede Bloqueio Mágico. Uma Armadura com duas Escalas pode ter duas Físicas, duas Mágicas ou uma de cada. Por exemplo, uma Escala B Física associada à Força, com Força 6, concede 24 de Bloqueio Físico.

Os preços das Escalas são os mesmos da tabela da seção 3.2, e o tipo da Escala, Físico ou Mágico, não altera o preço. Uma Armadura sempre começa com pelo menos uma Escala E em um Atributo, e essa Escala já está inclusa no preço dela. Cada Escala além da primeira soma 500 PO, além do preço da letra dela.

### 4.5 Pedras de Afinidade em Armaduras

As Escalas das Armaduras são aprimoradas com as mesmas Pedras de Afinidade, pelos mesmos preços e custos de ferreiro da seção 3.3.2. A diferença está no que um Fragmento de Afinidade permite fazer: com 1 Fragmento, você pode adicionar uma Escala nova, trocar o Atributo associado a uma Escala ou trocar o tipo de uma Escala entre Física e Mágica. Trocar o Atributo e o tipo ao mesmo tempo é possível e requer apenas um Fragmento.

|Atividade|Tempo necessário|Materiais necessários|Preço cobrado pelo ferreiro|
|---|---|---|---|
|Aprimorar uma Escala existente para a próxima letra|8h|Depende da letra da Escala|Depende da letra da Escala|
|Adicionar uma Escala nova (máximo de 2)|8h|1x Fragmento de Afinidade|150 PO|
|Trocar o Atributo e/ou o tipo de uma Escala|4h|1x Fragmento de Afinidade|100 PO|

Adicionar uma Escala nova custa 500 PO no total, e trocar o Atributo, o tipo ou os dois ao mesmo tempo custa 450 PO no total.

## 5. Valor dos Escudos

Escudos concedem Bloqueio Físico e Bloqueio Mágico de maneira passiva, assim como as Armaduras, e melhoram a Guarda de quem os usa. Eles possuem Níveis, como as Armas e as Armaduras, mas não possuem Escalas. Aprimorar o Nível de um Escudo custa metade do que custa aprimorar uma Armadura.

### 5.1 Bloqueio base no NV 1

Todo Escudo possui um valor de Bloqueio Físico e um de Bloqueio Mágico. Os dois podem ser diferentes entre si, e qualquer um deles pode ser 0. O preço desses valores segue a mesma regra das Armaduras (veja a seção 4.1):

**Preço do Bloqueio = 4 PO x Bloqueio Físico + 4 PO x Bloqueio Mágico − 2 PO x o menor dos dois Bloqueios**

### 5.2 Níveis dos Escudos

O Nível do Escudo multiplica o Bloqueio Físico e o Bloqueio Mágico base dele, exatamente como nas Armaduras (veja a seção 4.3). Por exemplo, um Escudo com 5 de Bloqueio Físico e 3 de Bloqueio Mágico no NV 1 concede 50 de Bloqueio Físico e 30 de Bloqueio Mágico no NV 10. Como os Escudos não possuem Escalas, subir de Nível não libera mais nada além desse multiplicador. A Guarda reforçada (seção 5.3) não é afetada pelo Nível do Escudo.

Aprimorar um Escudo leva as mesmas 8 horas, usa os mesmos Materiais da seção 3.3 e segue a mesma progressão esperada por Nível do personagem. O custo, porém, é metade do de uma Armadura: 2500 PO do NV 1 ao NV 10, contra 5000 PO. Cada aprimoramento pede apenas 1 Material, e o ferreiro cobra uma parcela menor do total do que nas Armas e Armaduras, entre 1/6 e 1/4, já que a Pedra Primordial não pode ser dividida e o total precisa ficar em 2500 PO.

|Aprimoramento|Material|Quantidade|Preço cobrado pelo ferreiro|Custo total comprando os Materiais|Custo acumulado|
|---|---|---|---|---|---|
|NV 1 → 2|Fragmento Bruto|1|5 PO|30 PO|30 PO|
|NV 2 → 3|Fragmento Bruto|1|5 PO|30 PO|60 PO|
|NV 3 → 4|Fragmento Refinado|1|25 PO|100 PO|160 PO|
|NV 4 → 5|Fragmento Refinado|1|25 PO|100 PO|260 PO|
|NV 5 → 6|Núcleo Mineral|1|50 PO|200 PO|460 PO|
|NV 6 → 7|Núcleo Mineral|1|50 PO|200 PO|660 PO|
|NV 7 → 8|Núcleo Ancestral|1|70 PO|320 PO|980 PO|
|NV 8 → 9|Núcleo Ancestral|1|70 PO|320 PO|1300 PO|
|NV 9 → 10|Pedra Primordial|1|200 PO|1200 PO|2500 PO|

O custo acumulado é o valor a somar ao preço de um Escudo de NV 1 para obter o preço do mesmo Escudo no NV indicado.

### 5.3 Guarda reforçada

Ao entrar em Guarda com um Escudo, o valor concedido pela Guarda dobra (veja o Capítulo 1.6). Em vez de somar o valor de Força, com mínimo de 0, multiplicado pelo Nível, ao Bloqueio Físico, ao Bloqueio Mágico, ao Bloqueio a Dano Ácido e ao Bloqueio a Dano Venenoso, o Escudo soma o dobro dele. Na prática, é um bônus extra igual ao valor de Força multiplicado pelo Nível, que só vale durante a Guarda.

Como o bônus depende da Força de quem usa o Escudo, o preço parte de uma Força de referência de 5 no Nível 5, que é o Limite de Atributo desse Nível e um valor típico de quem aposta em Escudos. Um bônus de +25 em Bloqueio Físico e Mágico durante 1 Encontro custa 5 PO, pois o Bloqueio Físico e Mágico permanente custa 6 PO a cada 5 pontos, e um efeito de 1 Encontro custa 1/6 do permanente (5x contra 30x, como na seção 2.3). Os mesmos +25 nos Bloqueios a Dano Ácido e a Dano Venenoso, que são Bloqueios isolados de 2 PO 5 PP permanentes a cada 5 pontos, somam cerca de 4 PO. O total é de cerca de 9 PO, arredondados para 10 PO.

Esse preço é fixo e igual para todos os Escudos, já que todos dobram a Guarda da mesma forma. O custo de 1 de Vigor para entrar em Guarda é pago com ou sem Escudo, então a Guarda reforçada não concede o desconto por Vigor da seção 1.1. Como o preço é fixo, a Guarda reforçada vale mais para quem tem Força alta, mas essas pessoas também têm mais ouro disponível em Níveis maiores.

### 5.4 Preço final

O preço base de um Escudo de NV 1 é o preço do Bloqueio (seção 5.1) somado aos 10 PO da Guarda reforçada (seção 5.3). Depois disso, aplicam-se os descontos por Requisitos e por Peso da seção 1.1, junto com qualquer outro desconto que caiba ao Escudo. Para um Escudo de Nível maior, soma-se a esse preço o custo acumulado da seção 5.2.

**Preço base = Preço do Bloqueio + 10 PO**

Por exemplo, um Escudo com 5 de Bloqueio Físico e 3 de Bloqueio Mágico tem Bloqueio de 20 PO + 12 PO − 6 PO = 26 PO e preço base de 36 PO. Com requisito 3 (6/32) e 5 de Peso (5/32), o desconto soma 11/32. O preço final é 36 PO x 21/32 = 23,625 PO, ou seja, 24 PO.

### 5.5 Tipos de Escudo

Cada Escudo é de um de três tipos: leve, médio ou pesado. Os tipos são exclusivos entre si e funcionam como um traço do item, sem efeito próprio. Eles não entram no cálculo do preço e servem apenas como referência para as Habilidades.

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

|Raridade|Preço da Runa|Transcrição|Custo total|
|---|---|---|---|
|Rara|1500 PO|500 PO|2000 PO|
|Mítica|8000 PO|3000 PO|11000 PO|
|Lendária|30000 PO|5000 PO|35000 PO|

Como referência, o custo total de cada raridade supera o preço de comprar uma Arma ou Armadura já com uma Escala de força equivalente (veja a seção 3.2): a Rara supera a Escala C (1500 PO), a Mítica supera a Escala A (10000 PO) e a Lendária supera a Escala S (20000 PO).

### 6.3 Ferreiro mágico e transcrição

Apenas um ferreiro mágico pode transcrever Runas. Ele é um mago especializado em ferraria, capaz de extrair o poder mágico de uma Runa e colocá-lo em um item. O jogador diz qual efeito deseja, dentre os efeitos da lista do Capítulo 4.x - Runas, e o ferreiro mágico o transcreve no item. A Runa é consumida na transcrição.

A transcrição leva 1 hora, qualquer que seja a Runa, e é muito custosa para a mente do ferreiro mágico. Por isso, e pelo conhecimento necessário para realizá-la, o preço cobrado é bem superior ao de aprimorar uma Arma comum: é sempre o dobro da mão de obra que um ferreiro comum cobra para aprimorar a Escala de referência da raridade (veja a seção 3.3.2).

|Raridade|Escala de referência|Ferreiro comum|Transcrição|
|---|---|---|---|
|Rara|C (D → C)|250 PO|500 PO|
|Mítica|A (B → A)|1500 PO|3000 PO|
|Lendária|S (A → S)|2500 PO|5000 PO|

Assim como nos demais serviços de ferreiro, o jogador leva a Runa, e o ferreiro mágico cobra apenas pela transcrição. Quem não tiver a Runa pode comprá-la pelo preço da tabela da seção 6.2, caso algum comerciante a venda.

### 6.4 Transbordar

Ao receber 3 Runas, no caso de Armas, Armaduras e Escudos, ou 1 Runa, no caso dos demais itens, o item fica Transbordando e não pode receber mais Runas, pois o seu poder mágico já é grande demais.

Transbordar não substitui o limite por Nível da seção 6.1. Uma Arma NV 5 com 1 Runa atingiu o limite dela, mas não está Transbordando e pode receber mais Runas ao ser aprimorada.

### 6.5 Remover Runas

Um ferreiro mágico também pode remover uma Runa de um item. A remoção custa metade do preço da transcrição da raridade da Runa, e a Runa removida é perdida para sempre, não podendo ser reaproveitada em outro item. Ao remover uma Runa, um item Transbordando deixa de estar Transbordando.

|Raridade|Preço da remoção|
|---|---|
|Rara|250 PO|
|Mítica|1500 PO|
|Lendária|2500 PO|

### 6.6 Preço final

O preço de um item com Runas é o preço do item somado ao custo total de cada Runa transcrita nele.

**Preço do item com Runas = Preço do item + soma dos custos totais das Runas**

Por exemplo, uma Arma NV 10 com duas Escalas S e 3 Runas Lendárias custa, além do preço de uma Arma NV 1 com Escala E, 5000 PO do Nível, 20000 PO + 500 PO + 20000 PO das Escalas e 3 x 35000 PO das Runas, totalizando 150500 PO.