Este documento calcula o preço, em PMs, de certos efeitos. O principal intuito dele não é providenciar um balanceamento 100% correto, sempre sendo seguido à risca, mas sim uma ideia de como cada efeito contribui para o todo. O que a tabela não cobre diretamente é tratado pelos Patamares de efeitos utilitários (seção 2.6) e pelo Ajuste de Design (seção 3).

## Ordem de Cálculo

1. Para cada efeito da Magia, determine o preço (seção 2), incluindo Graus e duração.
2. Multiplique o preço de cada efeito pelo seu Fator de Efetividade (seção 1.3).
3. Multiplique o resultado de cada efeito pelo fator de Área ou de Múltiplos Alvos, quando houver (seção 1.2).
4. Some os efeitos.
5. Some o custo de Alcance. O resultado é o custo bruto.
6. Aplique os descontos percentuais (seção 1.4). Eles se somam entre si, até o máximo de 50%.
7. Subtraia o desconto fixo de Sacrifício de PV.
8. Aplique o Ajuste de Design, quando houver (seção 3).
9. Arredonde (0,5 vira 1). O custo final nunca fica abaixo de 25% do custo bruto e nunca fica abaixo de 1 PM.
10. Caso um custo de Mana ultrapasse 190 PMs, ele será "Toda a sua Mana com um mínimo de 150 PMs".
11. O custo mínimo de uma Magia é 0 naturalmente, caso ela não tenha nenhum custo adicional já de cara. Por exemplo, o dano de Grau 1 é gratuito.
12. Magias com opções ou várias combinações de Ações e Área, o custo base é a média. Se ela tiver efeitos diferentes dependendo do alvo, o custo base é a média dos dois.
13. Ações adicionais para multiplicar ou adicionar efeitos (como em Mísseis Mágicos) contam como custo suficiente, sem cobrança extra de Mana.

Uma Magia com vários efeitos soma o preço de cada um no passo 4.

## 1. Custo Base

O dano de Grau 3 custa 1 PM, e esse é o parâmetro base da análise. Graus menores que isso são gratuitos. Alguns custos podem ser maiores ou menores que o esperado, sendo arbitrários com alguma lógica por trás. Outros podem ter valores fracionados, mas o custo final será dado como inteiro, arredondando de acordo com a matemática (0,5 vira 1).

### 1.1 Custo de Graus

A tabela a seguir mostra quanto cada Grau de dano, cura e restauração de Mana se converte em PMs. A cura custa 2x o preço do dano. Os preços são diferentes dos presentes nos equipamentos devido ao fato de que o dano aqui calculado é instantâneo, ou seja, uma instância de dano por PMs, ao invés de uma quantidade de dano sempre possível de ser causada através de Ataques. Os preços não são lineares.

| Grau | Média | Custo do Dano | Custo da Cura | Custo de PMs Restaurados |
| ---- | ----- | ------------- | ------------- | ------------------------ |
| 1    | 2,5   | 0 PM          | 0 PM          | 4 PMs                     |
| 2    | 3,5   | 0 PM          | 0 PM          | 5 PMs                     |
| 3    | 4,5   | 1 PM          | 2 PMs          | 7 PMs                     |
| 4    | 5,5   | 1,5 PM        | 3 PMs          | 8 PMs                     |
| 5    | 6,5   | 2 PMs          | 4 PMs          | 10 PMs                    |
| 6    | 7,0   | 2,5 PMs        | 5 PMs          | 11 PMs                    |
| 7    | 9,0   | 3 PMs          | 6 PMs          | 14 PMs                    |
| 8    | 11,0  | 3,5 PMs        | 7 PMs          | 17 PMs                    |
| 9    | 13,0  | 4 PMs          | 8 PMs          | 20 PMs                    |
| 10   | 16,5  | 5 PMs          | 10 PMs         | 25 PMs                    |

Uma Magia de dano que não soma o BD do conjurador paga apenas 1 PM, independente do Grau.

### 1.2 Estatísticas da Magia

As Estatísticas da Magia contribuem para o custo. O custo mínimo é 1.

Magias que têm um requisito adicional (como um item) não têm o custo diminuído, pois fazem parte da fantasia.

