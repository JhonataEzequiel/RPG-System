Este documento define como toda Habilidade é escrita, tanto as adquiridas com Pontos de Habilidade (Capítulo 5) quanto as Habilidades de Raça (Capítulo 3). A estrutura tem dois níveis: o cabeçalho, com os dados da Habilidade inteira, e os efeitos, cada um com os seus próprios dados. Toda Habilidade usa este mesmo layout, ainda que tenha apenas um efeito. A única exceção são as Habilidades de Raça, que não têm cabeçalho (confira "Regras de escrita"). Nenhum campo é obrigatório: cada campo só é escrito quando é necessário para o entendimento da Habilidade ou quando o autor quiser deixá-lo explícito. A única parte fixa é o tipo do efeito (Ativa ou Passiva), que sempre abre os parênteses.

## Layout

O bloco a seguir mostra todos os campos possíveis. Na prática, cada Habilidade usa apenas os que precisa.

```
## Nome da Habilidade

**Custo de Pontos de Habilidade**: X | **Requisitos de Atributos**: Y | **Requisitos de Habilidades**: Z | **Outros Requisitos**: W

Descrição geral: regras que valem para todos os efeitos da Habilidade.

- **Nome do Efeito 1** (Ativa | Tipo de Ação | Características: C | Custo de Vigor: X | Custo de Mana: Y | Alcance: Z | Alvo: W | Duração: V | Limite de Usos: U | Requisitos de Uso: R): descrição do efeito, incluindo a Salvaguarda, se houver.
  - **Falha Crítica**: o que acontece.
  - **Falha**: o que acontece.
  - **Sucesso**: o que acontece.
  - **Sucesso Crítico**: o que acontece.
  - **Nome da Intensificação** (Custo de Mana adicional: Y): descrição da intensificação.
- **Nome do Efeito 2** (Ativa | Movimentação, Ataque | Custo de Vigor: X | Alcance: Z): descrição do efeito.
- **Nome do Efeito 3** (Ativa | Reação, Ataque | Gatilho: T | Custo de Vigor: X | Alcance: Z | Alvo: W): descrição do efeito.
- **Nome do Efeito 4** (Ativa | Ação Livre | Alcance: Z | Alvo: W | Duração: V): descrição do efeito.
- **Nome do Efeito 5** (Passiva | Características: C | Alvo: W | Duração: V | Requisitos de Uso: R): descrição do efeito.

Texto extra: explicações ou regras que valem para todos os efeitos da Habilidade, mas não se enquadram na descrição geral.
```

## Cabeçalho

O cabeçalho reúne apenas o que vale para a Habilidade inteira. Os requisitos do cabeçalho são os de aquisição: valem apenas no momento em que a Habilidade é adquirida. Os requisitos para usar um efeito são outra coisa e ficam no próprio efeito, no campo Requisitos de Uso.

|Campo|Preenchimento|
|---|---|
|Custo de Pontos de Habilidade|De 1 a 3.|
|Requisitos de Atributos|O nome de cada Atributo exigido e o valor mínimo, como em "3 de Arcano, Vínculo ou Carisma". Os Atributos são sempre escritos por extenso, sem siglas. Omitido se não houver Requisitos de Atributos.|
|Requisitos de Habilidades|Cada Habilidade que precisa ser adquirida antes, com o nome entre aspas e o custo dela, como em "Nome da Habilidade Requerida" de Custo X. Quando a Habilidade requerida pertence a outro Arquétipo, o Arquétipo também é indicado, como em "Nome da Habilidade Requerida" de Custo X do Arquétipo Y. Havendo mais de uma, são separadas por vírgulas. Omitido se não houver Requisitos de Habilidades.|
|Outros Requisitos|Todo requisito de aquisição que não seja de Atributos nem de Habilidades, como um Nível mínimo, ser Perito em uma Perícia, ser Proficiente em um tipo de Arma, ter um grau mínimo de Proficiência (como ser Especialista em Atletismo), ter um item ou não ter adquirido determinada Habilidade. Cada requisito é escrito no infinitivo, como em "ser Perito em Erudição". Havendo mais de um, são separados por ponto e vírgula. Omitido se não houver Outros Requisitos.|

## Outros Requisitos

