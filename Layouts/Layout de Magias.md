Este documento define como toda Magia é escrita (Capítulo 6 – Magias). Cada Magia tem uma linha de propriedades, com os dados dela, e uma descrição. Todas as Magias têm Requisitos de Atributos. As demais propriedades só são escritas quando necessárias para o entendimento da Magia ou quando o autor quiser. Uma propriedade omitida não impõe custo, limite nem requisito.

## Layout

```
## Nome da Magia

**Requisitos de Atributos**: X | **Tipo de Ação**: T | **Gatilho**: G | **Conjuração**: C | **Custo de Mana**: M | **Alcance**: Z | **Alvo**: W | **Área**: A | **Ponto de Origem**: O | **Duração**: D | **Limite de Usos**: U | **Requisitos de Uso**: R

A Magia faz X. O alvo faz uma Salvaguarda de Reflexos.

**Falha Crítica**: o que acontece.

**Falha**: o que acontece.

**Sucesso**: o que acontece.

**Sucesso Crítico**: o que acontece.

- **Nome da Metamagia exclusiva 1** (Custo de Mana adicional: X): descrição da Metamagia.
- **Nome da Metamagia exclusiva 2** (Custo de Mana adicional: Y): descrição da Metamagia.
```

## Propriedades

Os campos são sempre escritos na ordem da tabela.

|Campo|Preenchimento|
|---|---|
|Requisitos de Atributos|O nome de cada Atributo exigido e o valor mínimo, como em "3 de Inteligência e 2 de Instinto" ou "1 de Inteligência, Instinto ou Presença". Os Atributos são sempre escritos por extenso, sem siglas. Presente em todas as Magias.|
|Tipo de Ação|Um ou mais tipos de Ação: Reação, Ação Livre ou Ação de Movimento. Havendo mais de um, são separados por vírgula, com Reação ou Ação Livre sempre primeiro. Quando omitido, a Magia é uma Ação sem tipo específico.|
|Gatilho|A situação que permite conjurar uma Magia de Reação, escrita no infinitivo, como em "ser atingido por um Ataque". Omitido nas demais.|
|Conjuração|O que é necessário para conjurar a Magia: uma quantidade de Vigor, como em "2 de Vigor", ou um tempo de conjuração, como em "10 minutos", para as Magias conjuradas fora de combate. Omitido quando a Magia não custa Vigor nem leva tempo, como nas Ações Livres.|
|Custo de Mana|O custo base da Magia em PMs, ou seja, o custo sem nenhuma Metamagia aplicada. Em uma Magia de custo base 0, pode ser omitido ou escrito como "0 PM".|
|Alcance|Apenas a distância até a qual a Magia pode ser conjurada: Adjacente, uma distância em metros, Deslocamento, uma fórmula que resulte em uma distância ou Ilimitado. Em Magias com uma Área centrada em um ponto, é a distância até esse ponto. Omitido quando a Magia afeta apenas você. Sempre que a Magia permitir escolher uma Criatura Adjacente, você também pode escolher a si mesmo.|
|Alvo|Apenas quem ou o que é afetado: você, uma Criatura, até três Criaturas, um Objeto etc. Pode trazer a Propagação, como em "uma Criatura, Propagação 1". Não indica distância e não é usado em Magias com Área. Pode ser omitido quando a Magia afeta apenas você ou quando a descrição já deixa claro quem é afetado.|
|Área|A forma e o tamanho da área de efeito, escritos como no Capítulo 1.11 – Posicionamento: Linha C x L, Linha Livre C x L, Cone C, Cubo L, Cilindro R x A, Círculo R ou Esfera R, sempre com as medidas em metros. Uma Magia usa Alvo ou Área, e não os dois. Omitida se a Magia não tiver área.|
|Ponto de Origem|Onde começa uma Linha Livre ou um Cone que não parta de você, como em "qualquer local no alcance". Omitido nos demais casos.|
|Duração|Instantânea, uma quantidade de Rodadas, um Encontro ou uma quantidade de minutos, horas ou dias. Quando omitida e não explicada na descrição, a Magia é Instantânea.|
|Limite de Usos|Quantas vezes a Magia pode ser conjurada e o período que a recarrega, como uma vez por Turno, por Rodada, por Encontro, por Tratamento ou por Descanso. Omitido se não houver limite.|
|Requisitos de Uso|As condições que precisam estar cumpridas a cada vez que a Magia é conjurada, como itens, estado do personagem ou circunstância. Escrito no infinitivo, como em "estar com um Símbolo Sagrado". Havendo mais de uma condição, são separadas por ponto e vírgula. Omitido se não houver.|

## Tipo de Ação

Uma Magia com dois tipos de Ação conta como os dois para todos os efeitos. O custo de Vigor indicado em Conjuração é o único pago, e não o das Ações básicas de cada tipo.

## Descrição

A descrição vem logo abaixo da linha de propriedades e traz tudo o que a Magia faz, além de informações adicionais. Ela é escrita diretamente como texto, sem o rótulo "Descrição". Algumas regras de escrita:

- O texto é escrito em segunda pessoa, e "você" é quem conjura a Magia.
- Dano é escrito como "instância de dano", com o tipo, como em "uma instância de Dano Ígneo" ou "2 instâncias de Dano Gélido". Cura é escrita como "instância de cura". Os dados não são escritos, pois o Capítulo 6 – Magias já define o dado de cada instância. Os Atributos somados também não são mencionados.
- Dano Contínuo e Regeneração são escritos como tal, com a quantidade de instâncias, o tipo, no caso do dano, e a duração.
- Salvaguardas são escritas como "Salvaguarda de Reflexos", "Salvaguarda de Fortitude" ou "Salvaguarda de Vontade", sem a CD, pois ela segue a fórmula do Capítulo 1.2 – Testes.
- Condições, tipos de dano e demais detalhes vão na descrição.
- Condições com valor são escritas com "recebe", como em "o alvo recebe Amedrontado 1", pois receber novamente uma Condição que o alvo já tem aumenta o valor dela (confira o Capítulo 1.14 – Doenças e Condições). Condições sem valor usam "fica".
- Tabelas nunca ficam dentro de uma lista, pois o Obsidian não as renderiza ali. Elas vêm logo após a descrição, e a descrição faz referência a elas.

## Salvaguardas, Testes e graus de sucesso

Toda Magia que causa uma Salvaguarda ou exige um Teste descreve o que acontece em cada um dos quatro graus de sucesso. Os quatro são sempre descritos, com a exceção dos Testes de Ataque, explicada na próxima seção, e da Salvaguarda de Anulação (confira o Capítulo 1.2 – Testes). Nela, a Magia escreve apenas o tipo, como em "Salvaguarda de Anulação de Vontade", e o que acontece caso o efeito não seja anulado.

- Os graus vêm logo depois da descrição e antes das Metamagias exclusivas, cada um em um parágrafo próprio, sempre na ordem Falha Crítica, Falha, Sucesso e Sucesso Crítico.
- Cada parágrafo começa com o nome do grau em negrito, seguido de dois-pontos e da descrição do que acontece.
- Dano e cura seguem as regras de escrita da descrição.
- Um grau sem consequência escreve "nada acontece". Um grau igual a outro pode ser escrito como "igual à Falha", por exemplo, mas nunca é omitido.
- Quando a Magia causa mais de uma Salvaguarda, cada uma é descrita separadamente, com os seus quatro graus.

Exemplo:

```
Você lança um olhar aterrador sobre o alvo, que faz uma Salvaguarda de Vontade.

**Falha Crítica**: o alvo recebe Amedrontado 2.

**Falha**: o alvo recebe Amedrontado 1.

**Sucesso**: nada acontece.

**Sucesso Crítico**: nada acontece.
```

## Magias que são Ataques

Toda Magia que, por padrão, cause dano é um Ataque. Quando uma Magia causa dano e não é um Ataque, a descrição diz isso. Os Atributos do Teste de Ataque são os Atributos requisitados pela Magia e, por isso, não são repetidos na descrição.

A descrição pode trazer os resultados de Falha Crítica, Falha, Sucesso e Sucesso Crítico, caso sejam diferentes do padrão.

Exemplo:

```
Você arremessa uma chama contra o alvo.

**Sucesso**: o alvo recebe uma instância de Dano Ígneo.

**Sucesso Crítico**: o alvo recebe o dobro do dano.
```

## Metamagias exclusivas

As Metamagias exclusivas dependem da Magia em si e são listadas logo após a descrição, apenas se a Magia as tiver. Cada uma é um item da lista, no mesmo formato de uma Intensificação: o nome em negrito, o Custo de Mana adicional entre parênteses e a descrição. Elas contam para o Limite de PMs em Metamagias, assim como as gerais. As Metamagias gerais valem para qualquer Magia compatível e, por isso, não aparecem na Magia.

## Organização dos arquivos

As Magias são separadas em arquivos por categoria e por valor de requisito, apenas para organização. Cada arquivo reúne as Magias de uma mesma categoria cujos Requisitos de Atributos têm o mesmo valor. Por isso, a categoria de uma Magia não é escrita nela, pois é dada pelo arquivo em que ela está.

O nome de cada arquivo segue o formato "Categoria - Requisito N", em que a categoria está no plural (Elementais, Ilusórias, Imaculadas, Sagradas, Sanguíneas ou Sombrias) e N é o valor do requisito. Por exemplo, "Elementais - Requisito 1". Caso uma Magia tenha mais de um Requisito de Atributo, ela fica no arquivo que representar a média dos Requisitos de Atributos arredondada para cima (uma exceção à regra de arredondamento). Por exemplo, uma Magia que requer 3 de Inteligência e 2 de Instinto fica junto às demais Magias de requisito 3.

O título principal de cada arquivo é o próprio nome dele, exibido pelo Obsidian. Por isso, o título de cada Magia é "##".

## Tabela-índice

Cada arquivo deve começar com uma tabela para consulta rápida. Ela segue os mesmos formatos das propriedades: os Atributos escritos por extenso e o Custo de Mana em PMs.

| Magia         | Custo de Mana | Requisitos de Atributos           |
| ------------- | ------------- | --------------------------------- |
| Nome da Magia | X PMs         | 3 de Inteligência e 2 de Instinto |
| Nome da Magia | X PMs         | 3 de Presença                     |