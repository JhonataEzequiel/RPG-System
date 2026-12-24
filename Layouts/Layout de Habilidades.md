Este documento define como toda Habilidade é escrita, tanto as adquiridas com Pontos de Habilidade quanto as Habilidades de Raça. A estrutura tem dois níveis: o cabeçalho, com os dados da Habilidade inteira, e os efeitos, cada um com os seus próprios dados. Toda Habilidade usa este mesmo layout, ainda que tenha apenas um efeito. A única exceção são as Habilidades de Raça, que não têm cabeçalho (confira "Regras de escrita"). Nenhum campo é obrigatório: cada campo só é escrito quando é necessário para o entendimento da Habilidade ou quando o autor quiser deixá-lo explícito. A única parte fixa é o tipo do efeito (Ativa ou Passiva), que sempre abre os parênteses.

## Layout

O bloco a seguir mostra todos os campos possíveis. Na prática, cada Habilidade usa apenas os que precisa.

```
## Nome da Habilidade

**Custo de Pontos de Habilidade**: X | **Requisitos de Atributos**: Y | **Requisitos de Habilidades**: Z | **Outros Requisitos**: W

Descrição geral: regras que valem para todos os efeitos da Habilidade.

- **Nome do Efeito 1** (Ativa | Tipo de Ação | Custo de Vigor: X | Custo de Mana: Y | Alcance: Z | Alvo: W | Área: A | Ponto de Origem: O | Duração: V | Limite de Usos: U | Requisitos de Uso: R): descrição do efeito, incluindo a Salvaguarda ou o Teste, se houver.
  - **Falha Crítica**: o que acontece.
  - **Falha**: o que acontece.
  - **Sucesso**: o que acontece.
  - **Sucesso Crítico**: o que acontece.
  - **Nome da Intensificação** (Custo de Mana adicional: Y): descrição da intensificação.
- **Nome do Efeito 2** (Ativa | Ação de Movimento | Custo de Vigor: X | Alcance: Z): descrição do efeito.
- **Nome do Efeito 3** (Ativa | Reação | Gatilho: T | Custo de Vigor: X | Alcance: Z | Alvo: W): descrição do efeito.
- **Nome do Efeito 4** (Ativa | Ação Livre | Alcance: Z | Alvo: W | Duração: V): descrição do efeito.
- **Nome do Efeito 5** (Passiva | Alvo: W | Duração: V | Requisitos de Uso: R): descrição do efeito.

Texto extra: explicações ou regras que valem para todos os efeitos da Habilidade, mas não se enquadram na descrição geral.
```

## Cabeçalho

O cabeçalho reúne apenas o que vale para a Habilidade inteira. Os requisitos do cabeçalho são os de aquisição: valem apenas no momento em que a Habilidade é adquirida. Os requisitos para usar um efeito são outra coisa e ficam no próprio efeito, no campo Requisitos de Uso.

| Campo                         | Preenchimento                                                                                                                                                                                                                                                                                                                                                                                           |
| ----------------------------- | ------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| Custo de Pontos de Habilidade | De 1 a 3.                                                                                                                                                                                                                                                                                                                                                                                               |
| Requisitos de Atributos       | O nome de cada Atributo exigido e o valor mínimo, como em "3 de Inteligência, Instinto ou Presença". Os Atributos são sempre escritos por extenso, sem siglas. Omitido se não houver Requisitos de Atributos.                                                                                                                                                                                           |
| Requisitos de Habilidades     | Cada Habilidade que precisa ser adquirida antes, com o nome entre aspas e o custo dela, como em "Nome da Habilidade Requerida" de Custo X. Quando a Habilidade requerida pertence a outro Arquétipo, o Arquétipo também é indicado, como em "Nome da Habilidade Requerida" de Custo X do Arquétipo Y. Havendo mais de uma, são separadas por vírgulas. Omitido se não houver Requisitos de Habilidades. |
| Outros Requisitos             | Todo requisito de aquisição que não seja de Atributos nem de Habilidades, como um Nível mínimo, ter um item ou não ter adquirido determinada Habilidade. Cada requisito é escrito no infinitivo, como em "estar no Nível 5". Havendo mais de um, são separados por ponto e vírgula. Omitido se não houver Outros Requisitos.                                                                            |

## Outros Requisitos

Este campo é sempre o último do cabeçalho e reúne os requisitos de aquisição que não aparecem na maioria das Habilidades. Assim como os demais requisitos do cabeçalho, eles só são cobrados no momento da aquisição. Por exemplo:

```
## Memória Perfeita

**Custo de Pontos de Habilidade**: 1 | **Outros Requisitos**: estar no Nível 5
```

