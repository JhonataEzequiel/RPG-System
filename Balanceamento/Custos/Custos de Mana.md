Este documento calcula o preço, em PMs, de certos efeitos. O principal intuito dele não é fornecer um balanceamento 100% correto, sempre seguido à risca, mas sim uma ideia de como cada efeito contribui para o todo.

## 0. Regras básicas

**Arredondamento dos Preços (Regra Principal)**: ao finalizar o cálculo, arredonde o resultado para o inteiro mais próximo (arredondamento matemático padrão). O custo mínimo de uma Magia é de 0 PMs.

**Cura, dano e Mana**: como regra geral, curar custa 1,5x o custo de causar dano, porque curar pode impedir que outros recursos sejam gastos. Por exemplo, um mago pode evitar conjurar uma Magia defensiva se tiver uma Poção de Cura. Poções de Cura também podem evitar a morte de personagens e tornariam o combate muito chato se pudessem ser tomadas constantemente a um preço baixo. Recuperar Mana custa 2x o valor da cura, totalizando 3x o valor do dano, pois a Mana é muito mais versátil, podendo ser usada para diversas coisas. Resumindo:

|Valor 1 de|Custo|
|---|---|
|1 de Dano causado|1x|
|1 PV recuperado|1,5x|
|1 PM recuperado|3x|

**Bloqueios e dano**: se causar 1 de um tipo de dano custa X, 1 de Bloqueio a um tipo de dano específico custa 1,25x, pois o Bloqueio é passivo e não requer Teste para ser utilizado. Para 1 de Bloqueio Físico ou Mágico, a proporção é de 2x, e para 1 de Bloqueio Físico e Mágico ao mesmo tempo, de 3x. Resumindo:

|Valor por 1 de dano causado|1 de Bloqueio específico|1 de Bloqueio Físico ou Mágico|1 de Bloqueio Físico e Mágico|
|---|---|---|---|
|1x|1,25x|2x|3x|

### Escalas e Dano Mágico

Assim como as Armas, um conjurador terá acesso a Escalas. Elas seguirão a mesma ideia das Armas, não das Armaduras. Cada Escala concede um bônus a cada valor par do Atributo associado (2, 4, 6 etc.), de acordo com a letra (E = +1, D = +2, C = +3, B = +4, A = +5, S = +6), e o conjurador pode ter acesso a até duas Escalas ao mesmo tempo. A diferença principal é que as Escalas de conjuração são limitadas a 4 dos 7 Atributos, ou seja, alguns Atributos não podem ter Escalas que influenciam nas Magias. Os Atributos possíveis são: Sabedoria, Arcano, Vínculo e Carisma. Efeitos temporários em Atributos não alteram o bônus das Escalas.

Runas também poderão ser aplicadas nesse cálculo, o que será discutido mais à frente neste documento.

Como os custos de Escalas e Runas são pagos de maneira externa, eles não serão contabilizados nos custos de Mana, mesmo sendo a maior parte do dano de Magias de Dano.

#### Funcionamento mecânico das Escalas

Para canalizar, o conjurador precisa ter ao menos uma mão livre. Na Canalização Instrumental, ele precisa segurar o instrumento, por menor que seja.

Existirão duas maneiras de conjurar Magias: a Canalização Instrumental e a Canalização Pessoal.

**Canalização Instrumental**: as Escalas estão presentes em um instrumento, seja ele um Cajado, uma Varinha, um Símbolo Sagrado de uma divindade, ou qualquer coisa do gênero. O Cajado necessita de minérios e materiais, assim como as Armas e Armaduras (os materiais são os mesmos, assim como os custos e regras para evoluí-lo de Nível). Um ferreiro mágico é necessário para realizar a evolução. Ele é um mago capaz de alterar Objetos, incorporando os minérios e materiais encontrados. Também é possível trocar a afinidade do instrumento, trocando o Atributo que possui a Escala, seguindo a mesma regra da troca de Escala das Armas. Runas também seguem as mesmas regras, ou seja, um instrumento de conjuração pode ter Runas também, e a quantidade aumenta conforme o Nível dele sobe.

- Vantagem desse método: caso um conjurador de Nível baixo encontre um Cajado poderoso, por exemplo, ele pode usufruir de seus poderes.
- Desvantagem: um conjurador que perde seu instrumento de conjuração perde acesso às Escalas dele.

**Canalização Pessoal**: o poder vem do interior do conjurador, e não do instrumento que ele carrega. Para subir o Nível de sua canalização, ele precisa estudar sob a orientação de um Mestre Arcano: alguém de grande conhecimento, como um mago estudioso ou um clérigo habilidoso, que guia o conjurador e cobra pelo serviço. Na Canalização Pessoal, o Mestre Arcano faz o papel do ferreiro mágico da Canalização Instrumental. Ele cobra os mesmos preços e leva o mesmo tempo, o que cria paridade de custo entre os dois métodos. Quanto mais alto o Nível ou a letra da Escala, mais experiente precisa ser o Mestre Arcano, e cabe ao Mestre decidir quem é capaz de guiar o conjurador.

