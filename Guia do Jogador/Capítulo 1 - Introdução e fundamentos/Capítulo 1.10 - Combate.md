## Ataques e tipos de Ataque

Um Ataque é definido como uma tentativa de uma Criatura de atingir um alvo e causar dano. Existem dois tipos de Ataque: os Ataques Mágicos e os Ataques Físicos. Ambos são subdivididos em duas categorias cada: Ataques Corpo a Corpo e Ataques à Distância. Os Ataques Mágicos são aqueles advindos de Magias, enquanto os Ataques Físicos são causados por meios físicos. Toda Magia que cause dano é um Ataque, a não ser que seja especificado o contrário. O custo de Vigor de um Ataque é especificado em cada Arma, Magia ou outra forma de Ataque.

- **Ataque Corpo a Corpo**: o atacante faz contato direto com o oponente, ou seja, vai até ele e tenta aplicar o dano.
- **Ataque à Distância**: o atacante atinge o oponente sem fazer contato direto com ele, seja por meio de projéteis, arremessos, Magias ou outros efeitos que alcancem o alvo à distância.

## Postura

Toda Criatura possui uma Postura. A Postura é um medidor numérico que representa a resistência de uma Criatura à perda de equilíbrio. Esse valor varia de Criatura para Criatura: quanto mais alta a Postura, mais resistente ela é à perda de equilíbrio.

Assim como os PVs, a Postura se divide em Postura Máxima, Postura Atual e Postura Temporária. A Postura Temporária segue regras análogas às dos PVs Temporários, mas dura até o fim do Encontro por padrão, podendo durar mais ou menos, dependendo da fonte do efeito.

A grande maioria das formas de causar dano do jogo causam também dano à Postura. A quantidade de dano à Postura que elas causam é especificada em cada uma dessas diversas maneiras de causar dano.

## Testes de Ataque e Evasão

Um Ataque sempre possui um ou dois Atributos associados a ele. O Ataque em si especifica quais são esses Atributos, seja uma Arma, Magia, ou qualquer outra fonte. Todo Ataque requer um Teste para acertar. Um Teste de Ataque utiliza um dos Atributos associados ao Ataque, ou ambos, se a fonte do Ataque utilizar mais de um. Os Ataques causam dano ao acertar, e dano à Postura.

A CD para o Teste de Ataque é chamada de Evasão. Todas as Criaturas possuem Evasão. Evasão é um número que determina o quão esguio alguém é naturalmente, sem fazer um esforço ativo para evitar o Ataque. A Evasão é calculada da seguinte maneira:

**Evasão = 4 + valor de Destreza ou valor de Adaptabilidade**

O tipo de CD da Evasão acompanha o padrão para o Nível da Criatura, ou seja, conforme a Criatura sobe de Nível, acertá-la se torna mais difícil. Essa regra também vale para você. Os efeitos ao fazer um Teste de Ataque são:

- **Falha Absoluta**: você erra o Ataque e se desequilibra um pouco, recebendo 10 de dano à sua Postura.
- **Falha**: você erra o Ataque.
- **Sucesso**: você acerta o Ataque.
- **Sucesso Absoluto**: você acerta o Ataque, causando o dobro do custo de Vigor do Ataque de dano adicional à Postura do alvo.

Caso vários alvos sejam atingidos ao mesmo tempo por um só Ataque, você rola um só Teste contra a maior Evasão entre os alvos. Se acertar, o Ataque acerta todos os alvos. Se errar, o Ataque erra todos os alvos.

## Adjacência

Uma Criatura é considerada Adjacente à outra caso esteja em até 1,5 metro de distância, medida a partir dos pontos mais próximos entre elas. Caso esteja utilizando um Grid, uma Criatura é considerada Adjacente à outra caso um dos quadrados que ela ocupa esteja entre os quadrados que circundam os quadrados ocupados pela outra, incluindo as diagonais.

## Alcance de Ataques

O alcance de um Ataque varia de acordo com o tipo. No caso de um Ataque Corpo a Corpo, o padrão é de 1,5 metro, ou seja, Adjacente. Algumas Armas e efeitos podem aumentar esse alcance. Para um Ataque à Distância, isso depende da fonte do Ataque.

## Desviar

Quando você estiver para receber um Ataque, mas antes de saber o resultado da rolagem do Teste, você pode tentar Desviar. Desviar é uma Reação que custa 2 de Vigor. Você adiciona 1 Maldição ao Ataque. Desviar do Ataque com sucesso é fazer com que o Ataque obtenha uma Falha após você Desviar.

Caso o Ataque atinja vários alvos, apenas aquele com a maior Evasão pode Desviar, já que ele quem determina a CD do Teste de Ataque.

### Locomoção ao Desviar

Ao Desviar de um Ataque, você tem a opção de se deslocar até o local adjacente desocupado mais próximo, inclusive na diagonal.

## Guarda

