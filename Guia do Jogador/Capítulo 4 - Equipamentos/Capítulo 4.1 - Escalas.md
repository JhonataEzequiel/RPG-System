Armas e Armaduras possuem Escalas. Uma Escala transforma um dos seus Atributos em bônus: quanto maior o Atributo e melhor a letra da Escala, maior o bônus que o item concede a você. Assim, uma Espada Longa com Escala em Força fica mais forte conforme você aumenta a sua Força.

Nas Armas, o bônus é adicionado ao dano dos seus Ataques. Nas Armaduras, ele é adicionado à sua Postura Máxima. Os bônus são sempre inteiros, fixos e não cumulativos: vale apenas o bônus correspondente ao Atributo e à letra atuais da Escala, e, quando um dos dois mudar, o bônus anterior é substituído pelo novo, sem somar os dois.

Você não precisa aprender como o cálculo funciona para utilizar as Escalas. Basta consultar as tabelas no fim deste subcapítulo: encontre a linha da letra da Escala e a coluna do valor do seu Atributo (ou a coluna do par imediatamente inferior, caso o valor seja ímpar) e adicione ao item o bônus que estiver na interseção. O restante do subcapítulo explica de onde vêm esses números, para quem quiser compreender a matemática por trás deles.

O cálculo é o mesmo para Armas e Armaduras e tem dois passos:

1. você converte o seu Atributo e a letra da Escala em Degraus de Escala; e
2. você multiplica os Degraus por um valor que depende do item.

## Como é uma Escala

Toda Escala tem duas informações:

- **Atributo**: o Atributo ao qual ela está ligada. Pode ser qualquer um dos sete Atributos, a depender do item.
- **Letra**: E, D, C, B, A ou S, em ordem crescente. Uma Escala S é superior a uma Escala A, que é superior a uma B, e assim por diante.

Um mesmo item pode ter até duas Escalas, mas não pode ter duas Escalas ligadas ao mesmo Atributo. Os bônus só valem enquanto você estiver com o item equipado e atender aos Requisitos dele.

## Passo 1 – Calculando os Degraus de Escala

Os Degraus de Escala são a soma de duas partes:

- **Degraus do Atributo**: metade do valor do Atributo, arredondada para baixo.
- **Degraus da letra**: E = 0, D = 1, C = 2, B = 3, A = 4 e S = 5.

**Degraus de Escala = (Atributo ÷ 2) + Degraus da letra**

Com um Atributo inferior a 2 (mesmo negativo), você possui 0 Degraus, independentemente da letra. Isso significa que uma Escala S não oferece bônus algum se o Atributo ligado a ela estiver abaixo de 2.

Exemplo: você possui 7 de Força e utiliza um item com Escala C em Força.

- Força 7 concede 3 Degraus (7 ÷ 2 = 3,5, arredondado para 3).
- Escala C concede 2 Degraus.
- Você possui 5 Degraus de Escala no total.

Se preferir consultar uma tabela, o total de Degraus para cada combinação de letra e Atributo é o seguinte. Para Atributos ímpares, use a coluna do par imediatamente inferior. Para Atributos acima de 20, use a fórmula.

|Escala|Atr. 2|Atr. 4|Atr. 6|Atr. 8|Atr. 10|Atr. 12|Atr. 14|Atr. 16|Atr. 18|Atr. 20|
|---|--:|--:|--:|--:|--:|--:|--:|--:|--:|--:|
|E|1|2|3|4|5|6|7|8|9|10|
|D|2|3|4|5|6|7|8|9|10|11|
|C|3|4|5|6|7|8|9|10|11|12|
|B|4|5|6|7|8|9|10|11|12|13|
|A|5|6|7|8|9|10|11|12|13|14|
|S|6|7|8|9|10|11|12|13|14|15|

### Itens com duas Escalas

Quando um item possui duas Escalas, calcule os Degraus de cada uma separadamente e some os dois totais.

Exemplo: um item possui Escala B em Força e Escala D em Destreza. Você tem 7 de Força e 4 de Destreza.