Este campo é sempre o último do cabeçalho e reúne os requisitos de aquisição que não aparecem na maioria das Habilidades. Assim como os demais requisitos do cabeçalho, eles só são cobrados no momento da aquisição. Por exemplo:

```
## Memória Perfeita

**Custo de Pontos de Habilidade**: 1 | **Outros Requisitos**: ser Perito em Erudição
```

```
## Arte Nobre

**Custo de Pontos de Habilidade**: 1 | **Requisitos de Atributos**: 10 de Constituição, Sabedoria, Força, Destreza, Arcano, Vínculo ou Carisma | **Outros Requisitos**: estar no Nível 14; não ter outro Atributo com valor 10
```

Não confunda com os Requisitos de Uso. Um item que você só precisa ter no momento de adquirir a Habilidade, como um Grimório, vai em Outros Requisitos. Um item que você precisa ter para que o efeito funcione vai em Requisitos de Uso, no próprio efeito.

## Efeitos

Cada efeito é um item da lista, com os seus próprios campos entre parênteses. Os campos são sempre escritos na ordem da tabela.

|Campo|Aplica-se a|Preenchimento|
|---|---|---|
|Tipo (Ativa ou Passiva)|Todo efeito|Sempre o primeiro item. A Ativa é usada por você, é uma Ação (confira o Capítulo 1.6 - Ações) e, em geral, custa Vigor. A Passiva não é usada, não é uma Ação e não custa nada.|
|Tipo de Ação|Ativa|O segundo item de um efeito Ativo, quando escrito. Um ou mais tipos de Ação do Capítulo 1.6 - Ações: Movimentação, Ataque, Conjuração, Manobra, Interação, Perícia ou Genérica, além de Reação ou Ação Livre. Havendo mais de um, são separados por vírgula, com Reação ou Ação Livre sempre primeiro. Uma Ação que não seja Reação nem Ação Livre e não se encaixe em nenhum outro tipo é Genérica. Quando omitido em um efeito Ativo, ele é uma Ação Genérica. Efeitos Passivos não têm tipo de Ação.|
|Gatilho|Reação|A situação que permite usar a Reação, escrita no infinitivo, como em "ser atingido por um Ataque".|
|Características|Todo efeito|As Características do Capítulo 1.6 - Ações que o efeito tem e que precisam ser escritas, separadas por vírgula, como em "Visual, Ruidosa". As Características implícitas (Hostil, Mental e Movimento Forçado) não são escritas. Omitido se não houver.|
|Custo de Vigor|Ativa, exceto Ação Livre|A quantidade de Vigor. Omitido quando o efeito não custa Vigor.|
|Custo de Mana|Ativa|A quantidade de PMs. Omitido quando o efeito não custa Mana.|
|Alcance|Todo efeito|Apenas a distância até a qual o efeito pode ser usado: Adjacente, uma distância em metros, Deslocamento, uma fórmula que resulte em uma distância ou Ilimitado. Omitido quando o alcance não é relevante, como em efeitos que afetam apenas você.|
|Alvo|Todo efeito|Apenas quem ou o que é afetado: você, uma Criatura, múltiplas Criaturas, um Objeto, uma Área de Efeito (formato e tamanho) etc. Não indica distância. Costuma ser omitido quando a descrição já deixa claro quem é afetado, como nos efeitos que afetam apenas você. Só é escrito se ajudar no entendimento.|
|Duração|Todo efeito|Instantânea, uma quantidade de Rodadas, um Encontro, uma quantidade de horas ou de dias etc. Omitida quando o efeito é Instantâneo ou quando a duração já está explicada na descrição.|
|Limite de Usos|Todo efeito|Quantas vezes o efeito pode ser usado e a cada quanto tempo, como uma vez por Turno, por Rodada, por Encontro, por Descanso, por Descanso Curto ou por Descanso Longo. Em um efeito Passivo, que não é usado, o limite se refere a quantas vezes ele pode ter efeito. Omitido se não houver limite.|
|Requisitos de Uso|Todo efeito|As condições que precisam estar cumpridas para usar o efeito ou, se ele for Passivo, para que ele tenha efeito: itens, estado do personagem ou circunstância. Escrito no infinitivo, como em "estar com uma Arma que cause Dano Perfurante equipada". Quando o requisito for uma Arma com um Traço, segue o formato descrito em "Armas com Traço". Havendo mais de uma condição, são separadas por ponto e vírgula. Omitido se não houver.|
|Custo de Mana adicional|Intensificação|A quantidade de PMs pagos além do custo do efeito que a Intensificação modifica. É o único campo de uma Intensificação.|