Ao ser alvo de um Ataque, mas antes de saber o dano causado pelo Ataque, você pode entrar em Guarda, colocando-se em posição para receber o Ataque. Você não pode entrar em Guarda se já tiver tentado Desviar e tiver falhado, e não pode Desviar de um Ataque contra o qual já tenha entrado em Guarda. Entrar em Guarda custa 1 de Vigor e é considerado uma Reação. Você adiciona o seu valor de Força e de Constituição, com mínimo de 1, à Defesa Física e à Defesa Mágica. A duração é Instantânea, valendo somente para aquele Ataque, e você só pode entrar em Guarda uma vez por Ataque recebido.

### Efeitos de Desviar e Guarda na Postura

Se você Desviar de um Ataque com sucesso, o dano que ele causaria à Postura é anulado. Caso entre em Guarda, o dano à Postura é apenas metade do que normalmente causaria.

## Postura esgotada

A Postura mínima é 0. Quando ela atinge 0, ocorre uma Quebra de Postura: a Criatura se desequilibra e fica Vulnerável.

### Sequência da Quebra de Postura

1. A Postura da Criatura chega a 0, e ela fica Vulnerável.
2. O combate é pausado, mesmo que a Quebra de Postura tenha ocorrido durante o Turno do outro grupo, por meio de uma Reação, por exemplo. Nesse caso, o Ataque Crítico e a sua preparação ocorrem fora do Turno de quem os realiza, nos limites descritos a seguir. O estado Vulnerável não segue as regras padrão de duração: ele permanece até que o Ataque Crítico seja realizado ou recusado.
3. O grupo que causou a Quebra de Postura (o grupo atacante) decide se tentará um Ataque Crítico contra a Criatura Vulnerável.
4. Se o grupo atacante optar por tentar, ele se prepara e realiza o Ataque Crítico. Se optar por não tentar, aplicam-se as regras de "Recusar o Ataque Crítico".

### Ataque Crítico

Um Ataque Crítico é um Ataque que não custa Vigor, sempre obtém um Sucesso, se beneficia de todos os efeitos que beneficiam Ataques e tem o seu dano multiplicado. O multiplicador exato depende da Arma, Magia ou maneira de atacar utilizada, sendo especificado em cada regra individualmente.

O Ataque Crítico segue estas regras:

- tem o mesmo alcance de um Ataque normal;
- é realizado apenas um por Quebra de Postura, por qualquer integrante do grupo atacante que estiver no alcance;
- a Criatura Vulnerável não pode Desviar dele, nem entrar em Guarda;
- o grupo atacante não pode realizar outros Ataques contra a Criatura Vulnerável;
- Dano Contínuo e Dano Persistente não removem o estado Vulnerável;
- depois dele, a Criatura deixa de estar Vulnerável, e a sua Postura volta ao máximo.

### Preparação do Ataque Crítico

Caso o grupo atacante opte por tentar o Ataque Crítico, qualquer integrante dele pode, mesmo fora do seu Turno, fazer o seguinte antes de realizá-lo:

- realizar Ações de Movimento; e
- trocar o item que está equipado em uma de suas mãos (explicações no próximo subcapítulo).

Os aliados da Criatura Vulnerável ainda podem interceptar quem se locomover até ela por meio de Ataques de Oportunidade.

### Recusar o Ataque Crítico

Caso o grupo atacante opte por não realizar o Ataque Crítico, a Criatura deixa de estar Vulnerável, e a sua Postura volta ao máximo, mas ela sofre uma penalidade de -3 no Vigor Máximo até o fim do próximo Turno dela e não pode realizar Ações de Movimento até lá.

### Exemplo de Quebra de Postura

Durante o seu Turno, você reduz a Postura de um lobo a 0. O lobo fica Vulnerável, e o combate é pausado. O seu grupo decide tentar o Ataque Crítico: um aliado seu, que estava distante, anda até o lobo e, como nenhum aliado do lobo está por perto para realizar um Ataque de Oportunidade, ele realiza o Ataque Crítico sem pagar Vigor. O dano é multiplicado conforme a Arma utilizada, o lobo deixa de estar Vulnerável, e a Postura dele volta ao máximo.

Se o seu grupo tivesse recusado o Ataque Crítico, o lobo também deixaria de estar Vulnerável e teria a Postura restaurada, mas sofreria uma penalidade de -3 no Vigor Máximo até o fim do próximo Turno dele e não poderia realizar Ações de Movimento até lá.

## Pontos Fracos

Algumas Criaturas possuem certos Pontos Fracos. Estes são locais que, quando acertados, causam dano adicional à Postura. Eles são mais difíceis de acertar por padrão, impondo Maldições no seu Ataque caso você deseje acertá-los. Além disso, ao causar uma certa quantidade de dano em um Ponto Fraco, um efeito adicional pode ser desencadeado, dependendo da Criatura.

### Descobrindo os Pontos Fracos