- Escala em Força: 3 Degraus do Atributo + 3 da letra = 6 Degraus.
- Escala em Destreza: 2 Degraus do Atributo + 1 da letra = 3 Degraus.
- Total: 9 Degraus de Escala.

### Atributos acima de 10

As Escalas não possuem limite máximo de Atributo. Acima de 10, você continua recebendo 1 Degrau do Atributo a cada 2 pontos. Assim, um Atributo 11 concede a mesma quantidade de Degraus que um Atributo 10, enquanto um Atributo 12 concede 1 Degrau a mais.

Valores acima de 10 são possíveis por meio de certas Habilidades, ao empunhar uma Arma em duas mãos (o que dobra a sua Força) ou pela regra opcional de evoluir além do Nível 20, disponível no Capítulo 2.1 - Evoluindo de Nível e predefinições.

## Passo 2 – Convertendo os Degraus em bônus

Com os Degraus em mãos, basta multiplicá-los pelo valor do item:

|Item|Bônus por Degrau|
|---|---|
|Arma Leve|2 de dano adicional|
|Arma Média|4 de dano adicional|
|Arma Pesada|7 de dano adicional|
|Armadura|5 de Postura Máxima adicional|

**Bônus da Escala = Degraus de Escala × bônus por Degrau**

Nas Armas, o valor depende do Traço de Classe. Nas Armaduras, o valor é sempre o mesmo, pois elas não possuem Traços de Classe.

Retomando o exemplo de 5 Degraus de Escala (Força 7 com Escala C):

- em uma Arma Leve, o bônus é 5 × 2 = 10 de dano adicional;
- em uma Arma Média, o bônus é 5 × 4 = 20 de dano adicional;
- em uma Arma Pesada, o bônus é 5 × 7 = 35 de dano adicional; e
- em uma Armadura, o bônus é 5 × 5 = 25 de Postura Máxima adicional.

No exemplo do item com duas Escalas, que totalizou 9 Degraus:

- em uma Arma Leve, o bônus é 9 × 2 = 18 de dano adicional;
- em uma Arma Média, o bônus é 9 × 4 = 36 de dano adicional;
- em uma Arma Pesada, o bônus é 9 × 7 = 63 de dano adicional; e
- em uma Armadura, o bônus é 9 × 5 = 45 de Postura Máxima adicional.

Uma dica é anotar na ficha o bônus já calculado ao lado do item e atualizá-lo apenas quando o seu Atributo ou a letra da Escala mudarem.

## Melhorando uma Escala

A letra de uma Escala sobe por meio do Aprimoramento do item, explicado no Capítulo 4.7 - Aprimoramento e Infusões. Cada letra avançada concede 1 Degrau adicional, desde que o Atributo ligado à Escala seja 2 ou superior.

## Tabelas de consulta

As tabelas a seguir mostram o bônus de uma Escala para cada Armas e Armaduras, já calculado. Para consultá-las, siga estes passos:

1. escolha a tabela do seu item;
2. encontre a linha da letra da Escala e a coluna do valor do Atributo ligado a ela. Para Atributos ímpares, use a coluna do par imediatamente inferior. Por exemplo, para um Atributo 7, consulte a coluna Atr. 6;
3. o número na interseção é o bônus da Escala. Nas Armas, ele é dano adicional, e, nas Armaduras, é Postura Máxima adicional; e
4. se o item possuir duas Escalas, consulte a tabela para cada uma e some os dois bônus.

Atributos inferiores a 2 não concedem bônus. As tabelas apresentam valores até 20 de Atributo. É extremamente raro uma Campanha chegar a esse ponto, mas, caso aconteça, utilize o cálculo explicado nos passos anteriores.

Exemplo: você possui 7 de Força e utiliza um item com Escala C em Força. Na coluna Atr. 6 e na linha C, o bônus é 10 em uma Arma Leve, 20 em uma Arma Média, 35 em uma Arma Pesada e 25 em uma Armadura.

### Armas Leves