O conjurador também precisará encontrar alguns itens que servirão como fonte do estudo. Esses itens são consumidos e têm seu poder mágico absorvido, além do conhecimento, então são de uso único por conjurador. Eles têm a mesma função mecânica das Pedras de Aprimoramento, isto é, servem para ditar o Nível em que as Escalas mais poderosas estarão disponíveis, além de ditar a quantidade de Runas. Runas também poderão ter seus poderes mágicos absorvidos, com o Mestre Arcano no papel do ferreiro mágico, pelo mesmo preço e tempo da transcrição. O conjurador as absorve em seu interior, ganhando seus efeitos. Uma Runa absorvida pode ser removida pelo Mestre Arcano, pelo mesmo preço da remoção, mas isso a faz perder seus efeitos e desaparecer. Por fim, alguns itens servirão como substitutos das Pedras de Afinidade, servindo para trocar as Escalas, conceder uma nova ou aprimorar uma existente, também com o serviço do Mestre Arcano pelos mesmos preços do ferreiro.

- Vantagem desse método: o poder das Magias depende exclusivamente do conjurador, e não do instrumento que carrega.
- Desvantagem: é menos versátil, visto que não é possível ter vários "layouts" de Runas diferentes que se pode trocar apenas trocando o instrumento, e depende da disponibilidade de um Mestre Arcano.

Os Materiais equivalentes necessários para a Canalização Pessoal são:

|Pedra de Aprimoramento|Material equivalente|Pedra de Afinidade|Material equivalente|
|---|---|---|---|
|Fragmentos Brutos|Pergaminho Arcano|Fragmentos de Afinidade|Essência Latente|
|Fragmentos Refinados|Manual de Canalização|Cristais de Afinidade|Essência Desperta|
|Núcleos Minerais|Tratado de Canalização|Núcleos de Afinidade|Essência Potente|
|Núcleos Ancestrais|Tomo de Maestria|Essências de Afinidade|Essência Transcendente|
|Pedras Primordiais|Códice Primordial|Relíquias de Afinidade|Essência Primordial|

Eles possuem o mesmo preço e raridade.

Magias que têm um requisito adicional (como um item) não têm o custo diminuído, pois o requisito faz parte da fantasia.

#### Funcionamento das Metamagias

As Metamagias podem ser Gerais ou Exclusivas. Uma Metamagia Geral pode ser aplicada em qualquer Magia viável, e cada uma tem o seu próprio custo, de acordo com o que faz. Uma Metamagia Exclusiva é única da Magia em si, e seu custo varia. Metamagias alteram as Magias.

Cada aplicação conta como uma Metamagia: aplicar a mesma Metamagia 4 vezes são 4 Metamagias, e o custo é pago 4 vezes. O custo das Metamagias é somado ao custo final da Magia, depois dos descontos. As Metamagias Gerais não recebem descontos de nenhum tipo. Algumas Metamagias Exclusivas podem ter descontos próprios.

## 1. Dano, cura e Truques

Dentre todos os tipos de Magia, é bom destacar dois: Magias de Dano e Magias de Cura. O nome delas é autoexplicativo.

O dano e a cura não são rolados. Ambos crescem com o Nível da canalização, seja ela Instrumental ou Pessoal:

- **Dano Base (X)**: depende do Vigor da Magia e do Nível da canalização. O dano de uma Magia é **Dano Base + Escalas + Bônus de Dano**.
- **Cura base (Y)**: tem o mesmo valor de X para o mesmo Vigor e o mesmo Nível. Uma Magia de Cura recupera Y PVs, sem Escalas, mas Habilidades e efeitos podem aumentar esse valor.

|Nível da canalização|Bônus de Nível|1 de Vigor|2 de Vigor|3 de Vigor|4 de Vigor|
|---|---|---|---|---|---|
|1|+0|2|4|7|11|
|2|+1|3|5|8|12|
|3|+2|4|6|9|13|
|4|+4|6|8|11|15|
|5|+6|8|10|13|17|
|6|+9|11|13|16|20|
|7|+12|14|16|19|23|
|8|+16|18|20|23|27|
|9|+20|22|24|27|31|
|10|+25|27|29|32|36|

Cada ponto de Vigor acima de 4 soma 4 a X e a Y. Magias de Ação Livre e Magias conjuradas em minutos usam a coluna de 1 de Vigor.

O bônus de Nível é o mesmo acumulado pelas Armas (veja o documento Custo de Moedas, seção 3.3.1). Assim, um Truque de 3 de Vigor no Nível 1 tem 7 de dano antes das Escalas.

O preço base é de **1 PM** para X de dano e de **1,5 PM** para Y de cura. Esse preço é antes dos descontos e vale para alvo único a até 9 metros. Em Magias de Área, ele é multiplicado pelo multiplicador de Área (seção 3) e, em Magias de Múltiplos Alvos, pela quantidade de alvos.

