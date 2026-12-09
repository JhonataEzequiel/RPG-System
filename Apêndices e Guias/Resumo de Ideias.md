Resumo das ideias adotadas até agora para o sistema de dados. Tudo aqui é provisório e serve de base para a reescrita do Capítulo 1.

## Princípios

- Só Testes rolam dados. O dano de um Ataque é derivado da rolagem do próprio Teste, sem rolagem adicional.
- Todo Teste usa exatamente 2 dados, nem mais, nem menos.
- O dado do Atributo faz o papel que o Modificador fazia. Os bônus de Teste só existem de dois tipos: Benefícios (+2) e Penalidades (-2).
- Perícias e Proficiências deixam de existir. Seu papel passa para as Atividades e para as Habilidades.
- O Nível 20 é a recomendação padrão, mas não existe um limite propriamente dito. Evoluir além do Nível 20 fica a critério do Mestre.

## Dado do Atributo

Cada Atributo tem um dado que depende do seu valor. A cada 2 pontos, o dado sobe um degrau:

|Valor do Atributo|Dado|
|---|---|
|1 ou menos|d4|
|2-3|d6|
|4-5|d8|
|6-7|d10|
|8 ou mais|d12|

Os degraus são, em ordem: d4, d6, d8, d10 e d12.

## Como funciona um Teste

1. O Mestre pede o Teste e diz o Atributo (ou os dois Atributos) e a CD.
2. Você rola o dado de cada Atributo pedido e soma os resultados.
3. Você soma ou subtrai os Benefícios e as Penalidades.
4. Se o total for igual ou superior à CD, você é bem-sucedido.

- **Dois Atributos**: você rola um dado de cada. Por exemplo, com Força 2 (d6) e Destreza 4 (d8), um Teste de Força e Destreza rola d6 + d8.
- **Um Atributo só**: você rola dois dados daquele Atributo. Por exemplo, com Destreza 4, rola d8 + d8.
- Os Atributos de cada Teste são os sugeridos pela Atividade. O Mestre pode mudá-los como quiser, inclusive usando apenas um Atributo.

## Benefícios e Penalidades

- Um **Benefício** soma 2 ao total do Teste. Uma **Penalidade** subtrai 2 do total.
- São cumulativos e se anulam um a um. Por exemplo, dois Benefícios e uma Penalidade equivalem a um Benefício (+2).
- O acúmulo é livre, sem limite.
- Benefícios e Penalidades valem apenas na soma do Teste, nunca no dano.
- Não existem outros tipos de bônus de Teste. Se um efeito precisar de um valor diferente, ele deve ser expresso em Benefícios ou Penalidades.

### Nomenclatura

- O personagem **recebe** um Benefício ou uma Penalidade: "você recebe um Benefício em Testes para se esconder", "você recebe uma Penalidade em Ataques".
- Quando o personagem é o agente, ele **impõe**: "você impõe uma Penalidade ao alvo em Testes de Percepção".
- Quando o efeito vem de uma Condição ou situação, usa-se a forma neutra: "quem Ataca você recebe um Benefício".
- Os termos são capitalizados por serem termos do sistema.

## Ataques e dano

- O Ataque usa a soma dos dois dados para ser comparada com a CA. Se a soma for igual ou superior à CA, o Ataque acerta.
- Ao acertar, o dano é o maior dos dois dados do Teste, mais os demais componentes do dano. Ao errar, o dano é 0.
- Cada Escala da Arma corresponde a um dado do Teste (a ser detalhado no Capítulo 4.2).
- O dano cresce bastante ao longo dos Níveis, assim como os PVs dos monstros. O dado vale pouco nos Níveis altos e continua servindo principalmente para acertar.
- Dano, PVs e Resistências são a principal referência da força de uma criatura: o jogador percebe que antes causava 1 de dano e agora causa 150. A CA continua sendo uma medida de acerto.
- Acerto e CA são limitados (a soma máxima de dois dados é 24), enquanto dano e PVs não têm teto. Essa assimetria é intencional.

### Componentes do dano

O dano de um Ataque vem de cinco componentes:

|Componente|O que é|Muda quando|
|---|---|---|
|Dado|O maior dos dois dados do Teste|A cada rolagem|
|Arma|O dano da Arma usada, com seus aprimoramentos|Você troca ou aprimora a Arma|
|Atributo|A soma dos valores dos Atributos que a Fonte escala|Você sobe de Nível|
|Habilidades|O dano adicional concedido por Habilidades|Você adquire Habilidades|
|Outros efeitos|Magias de aliados, itens vestidos, consumíveis etc.|Durante o combate|

- "Fonte" é a origem do Ataque (Arma, Magia, Item Arremessável ou Ataque Desarmado). Para evitar ambiguidade, as parcelas do dano são chamadas de componentes.
- A regra de dano adicional do Capítulo 1.6 continua valendo: ela define o tipo de dano de cada instância adicional.

### Ficha de Ataques

A ficha tem uma seção de Ataques, com uma linha por Ataque. Cada linha traz:

- a Fonte;
- os Atributos que a Fonte escala (que também definem os dados do Teste);
- o dano da Arma;
- o valor dos Atributos somados;
- o dano das Habilidades que valem para aquele Ataque;
- uma linha em branco para Outros efeitos, que muda durante o combate.

O jogador soma Arma, Atributo e Habilidades uma vez e anota o total como dano fixo. Na mesa, ele soma apenas o maior dado, o dano fixo e os Outros efeitos. Como cada Ataque tem a sua linha, Habilidades que só valem para certas Armas não causam problema.

## Críticos

Os críticos são sempre iguais e não dependem de Benefícios nem de Penalidades.

- **Sucesso Crítico**: os dois dados tiram números iguais, com valor 6 ou superior. Por exemplo, 6 e 6 ou 7 e 7. Com 5 e 5, a rolagem é normal.
- **Erro Crítico**: os dois dados tiram 1 e 1.
- Com dados de tipos diferentes, o Sucesso Crítico exige apenas que os dois dados saiam com o mesmo número.
- Um Sucesso Crítico em um Ataque sempre acerta e dobra o dano total.

## Atributos negativos

- Um Atributo negativo subtrai do total um dado do tamanho do seu módulo. Quanto pior o Atributo, maior o dado subtraído. Por exemplo, com Sabedoria 4 (d8) e Arcano -4 (-d8), um Teste de Sabedoria e Arcano rola d8 − d8.
- O dado subtraído é sempre o do Atributo que for negativo. A ordem das somas e subtrações não altera o resultado.
- Um total negativo é apenas uma falha comum.
- **Críticos com Atributo negativo**:
    - Com um dado positivo e um negativo, se o dado positivo tirar 1, é um Erro Crítico. Qualquer outro caso é um sucesso ou uma falha comum, e não existe Sucesso Crítico.
    - Com dois dados negativos (inclusive em um Teste de um Atributo só com Atributo negativo), o resultado é sempre uma falha comum.
- O valor mínimo de um Atributo continua sendo -10.
- Atributos negativos dão identidade a criaturas e custo real à Limitação inicial. Na criação, a escolha é livre, com um aviso ao jogador: faça isso por sua conta e risco. Quem começa com um Atributo muito baixo será ruim nos Testes dele, o que incentiva o jogo em grupo.

## Papel do valor do Atributo

O dado decide a chance de sucesso, e o valor do Atributo decide a magnitude. Cada Atributo contribui de uma forma diferente:

- **Dado**: o dado do Atributo sobe até o valor 8. Depois disso, o valor continua crescendo por outros papéis.
- **Dano, cura e outros efeitos**: o valor do Atributo soma ao dano de Armas, Magias e outras fontes que escalam com ele, e à quantidade curada por Magias.
    - Uma fonte pode escalar com no máximo dois Atributos, e os dois valores se somam. Não existe Atributo principal.
    - Uma fonte que escala com um Atributo só soma o valor uma vez. Por exemplo, com 20 de Força, o bônus é 20, e não 40.
    - A fonte pode escalar com qualquer Atributo, inclusive de forma heterodoxa, como uma espada que escala com Vínculo.
