## Cobertura

Você pode proteger-se atrás de elementos do cenário, ganhando alguns efeitos. Há 2 tipos de Cobertura, a Parcial e a Total:

- **Cobertura Parcial**: você está atrás de alguma estrutura que, por padrão, não cobre totalmente o seu corpo, sendo necessário que você se esgueire para que ela o cubra por completo. Nesse caso, ela passa a ser uma Cobertura Total. Enquanto estiver atrás de uma Cobertura Parcial, todas as suas Defesas aumentam em 10.
- **Cobertura Total**: você está totalmente coberto atrás de uma estrutura e não pode ser detectado pela visão. Quem quiser atacá-lo precisa destruir a Cobertura primeiro, ou os Ataques não o atingem.

## Terreno Alto

Caso você esteja posicionado a pelo menos 9 metros acima de uma Criatura, você recebe 1 Bênção para acertar seus Ataques à Distância. Você passa a receber 1 Bênção adicional para cada 9 metros completos além dos 9 metros iniciais, até um máximo de 3 Bênçãos (a partir de 27 metros de altura).

## Flanquear

Caso você e um aliado seu estejam em lados opostos de uma Criatura, vocês dois recebem 1 Bênção para acertar os Ataques na Criatura. Se outros aliados seus também estiverem ao redor da Criatura, cercando-a por diversas direções, eles também recebem a Bênção.

## Alvos e áreas de efeito

Todo efeito que afeta outras Criaturas ou Objetos precisa dizer o que ele atinge. Um mesmo efeito pode ter um alvo único, múltiplos alvos ou uma área de efeito. A descrição do efeito indica qual deles ele usa, nos campos Alvo e Área.

### Resumo

A tabela a seguir resume todas as opções. As regras completas de cada uma estão nas seções seguintes. Todas as medidas são em metros.

|Tipo|Notação|Ponto de origem|Em resumo|
|---|---|---|---|
|Alvo único|Alvo: uma Criatura|o alvo|afeta um alvo à sua escolha dentro do alcance|
|Múltiplos alvos|Alvo: até 3 Criaturas|os alvos|afeta vários alvos à sua escolha dentro do alcance|
|Propagação|Propagação N|o alvo|o efeito passa para os Adjacentes a quem foi atingido, N vezes|
|Linha|Linha C x L|você|faixa reta de comprimento C e largura L|
|Linha Livre|Linha Livre C x L|você, ou outro ponto, se indicado|faixa de comprimento total C e largura L, traçada como você quiser|
|Cone|Cone C|você, ou outro ponto, se indicado|se abre em uma direção, com largura igual à distância até a origem|
|Cubo|Cubo L|um ponto dentro do alcance|cubo de lado L, com o centro no ponto|
|Cilindro|Cilindro R x A|um ponto dentro do alcance|cilindro de raio R e altura A, com o centro da base no ponto|
|Círculo|Círculo R|um ponto no solo dentro do alcance|círculo de raio R no chão, que afeta o solo e o que está sobre ele|
|Esfera|Esfera R|um ponto dentro do alcance|esfera de raio R, com o centro no ponto|

### Alcance

O Alcance é a distância máxima, em metros, até onde você pode escolher o alvo ou o ponto de origem do efeito. Efeitos que afetam apenas você não têm Alcance.

### Alvos

#### Alvo único

O efeito afeta um alvo à sua escolha dentro do alcance, seja uma Criatura, seja um Objeto, conforme o que a descrição permitir. Por exemplo, "Alvo: uma Criatura" ou "Alvo: uma Criatura ou um Objeto".

#### Múltiplos alvos

O efeito afeta uma quantidade de alvos à sua escolha dentro do alcance. Por exemplo, "Alvo: até 3 Criaturas". Os alvos são escolhidos todos de uma vez, e a descrição do efeito diz se um mesmo alvo pode ser escolhido mais de uma vez.

#### Propagação

A Propagação é um complemento do alvo único, escrito com um número, como em "Alvo: uma Criatura, Propagação 1". Além do alvo, o efeito atinge as Criaturas Adjacentes a ele. Com Propagação 2, atinge também as Criaturas Adjacentes às que foram atingidas pela Propagação 1, e assim por diante, até o número indicado. Cada Criatura é atingida uma única vez.

