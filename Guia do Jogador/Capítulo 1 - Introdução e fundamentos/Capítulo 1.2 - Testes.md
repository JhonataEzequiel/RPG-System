## Testes

Um Teste é uma rolagem de dados que utiliza seus dados de Atributo para identificar a taxa de sucesso que você possui em uma determinada atividade. Um Teste pode usar um ou dois Atributos, a depender do contexto e das regras daquele Teste. Quando um Teste usar apenas um Atributo, você rolará o dado relacionado àquele Atributo duas vezes, e somará os resultados. Quando pedir por dois Atributos, você rolará o dado de cada Atributo separadamente, e somará o resultado.

## Classe de Dificuldade (CD)

A Classe de Dificuldade é um número que determina a dificuldade de um Teste. Quanto maior a CD, mais difícil é ser bem-sucedido no Teste. Para ser bem-sucedido no Teste, é necessário que o resultado da rolagem dos dados seja igual ou superior à CD do Teste. A CD mínima de um Teste é 1.

Ao falhar em um Teste, você obtém uma Falha. Ao ser bem-sucedido, você obtém um Sucesso.

### Resultados garantidos

Alguns efeitos garantem o resultado de um Teste. Um efeito que diga que você sempre falha em determinados Testes causa uma Falha, e um efeito que diga que você sempre é bem-sucedido causa um Sucesso.

Caso efeitos que garantam um Sucesso e efeitos que garantam uma Falha estejam ativos ao mesmo tempo em um Teste, eles se anulam, não importa quantos efeitos de cada lado estejam ativos, e você rola o Teste normalmente.

Caso você tenha que passar por um Teste em que ambos os dados de Atributo do Teste são negativos, você tem uma Falha automática.

### O valor e o tipo da CD

Toda CD possui duas informações, que são independentes entre si: o valor e o tipo. O valor é o número que você precisa alcançar na rolagem. O tipo diz para qual categoria de poder aquela tarefa foi pensada. Há cinco tipos de CD: Trivial, Desafiadora, Severa, Extrema e Lendária, sendo cada um mais difícil que o anterior. O tipo não muda o número que você precisa tirar. Ele identifica a categoria da tarefa, e é isso que determina se ela exige uma rolagem de quem a realiza.

### Os tipos de CD

Cada tipo é o padrão de uma faixa de Níveis. Dentro de cada tipo, o Mestre escolhe um valor entre os da faixa indicada: valores mais baixos para tarefas mais simples e valores mais altos para tarefas mais complicadas dentro daquele tipo.

|CD|Nível padrão|Faixa de valores|
|---|---|---|
|Trivial|1 a 4|5 a 10|
|Desafiadora|5 a 9|7 a 12|
|Severa|10 a 14|9 a 14|
|Extrema|15 a 19|11 a 16|
|Lendária|20|13 a 16|

### Sucesso automático por Nível

Conforme você avança de Nível, as tarefas que exigem esforço de você se tornam outras, mais difíceis. A partir de determinados Níveis, todos os Testes de certos tipos de CD se tornam um Sucesso automaticamente, independentemente do valor da CD.

|Nível|CDs que se tornam Sucesso automático|
|---|---|
|1|nenhuma|
|5|Triviais|
|10|Triviais e Desafiadoras|
|15|Triviais, Desafiadoras e Severas|
|20|Triviais, Desafiadoras, Severas e Extremas|

O que decide se você precisa rolar é o tipo da CD, nunca o valor. Uma CD Trivial de valor 10 é Sucesso automático para um personagem de Nível 5, mesmo que um personagem de Nível 4 tenha dificuldade em passar por ela.

A Falha automática de um Teste em que ambos os dados de Atributo são negativos só acontece em Testes que exigem rolagem no seu Nível. Se o Teste for Sucesso automático para você, você tem um Sucesso.

## Bênçãos e Maldições

Dependendo das circunstâncias de um Teste, o Mestre pode conceder-lhe uma Bênção ou uma Maldição. Alguns outros efeitos também podem conceder Bênçãos e Maldições, como os advindos de certas Magias ou Habilidades.

Ao receber uma Bênção, você rola 1d4 e adiciona o resultado ao total de um Teste. Uma Maldição é o oposto direto. Você rola 1d4 e subtrai o resultado do total. Uma Bênção e uma Maldição se anulam, ou seja, caso você receba ambas ao mesmo tempo, em um mesmo Teste, você não terá nenhuma das duas. Elas também se acumulam entre si. Receber 2 Maldições faz com que você role 2d4 e subtraia o resultado de ambas as rolagens do total do seu Teste, por exemplo, e o mesmo é válido para as Bênçãos, com a diferença de que você soma o resultado dos dados. Bênçãos não anulam uma Falha automática.

Exemplo: caso você receba 3 Bênçãos e 2 Maldições em um mesmo Teste ao mesmo tempo, você terá 1 Bênção.

### Testes difíceis no Nível baixo

Ao tentar passar por um Teste de dificuldade mais alta do que a adequada para o seu Nível, você acumulará Maldições. Para cada tipo de CD acima do padrão do seu Nível, você adiciona 1 Maldição ao Teste.