Magias em Área causam metade do dano: o resultado de (Dano Base + Escalas) é dividido por 2 e arredondado para baixo, e o Bônus de Dano é somado depois.

Embora use a coluna de 1 de Vigor, uma Magia de Ação Livre não recebe o desconto de 1 de Vigor da seção 5.

### Truques

Qualquer Magia que custe 0 PMs é chamada de Truque. Isso pode acontecer pela isenção do preço base, nos dois casos a seguir, ou por descontos que levem o custo a 0 PMs. A isenção só vale se a Magia não tiver nenhum outro efeito adicional (Área, Condições, bônus etc.):

- **Truque de dano**: a Magia causa apenas uma instância de dano, tem alcance igual ou inferior a 9 metros, é de alvo único e exige 3 de Vigor ou mais.
- **Truque de cura**: a Magia causa apenas uma instância de cura, tem alcance igual ou inferior a 9 metros, é de alvo único e exige 4 de Vigor ou mais.

As Metamagias não tiram a Magia dessa isenção. O valor base continua gratuito, e as Metamagias são pagas à parte. Uma Magia que chega a 0 PMs apenas por descontos empilhados também é um Truque, pois o que define um Truque é o custo de 0 PMs, e não o caminho até ele.

### Metamagia de dano e de cura

A Metamagia Geral **Amplificar** soma 100% do valor base à instância: X no dano e Y na cura. As aplicações se somam, sem dobrar em cascata (2X, 3X, 4X). O preço depende de a Magia afetar um alvo único ou vários, seja em Área ou em Múltiplos Alvos.

|Metamagia|Alvo único|Área ou Múltiplos Alvos|
|---|---|---|
|Amplificar|2 PMs|6 PMs|

O preço de Área ou de Múltiplos Alvos já inclui atingir vários alvos e não é multiplicado de novo. Apenas o preço base é multiplicado.

Por exemplo, uma Magia de alvo único com 4 aplicações de Amplificar tem Dano Base 5X e custa 8 PMs adicionais.

## 2. Custo de algumas características

Algumas características da Magia têm custo e estão listadas na tabela a seguir. Os valores desta seção são de efeitos permanentes. Os efeitos temporários seguem a seção 6.2.

|Característica|Custo em PMs|
|---|---|
|+1,5 metro de alcance|1|
|+1 de Bloqueio isolado|0,5|
|+1 de Bloqueio Físico ou Mágico|0,8|
|+1 de Bloqueio Físico e Mágico|1,2|
|+1 de todos os Bloqueios (Físico, Mágico, Ácido e Venenoso)|2,2|
|-1 de Bloqueio isolado (o alvo sofre debuff)|0,5|
|-1 de Bloqueio Físico ou Mágico (o alvo sofre debuff)|0,8|
|-1 de Bloqueio Físico e Mágico (o alvo sofre debuff)|1,2|
|-1 de todos os Bloqueios (Físico, Mágico, Ácido e Venenoso; o alvo sofre debuff)|2,2|
|+1 de Dano Contínuo|1|
|+1 de Regeneração|1,5|
|+1,5 metro de Deslocamento|1|
|-1,5 metro de Deslocamento (o alvo desacelera)|1|
|+1 de Precisão|3|
|+1 de Bônus de Teste em Perícias/Salvaguardas|2|

#### Alcance

Considere que, quando uma Magia tiver como alcance o Deslocamento, ele é 9 metros.

Efeitos utilitários de Patamar Trivial (explicado mais à frente) têm o alcance gratuito até 36 metros. Acima disso, vale a tabela normalmente.

Em Magias de Área, o alcance é pago uma única vez, até o ponto de origem.

## 3. Custos não lineares

### Área

O multiplicador de Área vale para o preço de todos os efeitos que afetam as Criaturas dentro dela: dano, cura, Dano Contínuo, Regeneração, Condições, bônus, penalidades e demais.

O multiplicador depende do peso de Área de cada efeito, que mede o quanto ele pesa no combate. Quanto mais leve o efeito, mais devagar o preço cresce com o tamanho da Área. Uma Magia com efeitos de pesos diferentes aplica a cada um o seu próprio multiplicador.

- **Pleno**: dano, cura, restauração de Mana, Dano Contínuo, Dano Persistente em Área, Regeneração, PVs, PMs e Vigor Temporários, Bloqueios, Bloqueios negativos, Imunidades e as Condições Agarrado, Atordoado, Encantado, Incapacitado, Petrificado, Exausto e Morto.
- **Reduzido**: as demais Condições, bônus e penalidades (Bônus de Teste, Precisão, Desviar, Atributos, Perícias e Salvaguardas), Deslocamento, empurrar, puxar e teletransporte.
- **Mínimo**: efeitos utilitários, precificados pelos Patamares da seção Efeitos utilitários.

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