A Propagação atinge aliados e inimigos, a menos que a descrição do efeito diga o contrário. Apenas o alvo precisa estar dentro do alcance: as Criaturas atingidas pela Propagação não precisam. Se o alvo for um Objeto, o efeito afeta apenas ele, e a Propagação não ocorre.

### Áreas de efeito

Uma área de efeito afeta tudo o que estiver dentro dela, incluindo Criaturas aliadas e inimigas e Objetos, a menos que a descrição do efeito diga o contrário. Uma Criatura ou um Objeto está dentro da área se qualquer parte do seu espaço estiver dentro dela. Há 7 tipos de área: Linha, Linha Livre, Cone, Cubo, Cilindro, Círculo e Esfera.

Toda área tem um ponto de origem, o local de onde ela se propaga. Nas áreas com centro em um ponto (Cubo, Cilindro, Círculo e Esfera) e na Linha Livre, o ponto de origem faz parte da área. Na Linha e no Cone, ele não faz parte. Quando uma área parte de você, você não é afetado por ela, mesmo que o ponto de origem faça parte dela.

Uma área se propaga em linha reta a partir do ponto de origem e não atravessa o que a bloqueie por completo, como uma parede. Uma Cobertura Total impede que a área alcance quem ou o que está atrás dela. Uma Cobertura Parcial não impede.

#### Linha

A Linha é uma faixa reta, escrita como "Linha C x L", em que C é o comprimento e L é a largura, ambos em metros. Por exemplo, "Linha 9 x 3" tem 9 metros de comprimento e 3 metros de largura.

A Linha sempre parte de você, na direção que você escolher, e afeta tudo o que estiver dentro da faixa.

#### Linha Livre

A Linha Livre segue as mesmas regras da Linha, mas, em vez de ser reta, você a traça como quiser, delimitando a área que deseja afetar. Alguns efeitos indicam um ponto de origem diferente para ela, como "Ponto de Origem: qualquer local no alcance". Nesse caso, o traçado começa nesse ponto, que também é afetado. Sem essa indicação, ela parte de você, e você não é afetado por ela. Por exemplo, "Linha Livre 9 x 3" pode ser traçada em qualquer formato, desde que tenha no máximo 9 metros de comprimento total, medidos ao longo do traço, e 3 metros de largura.

#### Cone

O Cone é escrito como "Cone C", em que C é o comprimento em metros. Ele se abre em uma direção à sua escolha, inclusive para cima ou para baixo, e a largura em qualquer ponto dele é igual à distância desse ponto até a origem. Por exemplo, um "Cone 9" tem 9 metros de comprimento e 9 metros de largura na ponta.

Por padrão, o Cone parte de você. Alguns efeitos indicam um ponto de origem diferente, como "Ponto de Origem: qualquer local no alcance". Nesse caso, o Cone parte desse ponto, e você escolhe a direção dele ao usar o efeito.

#### Cubo

O Cubo é escrito como "Cubo L", em que L é o comprimento de cada lado em metros. Por exemplo, "Cubo 3" é um cubo de 3 metros de lado. O centro do Cubo é um ponto à sua escolha dentro do alcance, que pode estar no ar. O Cubo é sempre alinhado ao Grid, ou seja, as suas faces acompanham as linhas dele.

#### Cilindro

O Cilindro é escrito como "Cilindro R x A", em que R é o raio e A é a altura, ambos em metros. O centro da base do Cilindro é um ponto à sua escolha dentro do alcance, e ele se estende para cima a partir desse ponto. Por exemplo, "Cilindro 3 x 9" é um pilar de 3 metros de raio e 9 metros de altura. Para um Cilindro que parta do solo, escolha um ponto no solo. Para um Cilindro no ar, escolha um ponto no ar.

#### Círculo

O Círculo é escrito como "Círculo R", em que R é o raio em metros. Ele funciona como o Cilindro, mas sem altura: afeta apenas o solo e o que estiver em contato com ele. Por exemplo, "Círculo 3" afeta o solo e tudo o que está sobre ele em um raio de 3 metros. O centro do Círculo precisa ser um ponto no solo dentro do alcance, e não é possível escolher um ponto no ar.