## Tipo de Ação

O tipo de Ação diz como o efeito se encaixa nas regras do jogo, pois outras regras podem se referir a um tipo inteiro de Ação. Por exemplo:

```
- **Investida** (Ativa | Movimentação, Ataque | Custo de Vigor: 3 | Alcance: Deslocamento | Alvo: uma Criatura): descrição do efeito.
- **Contragolpe** (Ativa | Reação, Ataque | Gatilho: ser atingido por um Ataque Corpo a Corpo | Custo de Vigor: 2 | Alcance: Adjacente | Alvo: uma Criatura): descrição do efeito.
- **Palavra Rápida** (Ativa | Ação Livre | Alcance: 9 metros | Alvo: um aliado): descrição do efeito.
```

Um efeito Ativo com dois tipos de Ação conta como os dois para todos os efeitos. O custo de Vigor do efeito é o único pago, e não o das Ações básicas de cada tipo.

Uma Habilidade que conjura uma Magia usa o tipo Conjuração. O Ataque Mágico causado por uma Magia continua sendo um Ataque para as regras de Ataque, como explicado no Capítulo 1.6 - Ações.

## Características

As Características descrevem a natureza do efeito e podem ser usadas por outras regras, como as Imunidades (confira o Capítulo 1.6 - Ações). Elas ficam logo depois do tipo de Ação e do Gatilho, quando houver. Efeitos Passivos também podem ter Características. As Características implícitas, que o efeito tem automaticamente, como Hostil em um efeito que causa dano, não são escritas. Por exemplo:

```
- **Cântico Hipnótico** (Ativa | Genérica | Características: Sonora | Custo de Vigor: 2 | Alcance: 9 metros | Alvo: uma Criatura | Duração: 1 Rodada): descrição do efeito.
```

Como esse efeito causa a Condição Encantado, ele também é Mental, mas isso não é escrito.

## Requisitos de Uso

O Requisito de Uso pertence ao efeito, e não à Habilidade. Uma Habilidade com dois efeitos pode ter um Requisito de Uso em apenas um deles, ou um diferente em cada. Por exemplo:

```
## Linha de Frente

**Custo de Pontos de Habilidade**: 1 | **Requisitos de Atributos**: 2 de Força e 1 de Constituição

- **Linha de Frente** (Ativa | Genérica | Custo de Vigor: 1 | Requisitos de Uso: ter um aliado a até 18 metros de você; estar usando uma Armadura com Peso superior a 6): descrição do efeito.
- **Desativar Linha de Frente** (Ativa | Genérica | Custo de Vigor: 1): descrição do efeito.
```

Itens, equipamentos, estados do personagem e circunstâncias exigidos para usar um efeito sempre vão em Requisitos de Uso, e nunca no cabeçalho nem na descrição geral.

## Salvaguardas e graus de sucesso

Todo efeito que causa uma Salvaguarda descreve o que acontece em cada um dos quatro graus de sucesso (confira o Capítulo 1.2 - Testes e Proficiência). Os quatro são sempre descritos, a não ser que a Salvaguarda seja de um tipo, como a Básica ou a de Anulação, que já define o que acontece em cada grau (confira o Capítulo 1.2 - Testes e Proficiência). Nesse caso, o efeito escreve o tipo, como em "Salvaguarda Básica de Destreza", e descreve apenas o efeito completo, que é o aplicado na Falha. Um efeito pode alterar algum grau de um tipo, listando apenas os que mudam.

