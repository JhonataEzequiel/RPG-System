## Parte 1 - Princípios de evolução de Nível

Os jogadores precisarão de XP para evoluir de Nível por padrão. Uma Criatura, ao ser derrotada, concede XP. Superar um desafio mais abstrato também pode conceder XP, mas isso não será tratado neste documento. Uma mesma Criatura deve conceder a mesma quantidade de XP, independentemente do Nível dos PDJs que a enfrentam. O que deve aumentar é a quantidade de XP necessária para evoluir de Nível, conforme o Nível aumenta. O tamanho do grupo não altera a XP de cada Criatura, mas ajusta o total concedido em cada Encontro, como explicado na Parte 4.

O Mestre e seus jogadores poderão decidir o tipo de Campanha que preferem: uma mais rápida, que visa subir de Nível rapidamente; uma de duração mediana; ou uma mais lenta, em que chegar a um mesmo Nível demore mais do que nas outras. A função a seguir calcula a XP necessária para evoluir de cada NV com duas variáveis, o Fator Base e o NV:

$$Y(NV, B) = B \cdot NV^2$$

O Fator Base depende do Modo de Evolução da Campanha:

|Modo|Fator Base|
|---|---|
|Rápido|50|
|Padrão|100|
|Lento|150|

A tabela a seguir mostra a XP necessária para evoluir de cada NV, conforme o Modo de Evolução:

|Avanço|Rápido|Padrão|Lento|
|---|---|---|---|
|1 → 2|50|100|150|
|2 → 3|200|400|600|
|3 → 4|450|900|1.350|
|4 → 5|800|1.600|2.400|
|5 → 6|1.250|2.500|3.750|
|6 → 7|1.800|3.600|5.400|
|7 → 8|2.450|4.900|7.350|
|8 → 9|3.200|6.400|9.600|
|9 → 10|4.050|8.100|12.150|
|10 → 11|5.000|10.000|15.000|
|11 → 12|6.050|12.100|18.150|
|12 → 13|7.200|14.400|21.600|
|13 → 14|8.450|16.900|25.350|
|14 → 15|9.800|19.600|29.400|
|15 → 16|11.250|22.500|33.750|
|16 → 17|12.800|25.600|38.400|
|17 → 18|14.450|28.900|43.350|
|18 → 19|16.200|32.400|48.600|
|19 → 20|18.050|36.100|54.150|
|**Total até o NV 20**|**123.500**|**247.000**|**370.500**|

A XP é concedida individualmente, e não repartida entre o grupo. Assim, todos recebem a mesma quantidade (confira, na Parte 4, o ajuste pelo tamanho do grupo). Alternativamente, o Mestre pode conceder mais XP àqueles que tiveram um papel importante, a critério dele.

A XP sobressalente conta para o próximo NV. Por exemplo, no Modo Padrão, se o grupo receber 110 de XP após finalizar um Encontro no NV 1, todos evoluem para o NV 2 já com 10 de XP para o NV 3.

### Aprendendo com os erros

Uma vez por Encontro, ter uma Falha Crítica em combate concede uma quantidade de XP igual a 5% da XP necessária para subir de Nível.

## Parte 2 - Níveis dos PDMs

O Nível de um PDM pode ir de -4 até 30 por padrão (não há PDMs de NV 0). Dois PDMs de NV X, em conjunto, são pensados para compor um Encontro Moderado contra um grupo de 4 PDJs de NV médio X. Um PDM de NV negativo é pensado para ser particularmente fraco, até mesmo para um grupo de 4 PDJs de NV médio 1. Eles são úteis em combates de menor importância, servindo como lacaios de outros PDMs de NV 1, ou para grupos com menos de 4 PDJs.

Um Encontro Moderado, composto por dois PDMs de NV X, deve durar 4 Rodadas contra um grupo de 4 PDJs de NV médio X. Durante esse tempo, os dois PDMs devem ser capazes de consumir, em conjunto, 20% dos recursos diários totais do grupo, em média. Entende-se por recursos tudo aquilo que pode ser gasto, como Pontos de Vida, Pontos de Mana, Itens Consumíveis e Habilidades ou efeitos que necessitem de recarga. Entre um Descanso Longo e outro, são esperados 4 Encontros Moderados, que consomem 80% dos recursos diários e deixam os 20% restantes ao final do dia.

## Parte 3 - Valores de Ameaça

A Ameaça mede o quanto um PDM contribui para a dificuldade de um Encontro. Ela depende da diferença entre o Nível do PDM e o Nível médio dos PDJs, e não tem relação direta com a quantidade de XP concedida.

Para calcular a Ameaça de um PDM, subtraia o Nível médio dos PDJs do Nível do PDM:

**Diferença de Nível = NV do PDM - NV médio dos PDJs**

Como o NV 0 não existe, o NV -1 é considerado apenas um Nível abaixo do NV 1. Na prática, some 1 ao NV de PDMs de Nível negativo antes de subtrair (o NV -1 passa a valer 0, o NV -2 passa a valer -1, e assim por diante).

Quando os PDJs tiverem Níveis diferentes, utilize a média aritmética de seus Níveis, arredondada para o inteiro mais próximo, com 0,5 subindo.

|Diferença de Nível|Ameaça|
|---|---|
|-5|1|
|-4|2|
|-3|3|
|-2|4|
|-1|6|
|0|8|
|+1|12|
|+2|16|
|+3|24|
|+4|32|