Alguns Pontos Fracos precisam de um Teste de Perícia para serem descobertos, enquanto outros são óbvios e fáceis de notar, não necessitando de um Teste. A Perícia do Teste varia, sendo indicada para cada Ponto Fraco, assim como a CD do Teste. Os detalhes sobre o Teste estão sempre indicados na ficha da Criatura, à qual o Mestre tem acesso. No primeiro caso, o Teste funciona assim:

1. Quando o combate começa, o Mestre pede que cada um do seu grupo faça o Teste da Perícia em questão, sem custo de Vigor. Esse Teste é específico para o início de combate, e você pode utilizar outro Teste de Perícia no seu Turno sem problema.
2. Conta-se quantos integrantes do grupo falharam.
3. Se metade ou mais do grupo falhar, vocês não descobrem os Pontos Fracos. Cada um pode, então, repetir o Teste individualmente uma vez por Turno, ao custo de 1 de Vigor.
4. Se menos da metade falhar, todos descobrem os Pontos Fracos da Criatura.

Exemplo: em um grupo de 4 integrantes, se 2 falharem no Teste, metade do grupo falhou, e vocês não descobrem os Pontos Fracos. Se apenas 1 tivesse falhado, menos da metade teria falhado, e todos descobririam.

### Várias Criaturas com Pontos Fracos

Caso haja múltiplas Criaturas com Pontos Fracos em um só Encontro, a mais alta entre as CDs para descobrir os Pontos Fracos dessas Criaturas é utilizada em todos os Testes. Ao cumprir os critérios descritos acima, todos os Pontos Fracos de todas as Criaturas são revelados.

### O que é revelado

Descobrir um Ponto Fraco revela onde ele está, quanto de dano adicional à Postura você causa ao acertá-lo, e qual a quantidade de Maldições que ele impõe ao seu Ataque quando tentar acertá-lo, e nada além disso. Você não saberá se há um efeito adicional ao acertar o Ponto Fraco e causar uma certa quantidade de dano, nem qual seria esse efeito.

## Ações básicas de combate

Você pode realizar algumas Ações básicas durante o combate. Elas tem custo de Vigor próprio, além de efeitos e requisitos próprios para serem realizadas.

As Ações "Ataque Preciso", "Ataque Forte" e "Ataque Carregado" podem ser utilizadas em conjunto, mas não podem ser utilizadas em conjunto com as outras aqui descritas. Você não pode realizar essas Ações em um Ataque Crítico.

### Ataque Preciso

Você se concentra antes de atacar, mirando de maneira precisa no inimigo. Você gasta 2 de Vigor, e recebe 1 Bênção para Atacar. Você pode escolher utilizar esta Habilidade após saber se o inimigo irá Desviar.

### Ataque Forte

Seu Ataque causa um adicional de dano igual ao custo de Vigor dele multiplicado pelo seu Nível. Você gasta 2 de Vigor para usar essa Ação.

### Ataque Carregado

Você carrega seu Ataque antes de desferir um golpe mais impactante. Seu Ataque causa um adicional de dano à Postura igual a duas vezes o custo de Vigor do Ataque. Você gasta 1 de Vigor para usar essa Ação.

### Ataque Conjunto

Quando um aliado seu estiver prestes a efetuar um Ataque você o auxilia, atacando ao mesmo tempo que ele. Essa Ação é considerada uma Reação, e o custo de Vigor é igual ao de seu Ataque. Caso seu Ataque acerte, o inimigo sofre uma das seguintes Condições: Atordoado 1 ou Sangrando 1, à sua Escolha. A Condição escolhida dura até o final do próximo Turno do alvo.

### Ataque de Oportunidade

Por padrão, caso um inimigo esteja no alcance dos seus Ataques Corpo a Corpo e tente sair desse alcance, você pode executar um Ataque como uma Reação, no momento em que ele começa a sair. Esse Ataque é chamado de Ataque de Oportunidade.

Um Ataque de Oportunidade custa a mesma quantidade de Vigor que um Ataque normal custaria com o mesmo meio utilizado e causa a mesma quantidade de dano se não for evitado. Sem Vigor suficiente, você não pode realizar um Ataque de Oportunidade. Caso haja mais de uma Criatura apta a realizar um Ataque de Oportunidade contra o mesmo alvo, o segundo só ocorre após o primeiro, sendo Desviado ou não.

### Empurrar

Você pode Empurrar uma Criatura-alvo que esteja Adjacente a você. Empurrar custa 1 de Vigor. A Criatura faz uma Salvaguarda de Fortitude, com CD igual a 4 mais o seu valor de Força. Com uma Falha, ela é empurrada para longe de você em 1,5 metro por ponto no seu valor de Força, e valores negativos de Força contam como 0. Com um Sucesso, ela permanece onde está.

### Equilibrar-se

Você pode se Equilibrar, recuperando parte de sua Postura. Você recupera 5 de Postura ao custo de 2 de Vigor.