#### Área

O multiplicador de Área vale para o preço de todos os efeitos que afetam as criaturas dentro dela: dano, cura, Dano Contínuo, Regeneração, Condições, bônus, penalidades e demais.

O multiplicador depende do Peso de Área de cada efeito, que mede o quanto ele pesa no combate. Quanto mais leve o efeito, mais devagar o preço cresce com o tamanho da Área. Uma Magia com efeitos de Pesos diferentes aplica a cada um o seu próprio multiplicador.

- **Pleno**: dano, cura, restauração de Mana, Dano Contínuo, Dano Persistente em Área, Regeneração, PVs e PMs Temporários e as Condições Agarrado, Atordoado, Encantado, Incapacitado, Petrificado, Exausto e Morto.
- **Reduzido**: as demais Condições, bônus e penalidades (BA, CA, Atributos, Perícias e Margem de Ameaça), Resistências, Fraquezas, Imunidades, Deslocamento, empurrar, puxar e teletransporte.
- **Mínimo**: efeitos utilitários, precificados pelos Patamares da seção 2.6.

|Raio equivalente|Pleno|Reduzido|Mínimo|
|---|---|---|---|
|1,5 metro|1,5x|1,25x|1,15x|
|3 metros|1,75x|1,5x|1,3x|
|4,5 metros|2x|1,75x|1,4x|
|6 metros|2,25x|2x|1,5x|
|7,5 metros|2,5x|2,25x|1,6x|
|9 metros|2,75x|2,5x|1,7x|
|10,5 metros|3x|2,75x|1,9x|
|12 metros|3,25x|3x|2x|
|13,5 metros|3,5x|3,25x|2,15x|
|15 metros|3,75x|3,5x|2,25x|
|16,5 metros|4x|3,75x|2,40x|
|18 metros|4,25x|4x|2,5x|

- **Esfera e Cilindro**: o raio equivalente é o próprio raio.
- **Cone e Cubo**: o raio equivalente é metade do comprimento (Cone) ou do lado (Cubo), arredondado para cima ao múltiplo de 1,5 metro mais próximo, com mínimo de 1,5 metro.
- **Linha**: o raio equivalente é 1,5 metro para cada 9 metros de comprimento (arredondando para cima), mais 1,5 metro caso a largura seja de 3 metros ou mais.

O custo de Área para de ser multiplicado a partir de 18 metros de raio equivalente.

#### Múltiplos Alvos

O preço total dos efeitos é multiplicado pela quantidade de alvos escolhidos. Alvo Único multiplica por 1.

#### Alcance

Considere que, quando uma Magia tiver como alcance o Deslocamento, ele é 9 metros.

|Alcance|Custo|
|---|---|
|Toque, até 9 metros ou Deslocamento|Gratuito|
|Cada 1,5 metro além de 9 metros, até 36|0,2 PM|
|Cada 1,5 metro além de 36 metros, até 48|0,02 PM|
|Cada 1,5 metro além de 48 metros|Gratuito|

Efeitos utilitários de Patamar Trivial têm o Alcance gratuito até 36 metros. Acima disso, vale a tabela normalmente.

Em Magias de Múltiplos Alvos, o custo de Alcance é multiplicado pela quantidade de alvos. Em Magias de Área, o Alcance é pago uma única vez, até o Ponto de Origem.

### 1.3 Fator de Efetividade

O preço de um efeito pressupõe que ele ocorre sempre e por toda a duração. Tudo o que reduz a chance de o efeito ocorrer, ou o tempo em que ele de fato dura, entra aqui como um fator multiplicativo. Diante de um caso novo, pergunte quanto ele reduz a chance ou a duração efetiva do efeito, e escolha o fator da linha mais próxima.