```
## Arte Nobre

**Custo de Pontos de Habilidade**: 1 | **Requisitos de Atributos**: 10 de Força, Destreza, Inteligência, Instinto, Presença ou Sorte | **Outros Requisitos**: estar no Nível 14; não ter outro Atributo com valor 10
```

Não confunda com os Requisitos de Uso. Um item que você só precisa ter no momento de adquirir a Habilidade, como um Grimório, vai em Outros Requisitos. Um item que você precisa ter para que o efeito funcione vai em Requisitos de Uso, no próprio efeito.

## Efeitos

Cada efeito é um item da lista, com os seus próprios campos entre parênteses. Os campos são sempre escritos na ordem da tabela.

|Campo|Aplica-se a|Preenchimento|
|---|---|---|
|Tipo (Ativa ou Passiva)|Todo efeito|Sempre o primeiro item. A Ativa é usada por você, é uma Ação e, em geral, custa Vigor. A Passiva não é usada, não é uma Ação e não custa nada.|
|Tipo de Ação|Ativa|O segundo item de um efeito Ativo, quando escrito. Um ou mais tipos de Ação: Reação, Ação Livre ou Ação de Movimento. Havendo mais de um, são separados por vírgula, com Reação ou Ação Livre sempre primeiro. Quando omitido em um efeito Ativo, ele é uma Ação sem tipo específico. Efeitos Passivos não têm tipo de Ação.|
|Gatilho|Reação|A situação que permite usar a Reação, escrita no infinitivo, como em "ser atingido por um Ataque".|
|Custo de Vigor|Ativa, exceto Ação Livre|A quantidade de Vigor. Omitido quando o efeito não custa Vigor.|
|Custo de Mana|Ativa|A quantidade de PMs. Omitido quando o efeito não custa Mana.|
|Alcance|Todo efeito|Apenas a distância até a qual o efeito pode ser usado: Adjacente, uma distância em metros, Deslocamento, uma fórmula que resulte em uma distância ou Ilimitado. Em efeitos com uma Área centrada em um ponto, é a distância até esse ponto. Omitido quando o alcance não é relevante, como em efeitos que afetam apenas você.|
|Alvo|Todo efeito|Apenas quem ou o que é afetado: você, uma Criatura, até 3 Criaturas, um Objeto etc. Pode trazer a Propagação, como em "uma Criatura, Propagação 1". Não indica distância e não é usado em efeitos com Área, pois a Área já define o que é afetado. Costuma ser omitido quando a descrição já deixa claro quem é afetado, como nos efeitos que afetam apenas você. Só é escrito se ajudar no entendimento.|
|Área|Efeito com área|A forma e o tamanho da área de efeito, escritos como no Capítulo 1.11 – Posicionamento: Linha C x L, Linha Livre C x L, Cone C, Cubo L, Cilindro R x A, Círculo R ou Esfera R, sempre com as medidas em metros. Um efeito usa Alvo ou Área, e não os dois. Quem a área afeta e as restrições a isso ficam na descrição do efeito. Omitida se o efeito não tiver área.|
|Ponto de Origem|Efeito com Linha Livre ou Cone|Onde a área começa, quando não for você, como em "qualquer local no alcance". Omitido quando a área parte de você e nas áreas com centro em um ponto dentro do alcance (Cubo, Cilindro, Círculo e Esfera), em que o ponto já é escolhido dentro do alcance.|
|Duração|Todo efeito|Instantânea, uma quantidade de Rodadas, um Encontro, uma quantidade de horas ou de dias etc. Omitida quando o efeito é Instantâneo ou quando a duração já está explicada na descrição.|
|Limite de Usos|Todo efeito|Quantas vezes o efeito pode ser usado e o período que o recarrega, como uma vez por Turno, por Rodada, por Encontro, por Tratamento ou por Descanso, ou duas vezes por Descanso. Em um efeito Passivo, que não é usado, o limite se refere a quantas vezes ele pode ter efeito. Omitido se não houver limite.|
|Requisitos de Uso|Todo efeito|As condições que precisam estar cumpridas para usar o efeito ou, se ele for Passivo, para que ele tenha efeito: itens, estado do personagem ou circunstância. Escrito no infinitivo, como em "estar com uma Arma que cause Dano Perfurante equipada". Quando o requisito for uma Arma com um Traço, segue o formato descrito em "Armas com Traço". Havendo mais de uma condição, são separadas por ponto e vírgula. Omitido se não houver.|
|Custo de Mana adicional|Intensificação|A quantidade de PMs pagos além do custo do efeito que a Intensificação modifica. É o único campo de uma Intensificação.|