#### Esfera

A Esfera é escrita como "Esfera R", em que R é o raio em metros. Por exemplo, "Esfera 3" afeta tudo em um raio de 3 metros. O centro da Esfera é um ponto à sua escolha dentro do alcance, que pode estar no ar.

### Colisão

Alguns efeitos dependem de um projétil ou de um Objeto lançado, como uma bomba. A descrição do efeito diz se ele precisa colidir. Nesse caso, o projétil segue em linha reta até o ponto escolhido, e o efeito ocorre no primeiro obstáculo do caminho, seja ele parte do cenário, seja uma Criatura. Se nada bloquear o caminho, o efeito ocorre no ponto escolhido.

## Usando o Grid

O Grid é opcional, mas as regras de posicionamento foram pensadas para funcionar nele. Esta seção reúne, em um só lugar, como cada regra se traduz em quadrados. Para converter metros em quadrados, divida por 1,5. Por exemplo, 18 metros equivalem a 12 quadrados.

### Espaço das Criaturas

Cada Criatura ocupa os quadrados do seu Tamanho, como mostra a tabela do Capítulo 1.4. Criaturas Pequenas e Médias ocupam 1 quadrado, e até 4 Criaturas Minúsculas podem dividir um mesmo quadrado.

### Medindo distâncias

Para medir uma distância, conte os quadrados em linha reta, do quadrado mais próximo de uma Criatura até o da outra. As diagonais contam como 1 quadrado, assim como as direções ortogonais. Isso vale para o Deslocamento, o Alcance e qualquer outra distância.

### Pontos de origem

O ponto de origem de uma área é sempre um vértice ou o centro de um quadrado. A Linha e o Cone que partem de você começam em um vértice do seu espaço, à sua escolha.

### Quais quadrados são afetados

Uma área é desenhada sobre o Grid com a sua forma exata. Qualquer quadrado que tenha qualquer parte dentro da área é incluído, mesmo que seja uma parte pequena. Uma Criatura é afetada se qualquer um dos quadrados que ela ocupa for incluído. Uma Criatura que ocupa vários quadrados precisa ter apenas 1 deles incluído.

Não existe regra especial para diagonais. Uma Linha ou um Cone na diagonal é desenhado do mesmo jeito que na ortogonal, e todo quadrado tocado por ele conta.

### Regras e o Grid

| Regra            | No Grid                                                                                                          |
| ---------------- | ---------------------------------------------------------------------------------------------------------------- |
| Adjacência       | quadrados vizinhos, incluindo as diagonais                                                                       |
| Alcance          | contado em quadrados, com as diagonais valendo 1 quadrado                                                        |
| Deslocamento     | cada quadrado percorrido custa 1,5 metro de Deslocamento, inclusive nas diagonais                                |
| Propagação       | cada passo inclui todos os quadrados Adjacentes aos que já foram atingidos                                       |
| Linha            | faixa com L ÷ 1,5 quadrados de largura, partindo de um vértice do seu espaço                                     |
| Linha Livre      | faixa traçada sobre o Grid, com L ÷ 1,5 quadrados de largura, contando todo quadrado tocado                      |
| Cone             | triângulo cuja largura na ponta é igual ao comprimento                                                           |
| Cubo             | quadrado alinhado ao Grid, com L ÷ 1,5 quadrados de lado                                                         |
| Círculo e Esfera | círculo com R ÷ 1,5 quadrados de raio, com o centro em um vértice ou no centro de um quadrado                    |
| Cilindro         | o mesmo círculo da Esfera, com a altura medida em metros acima do ponto de origem                                |
| Empurrar         | 1 quadrado por ponto de Força                                                                                    |
| Flanquear        | você e o aliado estão em lados opostos quando uma linha reta entre os dois atravessa o espaço da Criatura        |
| Terreno Alto     | 9 metros equivalem a 6 quadrados de altura                                                                       |
| Queda Livre      | quedas de até 3 quadrados não causam dano, e cada 2 quadrados completos além disso causam 1d6 de Dano de Impacto |
| Cobertura        | vale quando um elemento do cenário está entre o atacante, ou o ponto de origem da área, e o alvo                 |