| Situação                                                                                                                                                                                                                      | Fator                                             |
| ----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- | ------------------------------------------------- |
| Efeito automático, sem Ataque Mágico nem Salvaguarda                                                                                                                                                                          | 1,00                                              |
| Dano em alvo único com Ataque Mágico                                                                                                                                                                                          | 1,00                                              |
| Dano em alvo único sem Ataque Mágico e sem Salvaguarda                                                                                                                                                                        | 1,05                                              |
| Efeito não danoso que exige acertar um Ataque Mágico                                                                                                                                                                          | 0,90                                              |
| Salvaguarda que reduz o dano à metade em caso de sucesso                                                                                                                                                                      | 0,85                                              |
| Salvaguarda que nega o efeito em caso de sucesso                                                                                                                                                                              | 0,75                                              |
| O alvo repete a Salvaguarda sem custo                                                                                                                                                                                         | 0,80                                              |
| O alvo repete a Salvaguarda gastando Ações                                                                                                                                                                                    | 0,95                                              |
| O efeito se encerra caso o alvo sofra dano ou seja alvo de um Ataque                                                                                                                                                          | 0,85                                              |
| O efeito falha automaticamente em criaturas com valor de Atributo 0 ou superior                                                                                                                                               | 0,85                                              |
| O efeito só funciona na próxima coisa que o alvo fizer, e é benéfico (Ataque, Magia, etc.)                                                                                                                                    | 0,50                                              |
| O efeito só acontecer no próximo Turno, e é distinto da situação logo acima. Por exemplo, uma cura que só é concedida no início do próximo Turno. Caso demore múltiplos Turnos para acontecer, o fator é aplicado duas vezes. | 0,80                                              |
| Um dos efeitos da Magia só funciona em um tipo de criatura específico                                                                                                                                                         | o efeito em si tem fator 0,90                     |
| Dano causado em estruturas                                                                                                                                                                                                    | 0,60                                              |
| Efeito duplicado em um outro alvo através de uma Metamagia                                                                                                                                                                    | a Metamagia custa 0,75 do preço original da Magia |

- Todo dano em alvo único é um Ataque Mágico por padrão, e a tabela de Graus já considera isso. Por isso, ele é a linha de base, e o fator de 1,05 só vale para as Magias que, de forma explícita, causam dano em alvo único sem Ataque Mágico e sem Salvaguarda.
- Cada fator vale para o efeito a que se refere, e não para a Magia inteira. Por exemplo, em uma Magia cuja Salvaguarda nega uma Condição, mas cujo dano é sempre recebido, o fator de 0,75 se aplica apenas à Condição.
- Os fatores de um mesmo efeito se multiplicam entre si, e o resultado nunca fica abaixo de 0,50.
- Falhas Críticas com efeitos pré-estabelecidos pela Magia não alteram o fator.
- Ao se conceder os efeitos de uma Arma, Armadura, ou Escudo, mesmo que não sejam um item conjurado em si, eles substituem a forma padrão. Uma Armadura com duas Escalas, por exemplo, seria por vezes muito mais cara se a fórmula padrão fosse seguida. Por isso, caso o requisito de uso da Habilidade seja não estar com uma Armadura equipada, ela custará bem menos, podendo ser de um patamar Menor ou Moderado, de acordo com a seção 2.6. Para Armas e Escudos, estar com as mãos necessárias desocupadas torna a Magia mais barata, porque é como se estivesse sendo entregue uma Arma, não causando dano em si com a Magia. Ela ainda exige Ataques, que exigem Testes, e por ai vai.

#### Restrições de Alvo

Algumas Magias só funcionam, ou só falham, dependendo do valor de um Atributo do alvo. O preço pressupõe um alvo comum, então a restrição só dá desconto quando exclui a maior parte dos alvos prováveis.

- Se a Magia falha automaticamente em criaturas com valor de Atributo 0 ou superior, aplica-se o fator de 0,85.
- Se a Magia é bem-sucedida automaticamente em criaturas com valor de Atributo inferior a 0, não há fator.
- Qualquer outra restrição por valor de Atributo, como um limite diferente de 0, não tem fator.

### 1.4 Descontos

Os descontos percentuais abaixo se somam, até o máximo de 50%.

|Condição|Desconto|
|---|---|
|Ação Livre|0%|
|Ação Bônus|-5%|
|Uma Ação|-10%|
|Reação|-15%|
|Duas Ações|-20%|
|Três Ações|-25%|
|Minutos (só fora de combate)|-50%|
|Afeta somente você|-10%|
|Limite de Usos: uma vez por Encontro|-10%|
|Limite de Usos: uma vez por Descanso ou por Descanso Curto|-20%|
|Limite de Usos: uma vez por Descanso Longo|-30%|

