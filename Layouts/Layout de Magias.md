Este documento define como toda Magia é escrita (Capítulo 6). Cada Magia tem uma linha de propriedades, com os dados dela, e uma descrição. Nenhuma propriedade é obrigatória: cada uma só é escrita quando necessária para o entendimento da Magia ou quando o autor quiser. Uma propriedade omitida não impõe custo, limite nem requisito.

Toda Magia é uma Ação de Conjuração (confira o Capítulo 1.6 - Ações). Por isso, o tipo de Ação Conjuração nunca é escrito na Magia. A propriedade Conjuração, descrita a seguir, indica apenas o esforço necessário e se a Magia é uma Reação ou uma Ação Livre.

## Layout

```
### Nome da Magia

**Requisitos de Atributos**: X | **Outros Requisitos**: Y | **Custo de Mana**: Z | **Conjuração**: W | **Gatilho**: G | **Características**: C | **Alcance**: V | **Alvo**: U | **Duração**: T | **Limite de Usos**: L | **Servo Invocado**: S | **Requisitos de Uso**: R

A Magia faz X. Os alvos fazem uma Salvaguarda de Atributo.

**Falha Crítica**: o que acontece.

**Falha**: o que acontece.

**Sucesso**: o que acontece.

**Sucesso Crítico**: o que acontece.

- **Nome da Metamagia Exclusiva 1** (Custo de Mana adicional: X): descrição da Metamagia.
- **Nome da Metamagia Exclusiva 2** (Custo de Mana adicional: Y): descrição da Metamagia.
```

## Propriedades

Os campos são sempre escritos na ordem da tabela.

|Campo|Preenchimento|
|---|---|
|Requisitos de Atributos|O nome de cada Atributo exigido e o valor mínimo, como em "3 de Arcano e 2 de Vínculo" ou "1 de Arcano, Vínculo ou Carisma". Os Atributos são sempre escritos por extenso, sem siglas. Omitido se não houver Requisitos de Atributos.|
|Outros Requisitos|Todo requisito para conhecer a Magia que não seja de Atributos, como um Nível mínimo, ser Perito em uma Perícia ou ter uma Habilidade. Cada requisito é escrito no infinitivo, como em "ser Perito em Erudição". Havendo mais de um, são separados por ponto e vírgula. Só é cobrado no momento em que a Magia é aprendida. Omitido se não houver Outros Requisitos.|
|Custo de Mana|O custo base da Magia em PMs, ou seja, o custo sem nenhuma Metamagia aplicada. Em uma Magia de custo base 0, pode ser omitido ou escrito como "0 PM".|
|Conjuração|O esforço necessário para conjurar a Magia: Ação Livre, uma quantidade de Vigor, como em "2 de Vigor", ou uma quantidade de minutos, para as Magias conjuradas fora de combate. Nas Magias de Reação, escreve-se "Reação" seguido do custo de Vigor, como em "Reação, 1 de Vigor". Quando omitida, a Magia é uma Ação Livre.|
|Gatilho|A situação que permite conjurar a Magia, escrita no infinitivo, como em "ser atingido por um Ataque". Só existe em Magias de Reação. Omitido nas demais.|
|Características|As Características do Capítulo 1.6 - Ações que a Magia tem e que precisam ser escritas, separadas por vírgula, como em "Visual, Concentração". As Características implícitas (Hostil, Mental e Movimento Forçado) não são escritas. Omitido se não houver.|
|Alcance|Apenas a distância até a qual a Magia pode ser conjurada: Adjacente, Deslocamento ou uma distância em metros, sempre múltipla de 1,5. O Deslocamento pode ser somado a uma distância, como em "9 metros + Deslocamento". Quando o alcance for o Deslocamento, escreve-se apenas "Deslocamento". Omitido quando a Magia afeta apenas você. Sempre que o alcance for Adjacente, você pode escolher ser o alvo, além de Criaturas Adjacentes.|
|Alvo|Apenas quem ou o que é afetado, o que também define o tipo de Magia quanto aos alvos. Alvo Único: uma Criatura, um Objeto ou você. Área de Efeito: o formato e o tamanho da Área, como em "Criaturas em uma Esfera de 3 metros de raio". Múltiplos Alvos: a quantidade de alvos, como em "até três Criaturas". Não indica distância. Por padrão, o alvo é "uma Criatura". "Um aliado" ou "um inimigo" só são usados quando a temática da Magia exigir. Pode ser omitido quando a Magia afeta apenas você.|
|Duração|Instantânea, 1 Rodada, 2 Rodadas, 3 Rodadas, 4 Rodadas, 1 Encontro ou uma quantidade específica de minutos ou horas. Quando omitida, a Magia é Instantânea.|
|Limite de Usos|Quantas vezes a Magia pode ser conjurada e a cada quanto tempo, como uma vez por Encontro, por Descanso, por Descanso Curto ou por Descanso Longo. Omitido se a Magia não tiver limite, caso em que ela é limitada apenas pelos PMs e pelo Vigor.|
|Servo Invocado|O nome do servo, quando a Magia conjura, invoca ou revive uma Criatura sob o seu controle. As estatísticas dele ficam em uma tabela logo após a descrição. Omitido se a Magia não tiver servos.|
|Requisitos de Uso|As condições que precisam estar cumpridas a cada vez que a Magia é conjurada, como itens, estado do personagem ou circunstância. Escrito no infinitivo, como em "estar com um Símbolo Sagrado". Havendo mais de uma condição, são separadas por ponto e vírgula. Omitido se não houver.|