Tipos de Área:

- **Esfera e Cilindro**: o raio equivalente é o próprio raio.
- **Cone e Cubo**: o raio equivalente é metade do comprimento (Cone) ou do lado (Cubo), arredondado para cima ao múltiplo de 1,5 metro mais próximo, com mínimo de 1,5 metro.
- **Linha**: o raio equivalente é 1,5 metro para cada 9 metros de comprimento (arredondando para cima), mais 1,5 metro caso a largura seja de 3 metros ou mais.

#### Múltiplos alvos

O preço total dos efeitos é multiplicado pela quantidade de alvos escolhidos. Com dois ou mais alvos, o resultado ainda é aumentado em 25%. Alvo único multiplica por 1.

## 4. Fator de efetividade

O preço de um efeito pressupõe que ele ocorre sempre e por toda a duração. Tudo o que reduz a chance de o efeito ocorrer, ou o tempo em que ele de fato dura, entra aqui como um fator multiplicativo. Diante de um caso novo, pergunte quanto ele reduz a chance ou a duração efetiva do efeito, e escolha o fator da linha mais próxima.

|Situação|Fator|
|---|---|
|Efeito automático, sem Ataque Mágico nem Salvaguarda|1,00|
|Dano em alvo único com Ataque Mágico|1,00|
|Dano em alvo único sem Ataque Mágico e sem Salvaguarda|1,05|
|Dano em múltiplos alvos com Ataque Mágico|1,05|
|Efeito não danoso que exige acertar um Ataque Mágico|0,90|
|Salvaguarda como a Básica, mas a Falha Crítica não dobra o efeito: o Sucesso Crítico anula o efeito, o Sucesso o reduz à metade, e a Falha e a Falha Crítica o aplicam por inteiro|0,85|
|Salvaguarda de Anulação: o Sucesso e o Sucesso Crítico anulam o efeito, e a Falha e a Falha Crítica o aplicam por inteiro|0,75|
|Salvaguarda Básica: o Sucesso Crítico anula o efeito, o Sucesso o reduz à metade, a Falha o aplica por inteiro e a Falha Crítica o dobra|1,10|
|Salvaguarda com outros resultados|fórmula de Fator das Salvaguardas|
|O alvo repete a Salvaguarda sem custo|0,80|
|O alvo repete a Salvaguarda gastando 1 de Vigor|0,95|
|O efeito se encerra caso o alvo sofra dano ou seja alvo de um Ataque|0,85|
|O efeito falha automaticamente em Criaturas com valor de Atributo 0 ou superior|0,85|
|O efeito só funciona na próxima coisa que o alvo fizer, e é benéfico (Ataque, Magia etc.)|0,50|
|O efeito só acontece no próximo Turno/Rodada, e é distinto da situação logo acima. Por exemplo, uma cura que só é concedida no início do próximo Turno. Caso demore múltiplos Turnos para acontecer, o fator é aplicado duas vezes.|0,80|
|Um dos efeitos da Magia só funciona em um tipo de Criatura específico|o efeito em si tem fator 0,90|
|Dano causado em estruturas|0,50|
|Efeito duplicado em um outro alvo através de uma Metamagia|a Metamagia custa 0,75 do preço original da Magia|

- Cada fator vale para o efeito a que se refere, e não para a Magia inteira. Por exemplo, em uma Magia cuja Salvaguarda nega uma Condição, mas cujo dano é sempre recebido, o fator de 0,75 se aplica apenas à Condição.
- Os fatores de um mesmo efeito se multiplicam entre si, e o resultado nunca fica abaixo de 0,50.
- Em Ataques, Falhas Críticas com efeitos pré-estabelecidos pela Magia não alteram o fator. Em Salvaguardas, os quatro graus de sucesso entram no fator pela fórmula de Fator das Salvaguardas.
- Ao se conceder os efeitos de uma Arma, Armadura ou Escudo, mesmo que não sejam um item conjurado em si, eles substituem a forma padrão. Uma Armadura com duas Escalas, por exemplo, seria por vezes muito mais cara se a fórmula padrão fosse seguida. Por isso, caso o requisito de uso da Magia seja não estar com uma Armadura equipada, ela custará bem menos, podendo ser de um patamar Menor ou Moderado, de acordo com a seção Efeitos utilitários. Para Armas e Escudos, estar com as mãos necessárias desocupadas torna a Magia mais barata, porque é como se estivesse sendo entregue uma Arma, não causando dano em si com a Magia. Ela ainda exige Ataques, que custam Vigor, podem ser desviados, e assim por diante.

#### Fator das Salvaguardas

Como toda Salvaguarda tem quatro graus de sucesso, o fator dela depende do que acontece em cada um. O preço do efeito é calculado para o grau Falha, e o fator mede quanto desse efeito, em média, de fato ocorre:

**Fator = 0,25 x F(Falha Crítica) + 0,50 x F(Falha) + 0,20 x F(Sucesso) + 0,05 x F(Sucesso Crítico)**