- Os graus ficam em itens recuados dentro do efeito, logo depois da descrição e antes das Intensificações, sempre na ordem Falha Crítica, Falha, Sucesso e Sucesso Crítico.
- Cada item tem o nome do grau em negrito, sem parênteses, seguido de dois-pontos e da descrição do que acontece.
- A descrição do efeito diz qual é a Salvaguarda, escrita como "Salvaguarda de Atributo", sem a CD, ou com o tipo, como em "Salvaguarda Básica de Atributo".
- Um grau sem consequência escreve "nada acontece". Um grau igual a outro pode ser escrito como "igual à Falha", por exemplo, mas nunca é omitido.
- Quando um mesmo efeito causa mais de uma Salvaguarda, cada uma abre um item recuado com o nome dela em negrito, e os quatro graus ficam recuados abaixo dele.
- Quando a Salvaguarda pode ser refeita durante o efeito, os graus da repetição são descritos no mesmo formato.

Exemplo:

```
- **Grito Aterrador** (Ativa | Genérica | Características: Sonora, Ruidosa | Custo de Vigor: 2 | Alcance: 9 metros | Alvo: uma Criatura | Duração: 1 Rodada): o alvo faz uma Salvaguarda de Sabedoria.
  - **Falha Crítica**: o alvo recebe Amedrontado 2.
  - **Falha**: o alvo recebe Amedrontado 1.
  - **Sucesso**: nada acontece.
  - **Sucesso Crítico**: nada acontece.
```

## Armas com Traço

Quando um efeito depende de uma Arma com um Traço específico, o Requisito de Uso é escrito no formato "uma Arma com o Traço X", sem acrescentar "equipada", "empunhada" ou "usada". Esse formato já subentende duas condições: a Arma precisa estar equipada, e ela precisa ser usada na atividade do efeito. Não basta empunhá-la: ela deve fazer parte do Ataque ou da ação. Aqui, "ação" se refere a qualquer atividade.

- Um Traço: "Requisitos de Uso: uma Arma com o Traço Haste".
- Mais de um Traço exigido ao mesmo tempo: "Requisitos de Uso: uma Arma com os Traços Leve e Ágil". A mesma Arma precisa ter todos eles.
- Traços alternativos: "Requisitos de Uso: uma Arma com o Traço Lâmina ou Haste". A Arma precisa ter pelo menos um deles.
- Combinado com outra condição: "Requisitos de Uso: uma Arma com o Traço Pesada; estar com as 2 mãos na Arma".

Exemplo de um efeito Ativo, que só funciona se o Ataque for feito com uma Arma com o Traço Haste:

```
- **Guarda Longa** (Ativa | Ataque | Custo de Vigor: 2 | Alvo: uma Criatura | Requisitos de Uso: uma Arma com o Traço Haste): descrição do efeito.
```

Se o personagem empunhar uma Arma com o Traço Haste em uma mão e uma Adaga na outra, e fizer o Ataque com a Adaga, o efeito não vale. Para efeitos Passivos que não estejam ligados a uma atividade, basta ter a Arma equipada.

## Regras de escrita