## Tipo de Ação

O tipo de Ação diz como o efeito se encaixa nas regras do jogo, pois outras regras podem se referir a um tipo inteiro de Ação. Por exemplo:

```
- **Investida** (Ativa | Ação de Movimento | Custo de Vigor: 3 | Alcance: Deslocamento | Alvo: uma Criatura): descrição do efeito.
- **Contragolpe** (Ativa | Reação | Gatilho: ser atingido por um Ataque Corpo a Corpo | Custo de Vigor: 2 | Alcance: Adjacente | Alvo: uma Criatura): descrição do efeito.
- **Palavra Rápida** (Ativa | Ação Livre | Alcance: 9 metros | Alvo: um aliado): descrição do efeito.
```

Um efeito Ativo com dois tipos de Ação conta como os dois para todos os efeitos. O custo de Vigor do efeito é o único pago, e não o das Ações básicas de cada tipo.

## Alvo e Área

O campo Alvo vale para efeitos com alvo único ou múltiplos alvos, e o campo Área vale para efeitos que afetam uma região. Um efeito usa um ou outro. As notações seguem o Capítulo 1.11 – Posicionamento. Por exemplo:

```
- **Míssil Arcano** (Ativa | Custo de Mana: 1 | Alcance: 18 metros | Alvo: até 3 Criaturas): descrição do efeito.
- **Corrente de Raios** (Ativa | Custo de Mana: 3 | Alcance: 18 metros | Alvo: uma Criatura, Propagação 2): descrição do efeito.
- **Bola de Fogo** (Ativa | Custo de Mana: 5 | Alcance: 18 metros | Área: Esfera 3): descrição do efeito.
- **Sopro Gélido** (Ativa | Custo de Vigor: 2 | Área: Cone 9): descrição do efeito.
- **Glifo Flamejante** (Ativa | Custo de Mana: 3 | Alcance: 9 metros | Área: Cone 6 | Ponto de Origem: qualquer local no alcance): descrição do efeito.
```

## Requisitos de Uso

O Requisito de Uso pertence ao efeito, e não à Habilidade. Uma Habilidade com dois efeitos pode ter um Requisito de Uso em apenas um deles, ou um diferente em cada. Por exemplo:

```
## Linha de Frente

**Custo de Pontos de Habilidade**: 1 | **Requisitos de Atributos**: 2 de Força e 1 de Instinto

- **Linha de Frente** (Ativa | Custo de Vigor: 1 | Requisitos de Uso: ter um aliado a até 18 metros de você; estar usando uma Armadura com Peso superior a 6): descrição do efeito.
- **Desativar Linha de Frente** (Ativa | Custo de Vigor: 1): descrição do efeito.
```

Itens, equipamentos, estados do personagem e circunstâncias exigidos para usar um efeito sempre vão em Requisitos de Uso, e nunca no cabeçalho nem na descrição geral.

## Salvaguardas

Todo efeito que causa uma Salvaguarda descreve o que acontece em cada um dos quatro resultados possíveis: Falha Crítica, Falha, Sucesso e Sucesso Crítico. Os quatro são sempre descritos, e nenhum deles é omitido.

- Os resultados ficam em itens recuados dentro do efeito, logo depois da descrição e antes das Intensificações, sempre na ordem Falha Crítica, Falha, Sucesso e Sucesso Crítico.
- Cada item tem o nome do resultado em negrito, sem parênteses, seguido de dois-pontos e da descrição do que acontece.
- A descrição do efeito diz qual é a Salvaguarda, escrita como "Salvaguarda de Reflexos", "Salvaguarda de Fortitude" ou "Salvaguarda de Vontade", sem a CD.
- Um resultado sem consequência escreve "nada acontece". Um resultado igual a outro pode ser escrito como "igual à Falha" ou "igual ao Sucesso", por exemplo, mas nunca é omitido.
- Quando um mesmo efeito causa mais de uma Salvaguarda, cada uma abre um item recuado com o nome dela em negrito, e os quatro resultados ficam recuados abaixo dele.
- Quando a Salvaguarda pode ser refeita durante o efeito, os resultados da repetição são descritos no mesmo formato.

Exemplo:

```
- **Grito Aterrador** (Ativa | Custo de Vigor: 2 | Alcance: 9 metros | Alvo: uma Criatura | Duração: 1 Rodada): o alvo faz uma Salvaguarda de Vontade.
  - **Falha Crítica**: o alvo recebe Amedrontado 3.
  - **Falha**: o alvo recebe Amedrontado 2.
  - **Sucesso**: nada acontece.
  - **Sucesso Crítico**: nada acontece, e o alvo tem 1 Bênção em Salvaguardas contra esta Habilidade até o fim do Encontro.
```