F(grau) é o preço do efeito naquele grau dividido pelo preço do efeito na Falha. Se nada acontece no grau, F é 0, e se o efeito dobra, F é 2. Os pesos refletem uma CD típica, em que cerca de 75% das Salvaguardas falham. Os fatores da tabela são casos particulares dessa fórmula, e ela só se aplica ao efeito que depende da Salvaguarda.

Por exemplo, uma Magia de dano com 2X na Falha Crítica, X na Falha, 0,5X no Sucesso e nada no Sucesso Crítico (a Salvaguarda Básica) tem fator 0,25 x 2 + 0,50 x 1 + 0,20 x 0,5 + 0 = 1,10. Já uma Magia que causa Amedrontado 3 na Falha Crítica, Amedrontado 2 na Falha, Amedrontado 1 no Sucesso e nada no Sucesso Crítico, por 1 Rodada, tem preços de 8, 4,5 e 2 PMs nos três primeiros graus (seção 6.3), ou seja, F de aproximadamente 1,78, 1 e 0,44, e fator de aproximadamente 1,03.

#### Restrições de alvo

Algumas Magias só funcionam, ou só falham, dependendo do valor de um Atributo do alvo. O preço pressupõe um alvo comum, então a restrição só dá desconto quando exclui a maior parte dos alvos prováveis.

- Se a Magia falha automaticamente em Criaturas com valor de Atributo 0 ou superior, aplica-se o fator de 0,85.
- Se a Magia é bem-sucedida automaticamente em Criaturas com valor de Atributo inferior a 0, não há fator.
- Qualquer outra restrição por valor de Atributo, como um limite diferente de 0, não tem fator.

## 5. Descontos

Os descontos percentuais abaixo são multiplicativos: aplique o primeiro ao custo, o segundo ao resultado do primeiro, e assim por diante. A ordem não altera o resultado. Juntos, eles podem reduzir o custo em no máximo 50%. Arredonde apenas no final.

Por exemplo, uma Magia de 10 PMs que custa 1 de Vigor (-10%) e pode ser usada uma vez por Descanso Longo (-30%) custa 10 x 0,9 x 0,7 = 6,3 PMs, arredondados para 6 PMs.

|Condição|Desconto|
|---|---|
|Ação Livre|0%|
|1 de Vigor|-10%|
|Minutos (só fora de combate)|-50%|
|Afeta somente você|-10%|
|Limite de Usos: uma vez por Encontro|-10%|
|Limite de Usos: uma vez por Descanso ou por Descanso Curto|-20%|
|Limite de Usos: uma vez por Descanso Longo|-30%|

Desconto fixo, aplicado depois dos percentuais:

|Condição|Desconto|
|---|---|
|Sacrifício de PV (-1)|-0,5 PM|

O desconto por Sacrifício de PV reduz, no máximo, metade do custo que restar depois dos descontos percentuais.

## 6. Efeitos

### 6.1 Efeitos instantâneos

|Efeito|Custo|
|---|---|
|1 instância adicional do dano de um Ataque, no mesmo Ataque|20 PMs|
|Empurrar ou puxar o alvo (1,5 metro)|0,25 PM|
|Teletransporte (1,5 metro)|0,25 PM|
|Remover uma Condição negativa|1/4 do preço da Condição por 1 Encontro|
|Condição Morto aplicada|200 PMs|
|Reviver uma Criatura Morta (retorna com 1 PV)|100 PMs|
|Reviver uma Criatura Morta (retorna com 50% de vida)|125 PMs|
|Reviver uma Criatura Morta (retorna com 100% de vida)|150 PMs|
|+1 PV Máximo em um servo invocado|0,1 PM|
|+1 em Desviar de um servo invocado|0,25 PM|
|+1 de dano em um servo invocado|0,1 PM|
|+1 de Precisão de um servo invocado|0,25 PM|
|+1,5 metro de Deslocamento em um servo invocado|0,25 PM|
|+1 de Vigor de um servo invocado|3 PMs|

Em Condições com valores, remover a Condição inteira usa o preço do valor que o alvo tem, e reduzir o valor custa 1/4 da diferença entre o preço do valor atual e o do valor reduzido, por 1 Encontro.

Servos invocados sempre duram 1 Encontro e sempre agem no mesmo Turno do mestre deles (o conjurador que os invocou).

Instâncias adicionais de um Ataque, como em "causa o dano de 3 Ataques", compartilham o mesmo Ataque, e um único Teste para Desviar vale para todas. A primeira instância é paga pelo custo de Vigor do Ataque, e cada uma das demais custa 20 PMs. Os fatores de Área e de múltiplos alvos se aplicam normalmente.

### 6.2 Efeitos temporários

Esses efeitos se referem a buffs e debuffs que podem ser aplicados em aliados ou inimigos.