- Todos os campos são opcionais e só são escritos quando necessários para o entendimento do efeito ou quando o autor quiser. Um campo omitido não impõe custo, limite nem requisito.
- Um efeito Ativo sem tipo de Ação escrito é uma Ação Genérica. Efeitos Passivos não têm tipo de Ação.
- Requisitos de Uso que exigem uma Arma com Traço são escritos como "uma Arma com o Traço X" (confira a seção "Armas com Traço").
- Quando mais de um efeito da mesma Habilidade tem o mesmo Requisito de Uso, ele é repetido em cada um deles. Efeitos sem o requisito não o recebem.
- Requisitos de aquisição que não sejam de Atributos nem de Habilidades, como um Nível mínimo ou ser Perito em uma Perícia, ficam no campo Outros Requisitos do cabeçalho, e não na descrição geral.
- Alcance e Alvo são campos separados. O Alcance traz apenas a distância, e o Alvo traz apenas quem ou o que é afetado, sem mencionar o alcance. Por exemplo, "Alcance: 9 metros | Alvo: múltiplas Criaturas", e não "Alvo: Criaturas no alcance".
- Quando o efeito afeta apenas quem possui a Habilidade, o campo Alvo costuma ser omitido, pois a descrição já deixa isso claro. Ele só é escrito se ajudar no entendimento.
- Condições com valor concedidas a outras Criaturas são escritas com "recebe", como em "o alvo recebe Amedrontado 1", pois receber novamente uma Condição que o alvo já tem aumenta o valor dela (confira o Capítulo 1.7 - Condições e Descansos). Condições sem valor usam "fica", como em "o alvo fica Agarrado".
- Quando o efeito depende da distância até outra Criatura, e não de um alcance de uso, essa distância é um Requisito de Uso, como em "ter um aliado a até 18 metros de você".
- Quando o alcance for o Deslocamento, escreve-se apenas "Deslocamento", e não "igual ao seu Deslocamento". A definição está no Capítulo 5 - Habilidades.
- Quando o alcance for uma fórmula, ela é escrita no próprio campo com os símbolos "+" e "x", como em "2 x Deslocamento + 1,5 metro" ou "9 metros + Deslocamento", e não por extenso, como em "duas vezes o seu Deslocamento mais 1,5 metro". O resultado da fórmula deve ser sempre uma distância.
- A descrição geral é omitida quando não há regras que valham para todos os efeitos.
- O texto extra vem depois do último efeito, sem recuo, pois pertence à Habilidade inteira, e não a um efeito específico. Ele traz explicações ou regras que valem para todos os efeitos, mas que não se enquadram na descrição geral. É omitido quando não houver.
- Uma Habilidade com um único efeito também usa a lista, com um só item. Esse efeito tem o mesmo nome da Habilidade, a não ser que ele tenha um nome próprio.
- Efeitos com custos, alcances ou durações diferentes são itens separados da lista, cada um com os seus próprios campos entre parênteses.
- Uma Intensificação é uma modificação opcional de um efeito que não seja Passivo, paga com Mana adicional. Ela fica recuada dentro do efeito que modifica e tem um nome próprio, como "Aumentar Fogo", e não "Intensificação: Aumentar Fogo".
- Parágrafos adicionais que pertencem a um efeito ficam recuados dentro dele.
- Tabelas nunca ficam dentro de um item da lista, pois o Obsidian não as renderiza ali. Quando pertencem ao último efeito, vêm logo depois da lista. Caso contrário, ficam na descrição geral, e o efeito faz referência a elas.
- Salvaguardas (com os quatro graus de sucesso), tipos de dano, dados, Condições e demais detalhes vão na descrição de cada efeito.
- O título principal de cada arquivo é o próprio nome dele, exibido pelo Obsidian. Por isso, as seções começam em "##": o título de cada Habilidade é "##", e os níveis abaixo dele são "###" ou inferiores.
- O texto é escrito em segunda pessoa, e "você" é quem possui a Habilidade.
- Habilidades de Raça não têm os campos do cabeçalho, pois são gratuitas e não possuem requisitos de aquisição. Os efeitos delas podem ter Requisitos de Uso normalmente. Todas têm título "###" dentro de "## Habilidades de Raça".

## Tabela-índice de Arquétipo

Cada Arquétipo pode começar com uma tabela para consulta rápida. A tabela é opcional, mas, quando existir, deve ter sempre as cinco colunas a seguir, na mesma ordem, e todas elas são obrigatórias: Habilidade, Custo de Pontos de Habilidade, Requisitos de Atributos, Requisitos de Habilidades e Outros Requisitos. A coluna Outros Requisitos nunca é omitida, mesmo que nenhuma Habilidade do Arquétipo tenha esse tipo de requisito. Todas as Habilidades do Arquétipo devem aparecer na tabela. Ela segue os mesmos formatos do cabeçalho: os Atributos escritos por extenso, as Habilidades requeridas com o custo e, quando for o caso, o Arquétipo, e os Outros Requisitos escritos como no cabeçalho, separados por ponto e vírgula. Células sem requisitos recebem "-", e nenhuma célula fica vazia.

| Habilidade         | Custo de Pontos de Habilidade | Requisitos de Atributos | Requisitos de Habilidades                                | Outros Requisitos      |
| ------------------ | ----------------------------- | ----------------------- | -------------------------------------------------------- | ---------------------- |
| Nome da Habilidade | X                             | 3 de Arcano             | "Nome da Habilidade Requerida" de Custo X                | -                      |
| Nome da Habilidade | X                             | -                       | "Nome da Habilidade Requerida" de Custo X do Arquétipo Y | ser Perito em Erudição |