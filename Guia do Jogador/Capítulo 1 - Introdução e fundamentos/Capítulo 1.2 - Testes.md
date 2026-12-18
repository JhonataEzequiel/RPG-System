## Testes

Um Teste é uma rolagem de dados que utiliza seus dados de Atributo para identificar a taxa de sucesso que você possui em uma determinada Atividade. Um Teste pode usar um ou dois Atributos, a depender do contexto e das regras daquele Teste. Quando um Teste usar apenas um Atributo, você rolará o dado relacionado àquele Atributo duas vezes e somará os resultados. Quando o Teste exigir dois Atributos, você rolará o dado de cada um separadamente e somará os resultados.

## Classe de Dificuldade (CD)

A Classe de Dificuldade é um número que determina a dificuldade de um Teste. Quanto maior a CD, mais difícil é ser bem-sucedido no Teste. Para ser bem-sucedido no Teste, é necessário que o resultado da rolagem dos dados seja igual ou superior à CD do Teste. A CD mínima de um Teste é 1.

Ao falhar em um Teste, você obtém uma Falha. Ao ser bem-sucedido, você obtém um Sucesso.

### Resultados garantidos

Alguns efeitos garantem o resultado de um Teste. Um efeito que diga que você sempre falha em determinados Testes causa uma Falha, e um efeito que diga que você sempre é bem-sucedido causa um Sucesso.

Caso efeitos que garantam um Sucesso e efeitos que garantam uma Falha estejam ativos em um mesmo Teste, eles se anulam, não importa quantos efeitos de cada lado estejam ativos, e você rola o Teste normalmente.

### O valor e o tipo da CD

Toda CD possui duas informações, que são independentes entre si: o valor e o tipo. O valor é o número que você precisa alcançar na rolagem. O tipo diz para qual categoria de poder aquela tarefa foi pensada. Há cinco tipos de CD: Trivial, Desafiadora, Severa, Extrema e Lendária, sendo cada um mais difícil que o anterior. O tipo não muda o número que você precisa tirar. Ele identifica a categoria da tarefa, e é isso que determina se ela exige uma rolagem de quem a realiza.

### Os tipos de CD

Cada tipo é o padrão de uma faixa de Níveis. Dentro de cada tipo, o Mestre escolhe um valor entre os da faixa indicada: valores mais baixos para tarefas mais simples e valores mais altos para tarefas mais complicadas dentro daquele tipo. Ele pode escolher valores de fora das faixas adequadas, se julgar necessário para uma tarefa particularmente fácil ou particularmente difícil.

|CD|Nível padrão|Faixa de valores|
|---|---|---|
|Trivial|1 a 4|5 a 10|
|Desafiadora|5 a 9|7 a 12|
|Severa|10 a 14|9 a 14|
|Extrema|15 a 19|11 a 16|
|Lendária|20|13 a 16|

Alguns Testes não possuem um tipo de CD. Nesses casos, o Teste deve ser feito independentemente do seu Nível. Caso o Teste não tenha o tipo especificado de maneira explícita, ele é considerado um Teste com CD sem tipo determinado.

### Sucesso automático por Nível

Conforme você avança de Nível, as tarefas que exigem esforço de você passam a ser outras, mais difíceis, e as antigas deixam de exigir rolagem. A partir de determinados Níveis, todos os Testes de certos tipos de CD passam a ser um Sucesso automático, independentemente do valor da CD.

|Nível|CDs com Sucesso automático|
|---|---|
|1|nenhuma|
|5|Triviais|
|10|Triviais e Desafiadoras|
|15|Triviais, Desafiadoras e Severas|
|20|Triviais, Desafiadoras, Severas e Extremas|

O que decide se você precisa rolar é o tipo da CD, nunca o valor. Uma CD Trivial de valor 10 é um Sucesso automático para um personagem de Nível 5, mesmo que um personagem de Nível 4 possa ter dificuldade em passar por ela.

## Bênçãos e Maldições

Dependendo das circunstâncias de um Teste, o Mestre pode conceder-lhe uma Bênção ou uma Maldição. Alguns outros efeitos também podem conceder Bênçãos e Maldições, como os advindos de certas Magias ou Habilidades.