Os multiplicadores de preço por duração são: 1 Rodada, 1x; 2 Rodadas, 1,25x; 3 Rodadas, 1,5x; 4 Rodadas, 1,75x; 1 Encontro, 2,5x. Esses valores são o padrão, mas alguns podem se diferenciar. Os efeitos que se aplicam uma vez por Rodada (Dano Contínuo, Dano Persistente em Área e Regeneração) usam os multiplicadores 1x, 2x, 3x, 4x e 4x, respectivamente, pois 1 Encontro conta como 4 Rodadas.

|Efeito|1 Rodada|2 Rodadas|3 Rodadas|4 Rodadas|1 Encontro|
|---|---|---|---|---|---|
|+1 de dano|0,1 PM|0,125 PM|0,15 PM|0,175 PM|0,25 PM|
|+1 de Bloqueio isolado|0,1 PM|0,125 PM|0,15 PM|0,175 PM|0,25 PM|
|+1 de Bloqueio Mágico/Físico|0,2 PM|0,25 PM|0,3 PM|0,35 PM|0,5 PM|
|+1 de Bloqueio Físico e Mágico|0,3 PM|0,375 PM|0,45 PM|0,525 PM|0,75 PM|
|+1 de todos os Bloqueios (Físico, Mágico, Ácido e Venenoso)|0,5 PM|0,625 PM|0,75 PM|0,875 PM|1,25 PM|
|-1 de Bloqueio isolado|0,1 PM|0,125 PM|0,15 PM|0,175 PM|0,25 PM|
|-1 de Bloqueio Mágico/Físico|0,2 PM|0,25 PM|0,3 PM|0,35 PM|0,5 PM|
|-1 de Bloqueio Físico e Mágico|0,3 PM|0,375 PM|0,45 PM|0,525 PM|0,75 PM|
|-1 de todos os Bloqueios (Físico, Mágico, Ácido e Venenoso)|0,5 PM|0,625 PM|0,75 PM|0,875 PM|1,25 PM|
|+1,5 metro de alcance de Ataques|2 PMs|2,5 PMs|3 PMs|3,5 PMs|5 PMs|
|+1,5 metro de Deslocamento / -1,5 metro no alvo|1 PM|1,25 PM|1,5 PM|1,75 PM|2,5 PMs|
|Deslocamento do alvo reduzido pela metade|3 PMs|3,75 PMs|4,5 PMs|5,25 PMs|7,5 PMs|
|Deslocamento Aéreo/Subterrâneo (1,5 metro)|1 PM|1,25 PM|1,5 PM|1,75 PM|2,5 PMs|
|+1 em Teste de Perícia|0,25 PM|0,3125 PM|0,375 PM|0,4375 PM|0,625 PM|
|+1 em um Atributo|0,5 PM|0,625 PM|0,75 PM|0,875 PM|1,25 PM|
|+1 de Precisão / -1 de Precisão no alvo|1 PM|1,25 PM|1,5 PM|1,75 PM|2,5 PMs|
|+1 em Desviar / -1 em Desviar no alvo|1 PM|1,25 PM|1,5 PM|1,75 PM|2,5 PMs|
|1 PV Temporário|0,3 PM|0,375 PM|0,45 PM|0,525 PM|0,75 PM|
|1 PM Temporário|0,6 PM|0,75 PM|0,9 PM|1,05 PM|1,5 PM|
|1 de Vigor Temporário|0,5 PM|0,6 PM|0,7 PM|0,8 PM|1 PM|
|1 de Regeneração de PV|0,5 PM|1 PM|1,5 PM|2 PMs|2 PMs|
|1 de Regeneração de PM|1 PM|2 PMs|3 PMs|4 PMs|4 PMs|
|1 de Dano Contínuo|0,25 PM|0,5 PM|0,75 PM|1 PM|1 PM|
|1 de Dano Persistente em Área (multiplica pela Área)|0,25 PM|0,5 PM|0,75 PM|1 PM|1 PM|

O Vigor Temporário é gasto uma única vez e não é renovado a cada Rodada, como o Vigor Máximo. Por isso, o preço dele cresce devagar com a duração, em vez de seguir os multiplicadores acima. O valor de 1 Rodada, 0,5 PM, parte de dois pontos de referência: 1 de Vigor vale cerca de 10% do preço de uma Magia típica de 5 PMs, como no desconto de 1 de Vigor da seção 5, e 1 de Vigor de um servo invocado custa 3 PMs por um Encontro inteiro (seção 6.1). Para durações maiores que 1 Encontro, siga a seção 6.4.

### 6.3 Condições

As Condições seguem os mesmos multiplicadores de duração da seção 6.2.