Desconto fixo, aplicado depois dos percentuais:

|Condição|Desconto|
|---|---|
|Sacrifício de PV (-1)|-0,5 PM|

## 2. Efeitos

### 2.1 Efeitos Instantâneos

|Efeito|Custo|
|---|---|
|1 de dano|0,25 PM|
|1 de cura|0,5 PM|
|1 PM restaurado|1,5 PM|
|Empurrar ou puxar o alvo (1,5 metro)|0,25 PM|
|Teletransporte (1,5 metro)|0,25 PM|
|Remover uma Condição negativa|Metade do preço da Condição por 1 Encontro|
|Condição Morto aplicada|200 PMs|
|Reviver uma criatura Morta|100 PMs|
|1 de PV em um servo invocado|0,1 PM|
|1 de CA acima de 10 em um servo invocado|0,25 PM|
|1 de dano em um servo invocado|0,1 PM|
|1 de BA em um servo invocado|0,25 PM|
|1,5 metro de Deslocamento em um servo invocado|0,25 PM|
|1 Ação de um servo invocado por Rodada (até 3)|3 PMs|

Servos invocados sempre duram 1 Encontro e sempre agem logo após o mestre deles na Iniciativa.

### 2.2 Efeitos Temporários

|Efeito|1 Rodada|2 Rodadas|3 Rodadas|4 Rodadas|1 Encontro|
|---|---|---|---|---|---|
|+1 de BD|0,1 PM|0,15 PM|0,2 PM|0,25 PM|0,5 PM|
|+1 de Resistência (por tipo de dano)|0,1 PM|0,15 PM|0,2 PM|0,25 PM|0,5 PM|
|+1 de Fraqueza aplicada (por tipo de dano)|0,1 PM|0,15 PM|0,2 PM|0,25 PM|0,5 PM|
|+1,5 metro de Alcance Corpo a Corpo|2 PMs|2,5 PMs|3 PMs|4 PMs|5 PMs|
|+1,5 metro de Alcance de Ataques Mágicos|2 PMs|2,5 PMs|3 PMs|4 PMs|5 PMs|
|+1,5 metro de Deslocamento / -1,5 metro no alvo|1 PM|2 PMs|2,5 PMs|3 PMs|4 PMs|
|Deslocamento do alvo reduzido pela metade|3 PMs|6 PMs|8 PMs|9 PMs|12 PMs|
|Deslocamento de Voo (1,5 metro)|1 PM|2,5 PMs|3 PMs|3,5 PMs|5 PMs|
|+1 em Teste de Perícia|0,25 PM|0,3 PM|0,35 PM|0,4 PM|0,5 PM|
|+1 em um Atributo|0,5 PM|0,9 PM|1,3 PM|1,6 PM|2,5 PMs|
|+1 de BA / retirar 1 de BA do alvo|1 PM|1,5 PM|2 PMs|3 PMs|3 PMs|
|+1 de CA / retirar 1 de CA do alvo|1 PM|1,5 PM|2 PMs|3 PMs|3 PMs|
|+1 na Margem de Ameaça|0,3 PM|0,45 PM|0,6 PM|0,75 PM|1,5 PM|
|1 PV Temporário|0,3 PM|0,35 PM|0,4 PM|0,45 PM|0,5 PM|
|1 PM Temporário|0,75 PM|0,9 PM|1 PM|1,1 PM|1,25 PM|
|1 de Regeneração de PV|0,5 PM|1,1 PM|1,8 PM|2,5 PMs|6 PMs|
|1 de Regeneração de PM|1,5 PM|3,3 PMs|5,4 PMs|7,5 PMs|18 PMs|
|1 de Dano Contínuo|0,25 PM|0,55 PM|0,9 PM|1,25 PM|3 PMs|
|1 de Dano Persistente em Área (multiplica pela Área)|0,25 PM|0,5 PM|0,75 PM|1 PM|2 PMs|