Para diferenças menores que -5, a Ameaça é sempre 1. Para diferenças acima de +4, some 8 de Ameaça por Nível adicional. Assim, +5 vale 40, +6 vale 48, +7 vale 56 e assim por diante.

Para determinar a dificuldade de um Encontro, some a Ameaça de todos os PDMs participantes. O resultado deve ser comparado ao orçamento de Ameaça do grupo.

O orçamento depende da quantidade de PDJs participantes:

|Dificuldade do Encontro|Ameaça por PDJ|
|---|---|
|Trivial|Até 2|
|Baixo|Acima de 2 até 3|
|Moderado|Acima de 3 até 4|
|Severo|Acima de 4 até 6|
|Extremo|Acima de 6 até 8|
|Além de Extremo|Acima de 8|

Para encontrar os limites do grupo, multiplique os valores da tabela pelo número de PDJs participantes. Por exemplo, para um grupo de 4 PDJs, os limites são:

|Dificuldade do Encontro|Ameaça total|
|---|---|
|Trivial|Até 8|
|Baixo|Acima de 8 até 12|
|Moderado|Acima de 12 até 16|
|Severo|Acima de 16 até 24|
|Extremo|Acima de 24 até 32|
|Além de Extremo|Acima de 32|

**Exemplos para um grupo de 4 PDJs:**

- Dois PDMs do mesmo Nível do grupo possuem 8 de Ameaça cada. Juntos, somam 16 e formam um Encontro Moderado.
- Dois PDMs de um Nível abaixo possuem 6 de Ameaça cada. Juntos, somam 12 e formam um Encontro Baixo.
- Dois PDMs de dois Níveis abaixo possuem 4 de Ameaça cada. Juntos, somam 8 e formam um Encontro Trivial.
- Dois PDMs de um Nível acima possuem 12 de Ameaça cada. Juntos, somam 24 e formam um Encontro Severo.
- Dois PDMs de dois Níveis acima possuem 16 de Ameaça cada. Juntos, somam 32 e formam um Encontro Extremo.

A Ameaça individual de um PDM não muda conforme o tamanho do grupo. O que muda é o orçamento de Ameaça disponível para o Encontro. Dessa forma, um mesmo conjunto de PDMs pode representar dificuldades diferentes para grupos de tamanhos diferentes.

## Parte 4 - Recompensas de XP

Ao ser derrotado, um PDM concede uma quantidade de XP aos PDJs. Essa XP base depende exclusivamente do Nível do PDM, independentemente do Nível dos PDJs. O tamanho do grupo não altera a XP base, mas ajusta o total do Encontro, como explicado no fim desta parte.

Para calcular a XP base de PDMs de NV igual ou superior a 1, utilize a seguinte função:

$$X(NV) = 5 \cdot NV^2$$

PDMs de Nível negativo concedem as seguintes quantidades de XP base:

|NV do PDM|XP base|
|---|---|
|-1|4|
|-2|3|
|-3|2|
|-4|1|

Considerando um Encontro Moderado padrão, composto por dois PDMs de Nível igual ao Nível médio de um grupo de 4 PDJs, são necessários aproximadamente 10 Encontros Moderados para evoluir de Nível no Modo Padrão.

Essa quantidade varia conforme o Modo de Evolução:

|Modo|Encontros Moderados por evolução|
|---|---|
|Rápido|5|
|Padrão|10|
|Lento|15|

A tabela a seguir serve para consulta rápida, do NV -4 ao NV 30:

|NV do PDM|XP base|
|---|---|
|-4|1|
|-3|2|
|-2|3|
|-1|4|
|1|5|
|2|20|
|3|45|
|4|80|
|5|125|
|6|180|
|7|245|
|8|320|
|9|405|
|10|500|
|11|605|
|12|720|
|13|845|
|14|980|
|15|1.125|
|16|1.280|
|17|1.445|
|18|1.620|
|19|1.805|
|20|2.000|
|21|2.205|
|22|2.420|
|23|2.645|
|24|2.880|
|25|3.125|
|26|3.380|
|27|3.645|
|28|3.920|
|29|4.205|
|30|4.500|

### Ajuste de XP pelo tamanho do grupo

Os valores de XP base consideram um grupo padrão de 4 PDJs. Para adaptar a recompensa ao tamanho do grupo, some a XP base de todos os PDMs derrotados no Encontro, divida o total pela quantidade de PDJs participantes e multiplique o resultado por 4:

**XP por PDJ = (XP base total dos PDMs derrotados ÷ quantidade de PDJs) x 4**

Por exemplo, ao derrotar dois PDMs de NV 2 (20 de XP base cada, totalizando 40), cada PDJ recebe 80 de XP em um grupo de 2 PDJs, 40 em um grupo de 4 PDJs e 20 em um grupo de 8 PDJs.

O ajuste é aplicado ao total do Encontro, e não individualmente a cada PDM. Depois de calculado, o resultado é arredondado para o múltiplo de 5 mais próximo, com o meio do intervalo subindo (2,5 passa a 5). Como exceção, caso todos os PDMs derrotados sejam de NV -4 a -1, o resultado não é arredondado para o múltiplo de 5, e sim para baixo, conforme a Regra de Arredondamento. O mínimo de XP concedida é 1.

Cada PDJ participante recebe integralmente o resultado, sem nova divisão entre os integrantes. Com esse ajuste, a quantidade aproximada de Encontros Moderados necessária para evoluir de Nível se mantém independentemente do tamanho do grupo, desde que os Encontros sejam montados conforme o orçamento de Ameaça.