|Condição aplicada|1 Rodada|2 Rodadas|3 Rodadas|4 Rodadas|1 Encontro|
|---|---|---|---|---|---|
|Caído|2 PMs|2,5 PMs|3 PMs|3,5 PMs|5 PMs|
|Agarrado|3 PMs|3,75 PMs|4,5 PMs|5,25 PMs|7,5 PMs|
|Incapacitado|15 PMs|18,75 PMs|22,5 PMs|26,25 PMs|37,5 PMs|
|Petrificado|15 PMs|18,75 PMs|22,5 PMs|26,25 PMs|37,5 PMs|
|Furtivo|2 PMs|2,5 PMs|3 PMs|3,5 PMs|5 PMs|
|Invisível|3 PMs|3,75 PMs|4,5 PMs|5,25 PMs|7,5 PMs|

Condições com valores seguem a tabela a seguir. O preço de cada valor já inclui os efeitos dos valores anteriores, e os valores seguem a mesma regra dos multiplicadores de duração. Os preços partem dos efeitos equivalentes da seção 6.2:

- **Amedrontado**: 1 PM por ponto de penalidade na Precisão e 1 PM por 1,5 metro de Deslocamento reduzido (no valor 4, o Deslocamento chega a 0, contado como 9 metros), com fator de 2/3 por só valer em relação à fonte do medo, arredondado para os 0,5 PM mais próximos.
- **Atordoado**: 1,5 PM por ponto de valor, que é a penalidade em todos os Testes.
- **Debilitado**: 0,25 PM por ponto de penalidade nos valores de 1 a 3. Os valores 4 e 5 são os resultados garantidos de uma Perícia (seção 6.5). A Voz não tem valores e custa o mesmo que o valor 4.
- **Encantado**: o valor 1 custa metade do valor 2, que equivale ao preço da versão anterior da Condição.

|Condição aplicada|1 Rodada|2 Rodadas|3 Rodadas|4 Rodadas|1 Encontro|
|---|---|---|---|---|---|
|Amedrontado 1|2 PMs|2,5 PMs|3 PMs|3,5 PMs|5 PMs|
|Amedrontado 2|4,5 PMs|5,625 PMs|6,75 PMs|7,875 PMs|11,25 PMs|
|Amedrontado 3|8 PMs|10 PMs|12 PMs|14 PMs|20 PMs|
|Amedrontado 4|9,5 PMs|11,875 PMs|14,25 PMs|16,625 PMs|23,75 PMs|
|Atordoado 1|1,5 PM|1,875 PM|2,25 PMs|2,625 PMs|3,75 PMs|
|Atordoado 2|3 PMs|3,75 PMs|4,5 PMs|5,25 PMs|7,5 PMs|
|Atordoado 3|4,5 PMs|5,625 PMs|6,75 PMs|7,875 PMs|11,25 PMs|
|Atordoado 4|6 PMs|7,5 PMs|9 PMs|10,5 PMs|15 PMs|
|Atordoado 5|7,5 PMs|9,375 PMs|11,25 PMs|13,125 PMs|18,75 PMs|
|Debilitado (Sentido) 1|0,75 PM|0,9375 PM|1,125 PM|1,3125 PM|1,875 PM|
|Debilitado (Sentido) 2|1,25 PM|1,5625 PM|1,875 PM|2,1875 PMs|3,125 PMs|
|Debilitado (Sentido) 3|1,75 PM|2,1875 PMs|2,625 PMs|3,0625 PMs|4,375 PMs|
|Debilitado (Sentido) 4|3 PMs|3,75 PMs|4,5 PMs|5,25 PMs|7,5 PMs|
|Debilitado (Sentido) 5|4,5 PMs|5,625 PMs|6,75 PMs|7,875 PMs|11,25 PMs|
|Debilitado (Voz)|3 PMs|3,75 PMs|4,5 PMs|5,25 PMs|7,5 PMs|
|Encantado 1|3,5 PMs|4,375 PMs|5,25 PMs|6,125 PMs|8,75 PMs|
|Encantado 2|7 PMs|8,75 PMs|10,5 PMs|12,25 PMs|17,5 PMs|

A Condição Exausto dura até um Descanso Longo. O preço é pelo valor de exaustão aplicado, já incluindo os efeitos dos valores anteriores.

|Valor de exaustão|Custo|
|---|---|
|1|10 PMs|
|2|20 PMs|
|3|35 PMs|
|4|45 PMs|
|5|100 PMs|
|6|200 PMs|

### 6.4 Durações longas

Para efeitos de bônus e penalidades, Condições, PVs, PMs e Vigor Temporários e efeitos utilitários, multiplique o preço da coluna de 1 Encontro. PVs e PMs Temporários sem duração especificada contam como 1 hora, e o Vigor Temporário, como 1 Encontro. Dano Contínuo, Dano Persistente em Área e Regeneração não possuem durações maiores que 1 Encontro.

|Duração|Multiplicador|
|---|---|
|20 minutos|1,25x|
|1 hora|1,5x|
|8 horas|2x|
|24 horas|2,5x|
|72 horas|3x|
|1 semana|4x|
|Permanente|6x|

### 6.5 Equivalências