### 2.3 Condições

| Condição aplicada  | 1 Rodada | 2 Rodadas | 3 Rodadas | 4 Rodadas | 1 Encontro |
| ------------------ | -------- | --------- | --------- | --------- | ---------- |
| Caído              | 2 PMs     | 3 PMs      | 5 PMs      | 6 PMs      | 10 PMs      |
| Agarrado           | 3 PMs     | 5 PMs      | 10 PMs     | 20 PMs     | 30 PMs      |
| Amedrontado        | 4 PMs     | 7 PMs      | 9 PMs      | 12 PMs     | 14 PMs      |
| Atordoado          | 3 PMs     | 5 PMs      | 12 PMs     | 14 PMs     | 18 PMs      |
| Debilitado (visão) | 3 PMs     | 5 PMs      | 7 PMs      | 9 PMs      | 12 PMs      |
| Encantado          | 7 PMs     | 15 PMs     | 22 PMs     | 25 PMs     | 30 PMs      |
| Incapacitado       | 15 PMs    | 25 PMs     | 35 PMs     | 45 PMs     | 60 PMs      |
| Petrificado        | 15 PMs    | 25 PMs     | 35 PMs     | 50 PMs     | 75 PMs      |
| Furtivo            | 2 PMs     | 3 PMs      | 4 PMs      | 5 PMs      | 6 PMs       |
| Invisível          | 3 PMs     | 4 PMs      | 5 PMs      | 6 PMs      | 8 PMs       |

A Condição Exausto dura até um Descanso Longo. O preço é pelo Valor de Exaustão aplicado, já incluindo os efeitos dos Valores anteriores.

| Valor de Exaustão | Custo  |
| ----------------- | ------ |
| 1                 | 10 PMs  |
| 2                 | 20 PMs  |
| 3                 | 35 PMs  |
| 4                 | 45 PMs  |
| 5                 | 100 PMs |
| 6                 | 200 PMs |

### 2.4 Durações Longas

Para efeitos de bônus e penalidades, Condições, PVs e PMs Temporários e efeitos utilitários, multiplique o preço da coluna de 1 Encontro. PVs e PMs Temporários sem duração especificada contam como 1 hora. Dano Contínuo, Dano Persistente em Área e Regeneração não possuem durações maiores que 1 Encontro.

|Duração|Multiplicador|
|---|---|
|20 minutos|1,25x|
|1 hora|1,5x|
|8 horas|2x|
|24 horas|2,5x|
|72 horas|3x|
|1 semana|4x|
|Permanente|6x|

### 2.5 Equivalências

- **Vantagem ou Desvantagem**: em Ataques, em todas as Salvaguardas ou em todos os Testes, valem 2 pontos de BA. Em um único Atributo, Perícia ou tipo restrito de Teste, valem 1 ponto de BA.
- **Resistência**: Resistência a Dano Físico (Cortante, Perfurante e de Impacto juntos) custa 2x o preço de um tipo. Resistência a todos os tipos de dano custa 5x.
- **Imunidade a um tipo de dano**: custa como 20 pontos de Resistência.
- **Imunidade a uma Condição negativa**: custa metade do preço da Condição, na mesma duração.
- **Debilitado em outro sentido**: custa metade do preço de Debilitado (visão).
- **Valores de referência**: efeitos que somam o BP, o Nível ou um Modificador são cobrados com BP 8, Nível 6 e Modificador +4.
- **Efeitos sem preço na tabela**: efeitos que não têm linha nas seções anteriores e que não são dano, cura, bônus, penalidade nem Condição são enquadrados em um Patamar da seção 2.6.

### 2.6 Efeitos Utilitários

Efeitos situacionais, narrativos ou de informação não têm uma linha própria na tabela. Cada um é enquadrado em um Patamar, que define o preço por duração. Para escolher o Patamar, compare o efeito com os exemplos de cada um. Na dúvida entre dois, escolha o mais alto.