| Escala | Atr. 2 | Atr. 4 | Atr. 6 | Atr. 8 | Atr. 10 | Atr. 12 | Atr. 14 | Atr. 16 | Atr. 18 | Atr. 20 |
| ------ | -----: | -----: | -----: | -----: | ------: | ------: | ------: | ------: | ------: | ------: |
| E      |      2 |      4 |      6 |      8 |      10 |      12 |      14 |      16 |      18 |      20 |
| D      |      4 |      6 |      8 |     10 |      12 |      14 |      16 |      18 |      20 |      22 |
| C      |      6 |      8 |     10 |     12 |      14 |      16 |      18 |      20 |      22 |      24 |
| B      |      8 |     10 |     12 |     14 |      16 |      18 |      20 |      22 |      24 |      26 |
| A      |     10 |     12 |     14 |     16 |      18 |      20 |      22 |      24 |      26 |      28 |
| S      |     12 |     14 |     16 |     18 |      20 |      22 |      24 |      26 |      28 |      30 |

### Armas Médias

| Escala | Atr. 2 | Atr. 4 | Atr. 6 | Atr. 8 | Atr. 10 | Atr. 12 | Atr. 14 | Atr. 16 | Atr. 18 | Atr. 20 |
| ------ | -----: | -----: | -----: | -----: | ------: | ------: | ------: | ------: | ------: | ------: |
| E      |      4 |      8 |     12 |     16 |      20 |      24 |      28 |      32 |      36 |      40 |
| D      |      8 |     12 |     16 |     20 |      24 |      28 |      32 |      36 |      40 |      44 |
| C      |     12 |     16 |     20 |     24 |      28 |      32 |      36 |      40 |      44 |      48 |
| B      |     16 |     20 |     24 |     28 |      32 |      36 |      40 |      44 |      48 |      52 |
| A      |     20 |     24 |     28 |     32 |      36 |      40 |      44 |      48 |      52 |      56 |
| S      |     24 |     28 |     32 |     36 |      40 |      44 |      48 |      52 |      56 |      60 |

### Armas Pesadas

| Escala | Atr. 2 | Atr. 4 | Atr. 6 | Atr. 8 | Atr. 10 | Atr. 12 | Atr. 14 | Atr. 16 | Atr. 18 | Atr. 20 |
| ------ | -----: | -----: | -----: | -----: | ------: | ------: | ------: | ------: | ------: | ------: |
| E      |      7 |     14 |     21 |     28 |      35 |      42 |      49 |      56 |      63 |      70 |
| D      |     14 |     21 |     28 |     35 |      42 |      49 |      56 |      63 |      70 |      77 |
| C      |     21 |     28 |     35 |     42 |      49 |      56 |      63 |      70 |      77 |      84 |
| B      |     28 |     35 |     42 |     49 |      56 |      63 |      70 |      77 |      84 |      91 |
| A      |     35 |     42 |     49 |     56 |      63 |      70 |      77 |      84 |      91 |      98 |
| S      |     42 |     49 |     56 |     63 |      70 |      77 |      84 |      91 |      98 |     105 |

### Armaduras

| Escala | Atr. 2 | Atr. 4 | Atr. 6 | Atr. 8 | Atr. 10 | Atr. 12 | Atr. 14 | Atr. 16 | Atr. 18 | Atr. 20 |
| ------ | -----: | -----: | -----: | -----: | ------: | ------: | ------: | ------: | ------: | ------: |
| E      |      5 |     10 |     15 |     20 |      25 |      30 |      35 |      40 |      45 |      50 |
| D      |     10 |     15 |     20 |     25 |      30 |      35 |      40 |      45 |      50 |      55 |
| C      |     15 |     20 |     25 |     30 |      35 |      40 |      45 |      50 |      55 |      60 |
| B      |     20 |     25 |     30 |     35 |      40 |      45 |      50 |      55 |      60 |      65 |
| A      |     25 |     30 |     35 |     40 |      45 |      50 |      55 |      60 |      65 |      70 |
| S      |     30 |     35 |     40 |     45 |      50 |      55 |      60 |      65 |      70 |      75 |