- **Vantagem ou Desvantagem**: valem 3 pontos do bônus equivalente. Por exemplo, Vantagem em Testes de uma Perícia vale 3 x o preço de +1 em Teste de Perícia.
- **Imunidade a um tipo de dano**: custa como 50 pontos de Bloqueio isolado.
- **Imunidade a uma Condição negativa**: custa metade do preço da Condição, na mesma duração. Em Condições com valores, usa-se o preço do maior valor.
- **Valores de referência**: efeitos que somam o Bônus de Proficiência, o Nível ou um valor de Atributo são cobrados com os valores do Nível 10: Bônus de Proficiência 12 (grau Treinado), Nível 10 e valor de Atributo 8 (o Limite de Atributo do Nível 10). Uma instância adicional do dano de um Ataque custa 20 PMs.
- **Efeitos sem preço na tabela**: efeitos que não têm linha nas seções anteriores e que não são dano, cura, bônus, penalidade nem Condição são enquadrados em um Patamar da seção Efeitos utilitários.

#### Resultados garantidos

Alguns efeitos garantem o resultado de Testes. Um efeito que diga que o alvo sempre falha ou sempre é bem-sucedido garante uma Falha ou um Sucesso normais, e apenas um efeito que cite o crítico garante uma Falha Crítica ou um Sucesso Crítico (Capítulo 1.2 - Testes e Proficiência). Os preços partem de pontos equivalentes do Bônus de Teste: Falha ou Sucesso garantidos valem 12 pontos, e um crítico garantido vale 18 pontos (1,5 vez). Cada ponto custa o preço do bônus equivalente da seção 6.2, e os resultados são cobrados pelo mesmo preço quando beneficiam ou prejudicam.

|Efeito|Uma Perícia|Desviar|Salvaguardas de um Atributo|Uma Salvaguarda específica|
|---|---|---|---|---|
|Sempre Falha|3 PMs|12 PMs|2,4 PMs|1,2 PM|
|Sempre Sucesso|3 PMs|12 PMs|2,4 PMs|1,2 PM|
|Sempre Falha Crítica|4,5 PMs|18 PMs|3,6 PMs|1,8 PM|
|Sempre Sucesso Crítico|4,5 PMs|18 PMs|3,6 PMs|1,8 PM|

Os preços são por 1 Rodada e seguem os multiplicadores de duração da seção 6.2 e da seção 6.4. "Desviar" inclui todos os Testes para Desviar do alvo, contra Ataques Físicos e Mágicos. "Uma Salvaguarda específica" é uma única Salvaguarda, como a próxima que o alvo fizer ou a causada por um efeito específico, e custa metade do preço das Salvaguardas de um Atributo, como no fator de efeitos que só funcionam na próxima coisa que o alvo faz.

### 6.6 Efeitos utilitários

Efeitos situacionais, narrativos ou de informação não têm uma linha própria na tabela. Cada um é enquadrado em um Patamar, que define o preço por duração. Para escolher o Patamar, compare o efeito com os exemplos de cada um. Na dúvida entre dois, escolha o mais alto.

|Patamar|1 Rodada|2 Rodadas|3 Rodadas|4 Rodadas|1 Encontro|
|---|---|---|---|---|---|
|Trivial|0 PM|0 PM|0 PM|0 PM|0 PM|
|Menor|0,25 PM|0,3125 PM|0,375 PM|0,4375 PM|0,625 PM|
|Moderado|0,75 PM|0,9375 PM|1,125 PM|1,3125 PM|1,875 PM|
|Maior|2 PMs|2,5 PMs|3 PMs|3,5 PMs|5 PMs|
|Superior|5 PMs|6,25 PMs|7,5 PMs|8,75 PMs|12,5 PMs|

Os efeitos utilitários seguem os mesmos multiplicadores de duração da seção 6.2. Efeitos instantâneos usam a coluna de 1 Rodada. Durações maiores que 1 Encontro seguem a seção 6.4. Em Magias com Área, efeitos utilitários usam o Peso de Área Mínimo.

- **Trivial**: efeito sem impacto mecânico mensurável ou que apenas substitui algo que qualquer um faria de graça, como se comunicar por um curto período (Mensagem) ou produzir água (Criar Água).
- **Menor**: efeito situacional sem impacto direto em combate, como respirar em locais sem ar (Bolha de Ar), esconder um cheiro ou mascarar a aura de um Objeto.
- **Moderado**: efeito situacional relevante, capaz de mudar uma cena sem controlar Criaturas, como uma ilusão sensorial convincente em uma região (Sons Fantasmas), um disfarce completo de aparência e voz ou uma comunicação de longo alcance.
- **Maior**: efeito que dá uma vantagem estratégica significativa, como revelar tudo sobre uma Criatura (a leitura do Livro do Fim) ou atravessar obstáculos que normalmente barrariam o caminho.
- **Superior**: efeito que reescreve a cena ou a mente, como alterar memórias ou criar um local inteiro habitável.