|Patamar|1 Rodada|2 Rodadas|3 Rodadas|4 Rodadas|1 Encontro|
|---|---|---|---|---|---|
|Trivial|0 PM|0 PM|0 PM|0 PM|0 PM|
|Menor|0,25 PM|0,4 PM|0,5 PM|0,6 PM|1 PM|
|Moderado|0,75 PM|1,2 PM|1,5 PM|1,8 PM|3 PMs|
|Maior|2 PMs|3,2 PMs|4 PMs|4,8 PMs|8 PMs|
|Superior|5 PMs|8 PMs|10 PMs|12 PMs|20 PMs|

Efeitos instantâneos usam a coluna de 1 Rodada. Durações maiores que 1 Encontro seguem a seção 2.4. Em Magias com Área, efeitos utilitários usam o Peso de Área Mínimo.

- **Trivial**: efeito sem impacto mecânico mensurável ou que apenas substitui algo que qualquer um faria de graça, como se comunicar por um curto período (Mensagem) ou produzir água (Criar Água).
- **Menor**: efeito situacional sem impacto direto em combate, como respirar em locais sem ar (Bolha de Ar), esconder um cheiro ou mascarar a aura de um objeto.
- **Moderado**: efeito situacional relevante, capaz de mudar uma cena sem controlar criaturas, como uma ilusão sensorial convincente em uma região (Sons Fantasmas), um disfarce completo de aparência e voz ou uma comunicação de longo alcance.
- **Maior**: efeito que dá uma vantagem estratégica significativa, como revelar tudo sobre uma criatura (a leitura do Livro do Fim) ou atravessar obstáculos que normalmente barrariam o caminho.
- **Superior**: efeito que reescreve a cena ou a mente, como alterar memórias ou criar um local inteiro habitável.

## 3. Ajuste de Design

Quando o preço calculado destoa da intenção da Magia por motivos que a tabela não captura, como fantasia, sinergias ou riscos de abuso, aplique um ajuste de até 20% do custo ou 3 PMs, o que for maior, para cima ou para baixo. O ajuste é aplicado no passo 8 da Ordem de Cálculo, antes do arredondamento e dos limites mínimos.

- Todo ajuste leva uma justificativa de uma linha, anotada junto à Magia, fora da descrição publicada.
- O ajuste cobre apenas o que a tabela não cobre. Ele não substitui um Fator de Efetividade, um Peso de Área nem um Patamar quando um deles se aplica.
- Se várias Magias exigirem o mesmo tipo de ajuste, é sinal de que falta uma regra, e ela deve ser adicionada a este documento.

## 4. Revisão de Custos

A revisão não exige preço exato. Ela serve para encontrar Magias que fogem do esperado e merecem uma segunda olhada.

### 4.1 Faixa Esperada por Requisito

A tabela mostra o intervalo esperado de custo base para cada valor de Requisito. Para Magias de requisitos em mais de um Atributo, use o valor em que a Magia está localizada (veja o Capítulo 6 - Magias). Magias de custo "toda a sua Mana" ficam de fora. O piso vale apenas para Magias que causam dano ou aplicam Condições, e não para as utilitárias.

|Requisito|Piso|Teto|
|---|---|---|
|1|0 PM|8 PMs|
|2|0 PM|12 PMs|
|3|1 PM|16 PMs|
|4|2 PMs|22 PMs|
|5|2 PMs|28 PMs|
|6|3 PMs|36 PMs|
|7|4 PMs|44 PMs|
|8|5 PMs|54 PMs|
|9|6 PMs|64 PMs|
|10|8 PMs|80 PMs|

### 4.2 Coerência por Patamar

Magias utilitárias de mesmo Patamar e mesma duração devem custar na mesma ordem de grandeza, descontados Área, Alcance e Ações. Uma diferença maior que 3x entre duas delas pede revisão.

### 4.3 Tratamento dos Casos Fora do Padrão

Uma Magia fora da faixa ou incoerente com as outras do mesmo Patamar deve passar por uma das saídas a seguir.

- Corrigir as estatísticas dela (Área, alvos, duração ou efeitos), caso o preço esteja coerente com elas, mas a fantasia pretendida seja outra.
- Corrigir o enquadramento dela (Peso de Área, Fator de Efetividade ou Patamar).
- Aplicar o Ajuste de Design, com a justificativa de uma linha.