Ao receber uma Bênção, você rola 1d4 e adiciona o resultado ao total de um Teste. Uma Maldição é o oposto direto: você rola 1d4 e subtrai o resultado do total. Uma Bênção e uma Maldição se anulam, ou seja, caso você receba ambas em um mesmo Teste, nenhuma das duas vale. Elas também se acumulam. Receber 2 Maldições faz com que você role 2d4 e subtraia o resultado de ambas as rolagens do total do seu Teste, por exemplo, e o mesmo vale para as Bênçãos, com a diferença de que você soma os resultados dos dados. Bênçãos não anulam uma Falha automática.

Exemplo: caso você receba 3 Bênçãos e 2 Maldições em um mesmo Teste, você terá 1 Bênção.

## Testes difíceis em Níveis baixos

Ao tentar passar por um Teste de dificuldade mais alta do que a adequada para o seu Nível, você recebe Maldições. Para cada tipo de CD acima do padrão do seu Nível, você adiciona 1 Maldição ao Teste.

## Impacto dos Atributos com valor negativo

Um Atributo com valor negativo concede Maldições em Testes que usem aquele Atributo. Para cada valor negativo ímpar no seu Atributo, você recebe 1 Maldição. Isso significa que o primeiro ponto negativo já concede 1 Maldição, e cada 2 pontos negativos seguintes concedem mais 1. Por exemplo, se o valor do seu Atributo for -3, você recebe 2 Maldições: uma para o -1 e outra para o -3.

Em outras palavras, a quantidade de Maldições é metade do valor do Atributo, sem o sinal de menos, arredondada para cima. A tabela a seguir resume essa relação:

|Valor do Atributo|Maldições|
|---|---|
|-1 ou -2|1|
|-3 ou -4|2|
|-5 ou -6|3|
|-7 ou -8|4|
|-9 ou -10|5|

Efeitos temporários podem levar um Atributo abaixo de -10. Nesse caso, a mesma proporção continua valendo: 1 Maldição a cada 2 pontos negativos.

Quando um Teste usar dois Atributos e ambos forem negativos, as Maldições de cada um se acumulam, assim como as Maldições de outras fontes.

## Impacto dos Atributos com valor acima de 10

Caso um Atributo seu ultrapasse o valor 10, você recebe 1 Bênção para cada valor ímpar acima de 10, espelhando a regra dos valores negativos.

|Valor do Atributo|Bênçãos|
|---|---|
|11 ou 12|1|
|13 ou 14|2|
|15 ou 16|3|
|17 ou 18|4|
|19 ou 20|5|

Quando um Teste usar dois Atributos e ambos ultrapassarem o valor 10, as Bênçãos de cada um também se acumulam, assim como as Bênçãos de outras fontes.

## Salvaguardas

Salvaguardas são Testes feitos com o intuito de resistir ou evitar um efeito, seja total ou parcialmente. Há três tipos de Salvaguarda: Reflexos, Fortitude e Vontade. Cada tipo usa Atributos diferentes: Reflexos usa apenas um, enquanto Fortitude e Vontade usam dois, indicados a seguir:

- **Reflexos**: usa Destreza como Atributo da Salvaguarda.
- **Fortitude**: usa Força e Constituição como Atributos da Salvaguarda.
- **Vontade**: usa Sabedoria e o maior valor entre Arcano, Vínculo e Carisma como Atributos da Salvaguarda.

### Salvaguardas impostas por você

Certos efeitos permitem que você force uma Criatura a passar por uma Salvaguarda de um dos três tipos. Nesse caso, a descrição do efeito indica qual é o tipo de Salvaguarda. Habilidades, Magias e outros efeitos comumente possuem Requisitos de Atributo que devem ser cumpridos para que possam ser utilizados. A CD da Salvaguarda é 4 mais o valor de um dos Atributos presentes nos Requisitos, à sua escolha. Caso um efeito não possua Requisitos de Atributo, você pode escolher qualquer um dos sete Atributos para calcular a CD.

**CD = 4 + valor do Atributo escolhido**