## Tipos de Ação adicionais

O tipo Conjuração é sempre implícito. Quando uma Magia também conta como outro tipo de Ação, como uma Magia que move o conjurador e por isso é uma Ação de Movimentação, a descrição diz isso de forma explícita, no texto, como em "Esta Magia também é uma Ação de Movimentação". Esses casos são raros.

O Ataque Mágico causado por uma Magia segue as regras de Ataque, mas a Magia continua sendo uma Ação de Conjuração (confira o Capítulo 1.6 - Ações).

## Descrição

A descrição vem logo abaixo da linha de propriedades e traz tudo o que a Magia faz, além de informações adicionais. Ela é escrita diretamente como texto, sem o rótulo "Descrição". Algumas regras de escrita:

- O texto é escrito em segunda pessoa, e "você" é quem conjura a Magia.
- Dano é escrito em múltiplos de X e com o tipo, como em "X de Dano Ígneo" ou "2X de Dano Gélido". Cura é escrita em múltiplos de Y, como em "Y de PVs". X é o Dano Base de Magias, e Y é a cura base. Ambos dependem do Vigor da Magia e do Nível da canalização (confira o Capítulo 6 - Magias). As Escalas e os demais bônus de dano não são mencionados, pois já estão incluídos pela regra do Capítulo 6.
- Dano Contínuo e Regeneração são escritos como tal, com o valor, o tipo e a duração. Um bônus próprio de uma Magia de Cura, como o valor de Vínculo ou o Bônus de Proficiência, é escrito junto aos dados, como em "Y + Vínculo".
- Salvaguardas são escritas como "Salvaguarda de Atributo", sem a CD, pois ela segue a fórmula padrão do Capítulo 1.2, e sem siglas, como em "Salvaguarda de Destreza". A descrição diz qual é a Salvaguarda, e os graus de sucesso são descritos logo depois (ou definidos pelo tipo dela), como explicado em "Salvaguardas e graus de sucesso".
- Condições, dados, tipos de dano e demais detalhes vão na descrição.
- Condições com valor são escritas com "recebe", como em "o alvo recebe Amedrontado 1", pois receber novamente uma Condição que o alvo já tem aumenta o valor dela (confira o Capítulo 1.7 - Condições e Descansos). Condições sem valor usam "fica".
- Tabelas nunca ficam dentro de uma lista, pois o Obsidian não as renderiza ali. Elas vêm logo após a descrição, e a descrição faz referência a elas.