- **Requisitos**: Habilidades, Armas e outros itens exigem valores mínimos de Atributo.
- **Constituição**: influencia os PVs.
- **Sabedoria**: influencia os PMs.
- Em geral, onde o sistema usava o Modificador de um Atributo, passa a usar o valor completo do Atributo. Isso vale para os PVs, os PMs e os Pontos retroativos.

## Salvaguardas

- **CD = 4 + valor do Atributo de quem causa o efeito.** O Atributo é um dos presentes nos Requisitos de Atributos da Magia ou Habilidade, à escolha de quem a usa.
- A CD não tem teto. O equilíbrio é controlado pelos Benefícios que as criaturas devem possuir em cada Nível.
- O alvo faz um Teste normal, com o dado do Atributo da Salvaguarda, e precisa igualar ou superar a CD.
- As Habilidades não alteram a CD: elas impõem Penalidades à rolagem do alvo. Cada Penalidade equivale a 2 pontos a mais de CD.
- A CD de Empurrar segue a mesma fórmula, com o valor de Força.
- A regra de que todos são Proficientes em todas as Salvaguardas deixa de existir.
- Os números (o 4 da fórmula) são um ponto de partida para o balanceamento.

## Força e Constituição

Continuam sendo Atributos separados. Juntá-los faria o personagem de dano ser automaticamente o de mais PVs, eliminaria as combinações de Teste como Força e Constituição e uma das Salvaguardas, e impediria combinações como um personagem forte e doentio. A crítica de que a Constituição não tem uso ofensivo pode ser resolvida com Armas e Magias que escalam com ela.

## Atividades

O Capítulo 1.15 deixa de ser o de Perícias e passa a ser o de Atividades, como se esconder, cozinhar e perceber. Qualquer personagem pode tentar qualquer Atividade.

Cada Atividade traz:

- uma descrição e o que acontece ao ter sucesso (por exemplo, ao se esconder, você fica Furtivo);
- os Atributos sugeridos, que são os que normalmente impactam a Atividade.

Exemplos provisórios (os nomes são apenas ilustrativos):

|Atividade|O que é|Atributos sugeridos|
|---|---|---|
|Esconder|Você se esconde e fica Furtivo.|Destreza e Sabedoria|
|Cozinhar|Você tenta preparar uma refeição.|Sabedoria e Constituição|
|Perceber|Você foca seus sentidos para perceber algo ao seu redor.|Sabedoria e Arcano|

A CD de se esconder é 4 + o valor de Sabedoria da criatura da qual você quer se esconder.

A lista é um guia e não um limite: o Mestre pode pedir Testes de atividades que não estejam nela.

## Habilidades no lugar de Perícias

A especialização em uma Atividade vem das Habilidades, que concedem Benefícios. Por exemplo: "Você recebe um Benefício em Testes para se esconder."

## Pontos em aberto

- Quantidade e nomes das Atividades: nem muitas, nem poucas, e como as Habilidades delimitam o que cada uma cobre.
- Interação entre as Atividades de esforço físico e as regras de Pular e Empurrar: será reescrita.
- Requisitos de Habilidades que supõem um teto de Atributo, como "Arte Nobre", que exige 10 e proíbe ter outro Atributo com valor 10.
- Papel do valor de Carisma, Vínculo, Arcano, Força e Destreza fora das fontes de dano: serão discutidos um a um.
- Números que antes dependiam do Modificador (Pular, CA, Percepção Passiva fora da CD de se esconder e valores fixos de bônus e penalidade): serão alterados um a um ao longo da reescrita.
- Valores fixos pequenos que ficam irrelevantes com o dano em centenas (Sangramento, Queda Livre, Resistência de Petrificado, Dano Contínuo): serão decididos caso a caso. Alguns permanecem baixos e escalam apenas com certas Habilidades.
- Rework dos Dados de Vida e de Mana e dos Descansos Curtos, a ser pensado mais tarde. A cura de Magias também precisa acompanhar o crescimento de PVs e de dano.
- Régua dos bônus fixos de dano em Habilidades: ainda não decidida.
- Dano de Magias em Área: a tendência é rolar apenas o dano, com os alvos que desviam fazendo uma Salvaguarda. A decidir.
- Escala das CDs e da CA, dano de Queda Livre, Resistências e Morte direta: serão discutidos mais adiante.