## Testes

Todo efeito que exige um Teste, como um Teste de Arte, também descreve o que acontece nos quatro resultados, no mesmo formato e na mesma ordem das Salvaguardas. A descrição do efeito diz qual é o Teste e, quando não forem os padrões, os Atributos e a CD dele. Um resultado sem consequência escreve "nada acontece", e nenhum dos quatro é omitido. A exceção são os Testes de Ataque: a Falha e a Falha Crítica seguem o padrão descrito no Capítulo 1.10 – Combate (seção "Testes de Ataque e Evasão") e só são escritas quando o efeito foge dele. O Sucesso e o Sucesso Crítico são sempre escritos.

Exemplo (o efeito é fictício e serve apenas para ilustrar o formato):

```
- **Arrombar Fechadura** (Ativa | Custo de Vigor: 1 | Alvo: um Objeto): você faz um Teste de Furtividade (CD 9).
  - **Falha Crítica**: a fechadura emperra e não pode mais ser aberta por esse meio.
  - **Falha**: nada acontece.
  - **Sucesso**: a fechadura se abre.
  - **Sucesso Crítico**: a fechadura se abre sem fazer barulho.
```

## Armas com Traço

Quando um efeito depende de uma Arma com um Traço específico, o Requisito de Uso é escrito no formato "uma Arma com o Traço X", sem acrescentar "equipada", "empunhada" ou "usada". Esse formato já subentende duas condições: a Arma precisa estar equipada, e ela precisa ser usada na atividade do efeito. Não basta empunhá-la: ela deve fazer parte do Ataque ou da ação. Aqui, "ação" se refere a qualquer atividade.

- Um Traço: "Requisitos de Uso: uma Arma com o Traço Haste".
- Mais de um Traço exigido ao mesmo tempo: "Requisitos de Uso: uma Arma com os Traços Leve e Ágil". A mesma Arma precisa ter todos eles.
- Traços alternativos: "Requisitos de Uso: uma Arma com o Traço Lâmina ou Haste". A Arma precisa ter pelo menos um deles.
- Combinado com outra condição: "Requisitos de Uso: uma Arma com o Traço Pesada; estar com as 2 mãos na Arma".

Exemplo de um efeito Ativo, que só funciona se o Ataque for feito com uma Arma com o Traço Haste:

```
- **Guarda Longa** (Ativa | Custo de Vigor: 2 | Alvo: uma Criatura | Requisitos de Uso: uma Arma com o Traço Haste): descrição do efeito.
```

Se o personagem empunhar uma Arma com o Traço Haste em uma mão e uma Adaga na outra, e fizer o Ataque com a Adaga, o efeito não vale. Para efeitos Passivos que não estejam ligados a uma atividade, basta ter a Arma equipada.

## Regras de escrita