## Salvaguardas e graus de sucesso

Toda Magia que causa uma Salvaguarda descreve o que acontece em cada um dos quatro graus de sucesso (confira o Capítulo 1.2 - Testes e Proficiência). Os quatro são sempre descritos, a não ser que a Salvaguarda seja de um tipo, como a Básica ou a de Anulação, que já define o que acontece em cada grau (confira o Capítulo 1.2 - Testes e Proficiência). Nesse caso, a Magia escreve o tipo, como em "Salvaguarda Básica de Destreza", e descreve apenas o efeito completo, que é o aplicado na Falha. Uma Magia pode alterar algum grau de um tipo, listando apenas os que mudam.

- Os graus vêm logo depois da descrição e antes das Metamagias Exclusivas, cada um em um parágrafo próprio, sempre na ordem Falha Crítica, Falha, Sucesso e Sucesso Crítico.
- Cada parágrafo começa com o nome do grau em negrito, seguido de dois-pontos e da descrição do que acontece.
- Dano e cura seguem as regras de escrita da descrição, em múltiplos de X e de Y.
- Um grau sem consequência escreve "nada acontece". Um grau igual a outro pode ser escrito como "igual à Falha", por exemplo, mas nunca é omitido.
- Quando a Magia causa mais de uma Salvaguarda, cada uma é descrita separadamente, com os seus quatro graus.

Exemplo com um tipo de Salvaguarda:

```
Você arremessa uma chama sobre o alvo, que faz uma Salvaguarda Básica de Destreza e recebe X de Dano Ígneo.
```

Exemplo com os graus descritos:

```
Você lança um olhar aterrador sobre o alvo, que faz uma Salvaguarda de Sabedoria.

**Falha Crítica**: o alvo recebe Amedrontado 2.

**Falha**: o alvo recebe Amedrontado 1.

**Sucesso**: nada acontece.

**Sucesso Crítico**: nada acontece.
```

## Metamagias Exclusivas

As Metamagias Exclusivas dependem da Magia em si e são listadas logo após a descrição, apenas se a Magia as tiver. Cada uma é um item da lista, no mesmo formato de uma Intensificação: o nome em negrito, o Custo de Mana adicional entre parênteses e a descrição. As Metamagias Gerais valem para qualquer Magia viável e, por isso, não aparecem na Magia.

## Organização dos arquivos

As Magias são separadas em arquivos por categoria e por valor de requisito, apenas para organização. Cada arquivo reúne as Magias de uma mesma categoria cujos Requisitos de Atributos têm o mesmo valor. Por isso, a categoria de uma Magia não é escrita nela, pois é dada pelo arquivo em que ela está.

O nome de cada arquivo segue o formato "Categoria - Requisito N", em que a categoria está no plural (Elementais, Ilusórias, Imaculadas, Sagradas, Sanguíneas ou Sombrias) e N é o valor do requisito. Por exemplo, "Elementais - Requisito 1". Caso uma Magia tenha mais de um Requisito de Atributo, ela fica no arquivo que representar a média dos Requisitos de Atributos arredondada para cima (uma exceção à Regra de Arredondamento). Por exemplo, uma Magia que requer 3 de Arcano e 2 de Vínculo fica junto às demais Magias de requisito 3.

## Tabela-índice

Cada arquivo deve começar com uma tabela para consulta rápida. Ela segue os mesmos formatos das propriedades: os Atributos escritos por extenso e o Custo de Mana em PMs. Campos sem Requisitos de Atributos recebem "-".

| Magia         | Custo de Mana | Requisitos de Atributos    |
| ------------- | ------------- | -------------------------- |
| Nome da Magia | X PMs         | 3 de Arcano e 2 de Vínculo |
| Nome da Magia | X PMs         | -                          |