- Todos os campos são opcionais e só são escritos quando necessários para o entendimento do efeito ou quando o autor quiser. Um campo omitido não impõe custo, limite nem requisito.
- Um efeito Ativo sem tipo de Ação escrito é uma Ação sem tipo específico. Efeitos Passivos não têm tipo de Ação.
- Requisitos de Uso que exigem uma Arma com Traço são escritos como "uma Arma com o Traço X" (confira a seção "Armas com Traço").
- Quando mais de um efeito da mesma Habilidade tem o mesmo Requisito de Uso, ele é repetido em cada um deles. Efeitos sem o requisito não o recebem.
- Requisitos de aquisição que não sejam de Atributos nem de Habilidades, como um Nível mínimo, ficam no campo Outros Requisitos do cabeçalho, e não na descrição geral.
- Alcance e Alvo são campos separados. O Alcance traz apenas a distância, e o Alvo traz apenas quem ou o que é afetado, sem mencionar o alcance. Por exemplo, "Alcance: 9 metros | Alvo: até 3 Criaturas", e não "Alvo: Criaturas no alcance".
- Efeitos com área usam o campo Área no lugar do campo Alvo. A Área traz apenas a forma e o tamanho, e o Alcance traz a distância até o ponto de origem, quando houver. Por exemplo, "Alcance: 18 metros | Área: Esfera 3", e não "Alvo: Esfera de 3 metros no alcance".
- O campo Ponto de Origem só é usado em efeitos com Linha Livre ou Cone, para indicar que a área não parte de você. A Linha parte sempre de você, e as demais áreas têm o centro em um ponto dentro do alcance.
- Quando o efeito afeta apenas quem possui a Habilidade, o campo Alvo costuma ser omitido, pois a descrição já deixa isso claro. Ele só é escrito se ajudar no entendimento.
- Condições com valor concedidas a outras Criaturas são escritas com "recebe", como em "o alvo recebe Amedrontado 1", pois receber novamente uma Condição que o alvo já tem aumenta o valor dela. Condições sem valor usam "fica", como em "o alvo fica Agarrado".
- Quando o efeito depende da distância até outra Criatura, e não de um alcance de uso, essa distância é um Requisito de Uso, como em "ter um aliado a até 18 metros de você".
- Quando o alcance for o Deslocamento, escreve-se apenas "Deslocamento", e não "igual ao seu Deslocamento".
- Quando o alcance for uma fórmula, ela é escrita no próprio campo com os símbolos "+" e "x", como em "2 x Deslocamento + 1,5 metro" ou "9 metros + Deslocamento", e não por extenso, como em "duas vezes o seu Deslocamento mais 1,5 metro". O resultado da fórmula deve ser sempre uma distância.
- A descrição geral é omitida quando não há regras que valham para todos os efeitos.
- O texto extra vem depois do último efeito, sem recuo, pois pertence à Habilidade inteira, e não a um efeito específico. Ele traz explicações ou regras que valem para todos os efeitos, mas que não se enquadram na descrição geral. É omitido quando não houver.
- Uma Habilidade com um único efeito também usa a lista, com um só item. Esse efeito tem o mesmo nome da Habilidade, a não ser que ele tenha um nome próprio.
- Efeitos com custos, alcances ou durações diferentes são itens separados da lista, cada um com os seus próprios campos entre parênteses.
- Uma Intensificação é uma modificação opcional de um efeito que não seja Passivo, paga com Mana adicional. Ela fica recuada dentro do efeito que modifica e tem um nome próprio, como "Aumentar Fogo", e não "Intensificação: Aumentar Fogo".
- Parágrafos adicionais que pertencem a um efeito ficam recuados dentro dele.
- Tabelas nunca ficam dentro de um item da lista, pois o Obsidian não as renderiza ali. Quando pertencem ao último efeito, vêm logo depois da lista. Caso contrário, ficam na descrição geral, e o efeito faz referência a elas.
- Salvaguardas e Testes (com os quatro graus de resultado), tipos de dano, dados, Condições e demais detalhes vão na descrição de cada efeito.
- Todo efeito com Salvaguarda ou Teste descreve os quatro resultados: Falha Crítica, Falha, Sucesso e Sucesso Crítico (confira as seções "Salvaguardas" e "Testes"). Os Testes de Ataque são a exceção (confira a seção "Testes").
- O título principal de cada arquivo é o próprio nome dele, exibido pelo Obsidian. Por isso, as seções começam em "##": o título de cada Habilidade é "##", e os níveis abaixo dele são "###" ou inferiores.
- O texto é escrito em segunda pessoa, e "você" é quem possui a Habilidade.
- Habilidades de Raça não têm os campos do cabeçalho, pois são gratuitas e não possuem requisitos de aquisição. Os efeitos delas podem ter Requisitos de Uso normalmente. Todas têm título "###" dentro de "## Habilidades de Raça". Quando um mesmo arquivo reúne mais de uma Raça, cada Raça tem um título "##", com "### Habilidades de Raça" logo abaixo, e as Habilidades de cada Raça ficam em "####".

## Tabela-índice de Arquétipo

Cada Arquétipo pode começar com uma tabela para consulta rápida. A tabela é opcional, mas, quando existir, deve ter sempre as cinco colunas a seguir, na mesma ordem, e todas elas são obrigatórias: Habilidade, Custo de Pontos de Habilidade, Requisitos de Atributos, Requisitos de Habilidades e Outros Requisitos. A coluna Outros Requisitos nunca é omitida, mesmo que nenhuma Habilidade do Arquétipo tenha esse tipo de requisito. Todas as Habilidades do Arquétipo devem aparecer na tabela. Ela segue os mesmos formatos do cabeçalho: os Atributos escritos por extenso, as Habilidades requeridas com o custo e, quando for o caso, o Arquétipo, e os Outros Requisitos escritos como no cabeçalho, separados por ponto e vírgula. Células sem requisitos recebem "–", e nenhuma célula fica vazia.

|Habilidade|Custo de Pontos de Habilidade|Requisitos de Atributos|Requisitos de Habilidades|Outros Requisitos|
|---|---|---|---|---|
|Nome da Habilidade|X|3 de Inteligência|"Nome da Habilidade Requerida" de Custo X|–|
|Nome da Habilidade|X|–|"Nome da Habilidade Requerida" de Custo X do Arquétipo Y|estar no Nível 5|