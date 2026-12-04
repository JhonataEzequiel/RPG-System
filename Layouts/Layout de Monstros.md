Este documento define como todo monstro é escrito e serve como ponto de partida para criá-los. Ele tem duas partes: um passo a passo curto, que transforma as tabelas do Balanceamento de PDJs e Monstros em uma ficha, e o layout da ficha em si. Monstros são PDMs, portanto seguem as mesmas regras de Ações, Turnos, Reações e Condições dos PDJs, a não ser que a ficha diga o contrário. As Tabelas 1 a 6 e os Papéis ficam no documento Balanceamento de PDJs e Monstros, e não são repetidos aqui.

## Por Onde Começar

1. Ideia, NV e Papel: decida o que o monstro é, escolha um NV (1/8, 1/4, 1/2 ou de 1 a 30) e um Papel (Equilibrado, Canhão de Vidro, Muralha, Enxame, Controlador ou Conjurador). Um monstro de NV X é um desafio mediano para 4 PDJs de NV X e leva 4 Rodadas para cair.
2. Estatísticas base e PVs: copie da Tabela 1 do Balanceamento de PDJs e Monstros a CA, o BA, a CD e os PMs. Os PVs são os da tabela multiplicados pelo fator de PVs do Papel. Escolha os Atributos e some o BP a cada Modificador para obter as Salvaguardas (veja "Atributos e Salvaguardas"), mirando a média dos Modificadores no Mod. médio da tabela.
3. Dano: pegue o dano líquido (N) da Tabela 3 e multiplique pelo fator de dano do Papel. Para Ataques, divida o orçamento de dano líquido pelos acertos esperados da Tabela 2 e some R: dano por instância = orçamento ÷ acertos esperados + R. Para uma Habilidade de área, use orçamento ÷ 3,1 + R quando a Salvaguarda reduz o dano à metade, ou orçamento ÷ 2,2 + R quando a Salvaguarda nega o efeito. Cada instância paga R separadamente, e nenhuma pode passar do Teto da Tabela 3.
4. Escalas e ficha de ataque: escolha o Grau (o recomendado de Armas por Nível é 5 + NV/4, com teto 10) e calcule o BD como o dano desejado menos a média do Grau (Capítulo 1.5). Monstros fracionários não têm Escalas e usam BD 0. Nos demais, distribua de 1 a 3 Escalas ocultas entre Atributos diferentes (até 4 Escalas nos NVs 21 a 30), usando a Tabela 5 para chegar ao BD desejado sem ultrapassar o máximo da Tabela 4. O BA e a CA usam os degraus de Escala do maior Atributo ligado a uma Escala; com o Atributo típico e os Treinos da Tabela 4, reproduzem os valores da Tabela 1.
5. Defesas e extras: acrescente CA diferente da tabela, Salvaguardas fora da média, Resistências (até a faixa Média), Fraquezas, Imunidades, Condições e efeitos especiais. Cada um tem um preço (seção 5 do Balanceamento de PDJs e Monstros): defesas reduzem os PVs, e controle e efeitos reduzem o dano.
6. Conferência: calcule o Índice de Poder (seção 6 do Balanceamento de PDJs e Monstros). Ele deve ficar entre 0,8 e 1,25 nos NVs 1/8 a 20, ou entre 0,9 e 1,1 nos NVs 21 a 30. Se não ficar, ajuste o monstro ou troque o NV e refaça a conta.
7. Ficha: escreva a ficha no layout deste documento. O dano é escrito como Grau + BD, e as Escalas não aparecem. Arredonde os PVs para o múltiplo de 5 mais próximo.

Os monstros de NV fracionário seguem os mesmos passos, com os PVs, os PMs e o dano do NV 1 reduzidos pela fração (as tabelas já trazem os valores). A CA, o BA e a CD ficam iguais aos do NV 1. Eles não têm Escalas e usam BD 0. Para diferenciar um monstro fraco, prefira reduzir os PVs ou o dano, e baixe a CA só um pouco (no máximo 3 pontos), para que os monstros de Nível baixo não fiquem todos parecidos. O BP das Salvaguardas deles é 2.

## Layout

```
### Nome do Monstro

Parágrafo curto de ambientação, opcional.

**Nível**: N | **Tamanho**: T | **Tipo**: Y | **Papel**: P

**CA**: A | **PVs**: B | **PMs**: C | **BA**: D | **CD**: E | **Deslocamento**: G | **Iniciativa**: H

| Atributo     | Constituição | Sabedoria | Força | Destreza | Arcano | Vínculo | Carisma |
| ------------ | ------------ | --------- | ----- | -------- | ------ | ------- | ------- |
| Valor        | 0            | 0         | 0     | 0        | 0      | 0       | 0       |
| Modificador  | +0           | +0        | +0    | +0       | +0     | +0      | +0      |
| Salvaguarda  | +S           | +S        | +S    | +S       | +S     | +S      | +S      |

**Perícias**: P | **Sentidos**: V | **Idiomas**: I

**Resistências**: R | **Fraquezas**: W | **Imunidades**: M | **Imunidades a Condições**: C

#### Habilidades

Descrição geral: regras que valem para todos os efeitos do monstro.

- **Nome do Efeito 1** (Passiva | Alvo: W | Duração: V | Requisitos de Uso: R): descrição do efeito.
- **Nome do Efeito 2** (Ativa | Custo de Ações: X | Custo de Mana: Y | Alcance: Z | Alvo: W | Duração: V | Limite de Usos: U | Requisitos de Uso: R): descrição do efeito.
  - **Aprimoramento** (Custo de Mana adicional: Y): descrição do aprimoramento.

```

## Propriedades

Os campos são sempre escritos na ordem do layout. Campos que o monstro não utiliza são omitidos.

### Primeira Linha

| Campo   | Preenchimento                                                                                                                                                                                                                                                                       |
| ------- | ----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| Nível   | O NV do monstro: 1/8, 1/4, 1/2 ou um número de 1 a 30. É o NV final da conferência, e não o de partida.                                                                                                                                                                             |
| Tamanho | Minúsculo, Pequeno, Médio, Grande, Enorme ou Colossal (Capítulo 1.13).                                                                                                                                                                                                              |
| Tipo    | O que o monstro é, como Animal, Autômato, Celestial, Dracônico, Fada, Humanoide, Ínfero, Monstruosidade, Morto-Vivo ou Planta. O Tipo serve como Requisito de Uso de Habilidades e Magias, e não altera nada por si só. Um monstro pode ter mais de um Tipo, separados por vírgula. |
| Papel   | Equilibrado, Canhão de Vidro, Muralha, Enxame, Controlador ou Conjurador. Documenta a intenção do monstro, não tem efeito mecânico.                                                                                                                                                 |

### Segunda Linha

| Campo        | Preenchimento                                                                                                                                                                                                                     |
| ------------ | --------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| CA           | A CA total do monstro, já somando tudo (10 + BP + Treino de CA + degraus de Escala + outros bônus). Segue a Tabela 1, e cada ponto acima ou abaixo dela entra no Fator de Defesa.                                                 |
| PVs          | Os PVs Máximos.                                                                                                                                                                                                                   |
| PMs          | Os PMs Máximos, ou "-" se o monstro não gasta Mana.                                                                                                                                                                               |
| BA           | O BA dos Ataques do monstro, já somando tudo (BP + Treino de BA + degraus de Escala). Segue a Tabela 1. Um Ataque com BA diferente declara o próprio valor no efeito, e a chance de acerto da conferência muda em 0,05 por ponto. |
| CD           | A CD das Salvaguardas causadas pelo monstro, já somando tudo (8 + BP + um Modificador). Segue a Tabela 1.                                                                                                                         |
| Deslocamento | O Deslocamento Terrestre em metros, múltiplo de 1,5. Outros tipos de Deslocamento vêm depois, como em "9 metros; Aéreo 12 metros; Aquático 9 metros".                                                                             |
| Iniciativa   | O BA do Teste de Iniciativa, normalmente o Modificador de Destreza.                                                                                                                                                               |

### Atributos e Salvaguardas

Os sete Atributos e as Salvaguardas entram em uma única tabela, na ordem Constituição, Sabedoria, Força, Destreza, Arcano, Vínculo e Carisma, com três linhas: o valor do Atributo, o Modificador e o BA da Salvaguarda correspondente.

O BD vem da soma das contribuições das Escalas ocultas, que ficam em Atributos diferentes. O BA e a CA usam os degraus de Escala do maior Atributo ligado a uma Escala (Balanceamento de PDJs e Monstros, seção 4). Por isso, o maior Atributo ligado às Escalas deve ser coerente com o conceito do monstro: um monstro cujo golpe depende de Força deve ter Força alta, e um conjurador forte deve ter Arcano, Vínculo ou Carisma altos. Os Atributos também servem para Testes, Perícias, Salvaguardas e para tudo o que as regras pedirem. Quando o Atributo importar para um efeito (por exemplo, "Grau 3 + For"), o monstro usa o Modificador escrito na tabela.

O BA de cada Salvaguarda segue a regra dos PDJs (Capítulo 1.5): Modificador do Atributo + BP, escrito já somado (o "+S" do layout). O BP é o Nível + 2, e nos NVs fracionários é 2. Por exemplo, um monstro de NV 5 (BP 7) com Destreza +3 tem Salvaguarda de Destreza +10. Bônus ou penalidades extras em uma Salvaguarda entram já somados na ficha e são contabilizados no Fator de Defesa.

A média dos sete Modificadores deve ficar perto do Mod. médio da Tabela 1. Cada ponto acima ou abaixo dele vale cerca de 1% dos PVs (seção 5 do Balanceamento de PDJs e Monstros).

### Defesas e Testes

|Campo|Preenchimento|
|---|---|
|Perícias|Apenas as Perícias relevantes, com o BA total, como em "Atletismo +10; Percepção +6". Perícias não listadas usam apenas o Modificador do Atributo. A Percepção Passiva é calculada normalmente (10 + Percepção).|
|Sentidos|Visão no Escuro, Visão na Penumbra e outros, com o alcance em metros. Omitido se não houver.|
|Idiomas|Os Idiomas que o monstro fala e entende (Capítulo 2.2). Escreve-se "-" se ele não fala. Todo monstro que fala conhece o Idioma Comum, a não ser que a ficha diga o contrário.|
|Resistências|Cada Resistência no formato "20 de Resistência a Dano Físico", separadas por vírgula. Escolha o valor pelas faixas da Tabela 6 do Balanceamento de PDJs e Monstros, e não passe da faixa Média. As Escalas de monstro nunca concedem Resistência: ela é calculada à parte, para não anular o BD do jogador.|
|Fraquezas|Cada Fraqueza no formato "5 de Fraqueza a Dano Luminoso".|
|Imunidades|Os tipos de dano aos quais o monstro é Imune, como em "Dano Ígneo". Veja a observação a seguir: Imunidades são raras.|
|Imunidades a Condições|As Condições às quais o monstro é Imune. Quando for Imune a todas as Condições Negativas, escreve-se "todas as Condições Negativas".|

Observação sobre Imunidades: Imunidades a tipos de dano devem ser raras e usadas apenas em último caso, quando a natureza do monstro realmente exigir. Um Elemental de Fogo, por exemplo, é Imune a Dano Ígneo, pois é feito de fogo. Um Zumbi, por outro lado, não é Imune a Dano Venenoso: ele é Resistente. Na dúvida, prefira uma Resistência. Isso evita o problema de outros sistemas, em que tipos de dano como o Venenoso viram basicamente inúteis por serem anulados por muitos monstros, e mantém todos os tipos de dano relevantes. O valor da Resistência depende do monstro e do NV dele, e segue as faixas da Tabela 6 do Balanceamento de PDJs e Monstros, até a faixa Média.

## Habilidades

As Habilidades do monstro usam o mesmo layout das Habilidades dos PDJs (Layout de Habilidades), com as diferenças a seguir.

- Monstros não têm Custo de PHs nem requisitos de aquisição. A Habilidade é gratuita, e quem a mede é o Balanceamento de Monstros, e não o Custo de PHs.
- A lista de efeitos fica na seção "#### Habilidades", com os efeitos passivos primeiro, depois os ativos por Custo de Ações, do mais barato ao mais caro. A descrição geral, quando houver, vem logo abaixo do título da seção.
- O texto é escrito em segunda pessoa, e "você" é o monstro.
- Todo Ataque é um efeito ativo. Um Ataque diz se é Físico ou Mágico e se é Corpo a Corpo ou à Distância, e diz o dano de uma só vez, como em "Grau 4 + 12 de Dano de Impacto".
- Salvaguardas são escritas como "Salvaguarda de Atributo", sem a CD, que é a do campo CD da ficha, e a descrição diz o que acontece em caso de falha e de sucesso.
- Um monstro tem 3 Ações, uma Ação Bônus e uma Reação por Rodada, como um PDJ, a não ser que a ficha diga o contrário. Os Ataques dele sofrem as Penalidades de Ataque (Capítulo 1.6): a primeira (-5) deixa de valer no NV 14, e a segunda (-10) é reduzida para -5 no NV 17. Um Conjurador puro mantém as duas Penalidades em qualquer NV. A Tabela 2 e a conferência do Balanceamento já consideram essa progressão.
- Uma Habilidade pode causar várias instâncias de dano com um único Teste de Ataque, como em "causa 3 instâncias de Grau 6 + 20 de Dano Cortante". Todas acertam ou erram juntas, e cada uma paga a Resistência. Do NV 26 em diante, espera-se que o monstro cause 4 instâncias por Turno, por exemplo, uma Habilidade de Duas Ações com 3 instâncias e uma de Uma Ação com 1 instância.
- O Limite de Usos de um efeito é medido apenas pelas vezes que ele será usado em um Encontro (4 Rodadas). Efeitos que gastam Mana não passam dos PMs da ficha.
- Magias do monstro são Habilidades próprias (veja "Magias como Habilidades").

### Dano e Cura

- O dano é escrito pelo Grau, pelo BD e pelo tipo, como em "Grau 5 + 20 de Dano Cortante". Ao contrário das Magias de PDJs, o BD dos monstros é sempre escrito, para que o Mestre possa conferir o dano. Dano Contínuo, Regeneração e cura seguem o mesmo formato. O BD vem das Escalas ocultas do monstro (Balanceamento de PDJs e Monstros, seção 4) e já entra no número escrito.
- O dano de uma instância nunca passa do Teto por instância da Tabela 3 do Balanceamento de PDJs e Monstros, para que ela não chegue perto da Morte Direta.
- Dano que ignora Resistências ou que não permite Salvaguarda é medido sem a subtração de R ou sem o fator de Salvaguarda, respectivamente.

### Magias como Habilidades

Monstros não conjuram Magias da lista do Capítulo 6. Cada Magia que um monstro usa é uma Habilidade própria, uma cópia da Magia com as Metamagias que ele usa já embutidas nos números finais. Assim o Mestre não precisa consultar a lista de Magias.

- O custo de Mana é o custo final, com as Metamagias já somadas, e conta para os PMs da ficha.
- O dano é escrito como Grau + BD. As Escalas ocultas também se aplicam às Habilidades de Mana, usando o Atributo de conjuração correspondente (Arcano, Vínculo ou Carisma). O monstro ignora os requisitos de Atributo da Magia.
- A Habilidade repete todas as regras da Magia, sem a referência à lista.

Exemplo, uma Bola de Fogo de um monstro de NV 10 com Aumento de Grau e Aumento de Área já aplicados (5 + 1 + 3 = 9 PMs):

```
- **Bola de Fogo** (Ativa | Custo de Ações: duas Ações | Custo de Mana: 9 PMs | Alcance: 45 metros | Alvo: criaturas em uma Esfera de 7,5 metros de raio | Duração: Instantânea): você arremessa uma bola de fogo que explode no local do impacto, causando Grau 6 + 20 de Dano Ígneo a todas as criaturas na área. Elas fazem uma Salvaguarda de Destreza. Em caso de sucesso, recebem metade do dano.
```

### Controle e Efeitos Especiais

Condições aplicadas a PDJs, voo, Invisibilidade, teletransporte, Reações extras e Imunidades a Ataques têm um preço em porcentagem (seção 5 do Balanceamento de PDJs e Monstros). O Mestre limita o total de controle a +50% e o de efeitos especiais a +30%.

## Espólios

Os Espólios são o que o monstro deixa ao ser derrotado. A seção "#### Espólios" é omitida se o monstro não deixa nada, como um Zumbi, que não carrega nada de valor. Ela é dividida em dois itens: Materiais e Tesouros. Um dos dois pode ser omitido se o monstro não deixar aquele tipo. Os Espólios não entram na conferência de balanceamento.

|Campo|Preenchimento|
|---|---|
|Materiais|Itens usados para criar outros itens. Podem ser ingredientes, que servem para preparar refeições (Capítulo 7), ou materiais de confecção, como Pedras de Aprimoramento e outros itens relevantes para criar equipamentos e itens consumíveis. Cada material é listado pelo nome, com a quantidade quando houver mais de um.|
|Tesouros|Tudo o que não é um material: equipamentos, ouro, joias, itens consumíveis e o que mais fizer sentido para o monstro. Equipamentos listam o item do Capítulo 4, e moedas listam o valor. Um monstro que usa uma Arma ou Armadura na ficha costuma deixar aquele equipamento como Tesouro.|

Quando um item não cai sempre, a condição é escrita ao lado do nome, como em "Arco Curto (se o Disparo Certeiro não foi usado)". Sem condição, o item sempre cai. O Mestre pode alterar os Espólios livremente.

## Variantes

Um monstro pode ter Variantes: versões diferentes do mesmo monstro, como um Esqueleto que usa espada e escudo em vez de arco. Elas ficam na seção "#### Variantes" da ficha do monstro base, cada uma com um título "##### Nome da Variante", e não aparecem na tabela-índice nem têm ficha própria.

- Uma Variante só escreve o que muda. O resto é herdado do monstro base, incluindo o NV, o Papel e as Habilidades que não forem substituídas.
- O campo Mudanças lista os campos da ficha que mudam, na mesma notação (CA, PVs, BA, Deslocamento, Resistências e outros).
- Os efeitos novos ou alterados são listados como na seção "#### Habilidades". Um efeito que troca outro termina a descrição com "Substitui" e o nome do efeito base.
- O campo Espólios, quando existir, substitui os Espólios do monstro base. Se for omitido, a Variante deixa os mesmos.
- Cada Variante passa pela conferência de balanceamento como se fosse um monstro completo, e o Índice de Poder dela deve ficar entre 0,8 e 1,25 nos NVs 1/8 a 20, ou entre 0,9 e 1,1 nos NVs 21 a 30. Se o NV mudar, ela deixa de ser uma Variante e passa a ser outro monstro.

## Criaturas Lendárias

Ser Lendário não é uma característica da ficha, e sim uma regra geral: qualquer monstro pode ser uma Criatura Lendária, bastando que o Mestre queira. A ficha do monstro continua sendo a mesma, e o Mestre aplica o seguinte na hora do Encontro. Uma Criatura Lendária vale 2 (Muito Difícil) para um grupo do mesmo NV, o equivalente a quatro Encontros medianos.

- Os PVs e os PMs do monstro são dobrados.
- Ela tem uma Reação a mais por Rodada.
- Ela tem um Turno adicional logo após o Turno de um dos PDJs, à escolha do Mestre, a cada Rodada.
- Em Encontros com Criaturas Lendárias, só se podem aplicar até 5 Metamagias em uma mesma Magia (Capítulo 6 - Magias).
- Para montar Encontros, uma Criatura Lendária vale 2 contra um grupo do mesmo NV (seção 8 do Balanceamento de PDJs e Monstros). Os PVs dobrados e o Turno adicional multiplicam o Poder por cerca de 4, e é por isso que ela conta como um Encontro Mortal.

## Servos e Capangas

Servos invocados por Magias e Habilidades (campo "Servo Invocado" do Layout de Magias) e capangas simples de um Encontro não precisam de uma ficha completa. Eles usam a ficha simplificada, que é uma tabela de estatísticas logo após o efeito que os cria, no mesmo formato das Magias do Capítulo 6. O preço do servo já é cobrado em Mana pela Magia que o cria, então ele não passa pela conferência.

|Estatística|Valor|
|---|---|
|Tamanho|Médio|
|Pontos de Vida|X|
|Classe de Armadura|X|
|Deslocamento|X metros|
|Atributos|Todos X|
|Dano|Grau X + Y de Dano Z por Ataque|

Servos duram 1 Encontro e agem logo após o Turno de quem os criou. Eles não têm Ação Bônus nem Reação. A quantidade de Ações por Turno é escrita na descrição da Magia.

## Organização dos Arquivos

Os monstros são separados em arquivos por Nível, apenas para organização. Os arquivos ficam na pasta "Criaturas" do Guia dos Monstros. O nome de cada arquivo segue o formato "Nível N", em que N é o NV do monstro, como em "Nível 5". Os monstros de NV fracionário (1/8, 1/4 e 1/2) ficam todos no arquivo "Nível 0". Cada monstro fica no arquivo do NV escrito na ficha, e não no NV de partida. Por isso, o Tipo e o Papel não são dados pelo arquivo e continuam escritos em cada ficha.

Cada arquivo começa com uma tabela-índice para consulta rápida, em ordem alfabética. No arquivo "Nível 0", a ordem é 1/8, 1/4 e 1/2, e em ordem alfabética dentro de cada NV. A tabela segue os mesmos formatos da ficha, e todos os monstros do arquivo devem aparecer nela. A coluna Tipo repete o campo da ficha, com mais de um Tipo separados por vírgula. Nenhuma pontuação interna de balanceamento aparece na tabela: o Mestre e os jogadores veem apenas o Nível.

|Monstro|Nível|Tamanho|Tipo|Papel|
|---|---|---|---|---|
|Nome do Monstro|N|Médio|Humanoide|Equilibrado|

Depois da tabela, as fichas seguem na mesma ordem dela, cada uma começando com o título "### Nome do Monstro".

## Exemplo

O monstro a seguir é o "Brutamontes" do Balanceamento de PDJs e Monstros (seção 7), escrito no layout. As estatísticas base são as do NV 5 da Tabela 1, e o Papel é Equilibrado. Como a Maçada é um Ataque de Uma Ação, ele ataca 3 vezes por Rodada, e o dano por instância é o da coluna de 3 Ataques da Tabela 3 (19), escrito como Grau 6 + 12. O BD 12 vem de uma Escala A oculta em Força 6, que também dá o BA 17 e a CA 21 da tabela. As Escalas não aparecem na ficha. As Salvaguardas são o Modificador + BP 7.

```
### Brutamontes

Um gigante de pele grossa, que arrasta uma maça maior que um homem.

**Nível**: 5 | **Tamanho**: Grande | **Tipo**: Humanoide | **Papel**: Equilibrado

**CA**: 21 | **PVs**: 420 | **PMs**: - | **BA**: 17 | **CD**: 19 | **Deslocamento**: 9 metros | **Iniciativa**: +0

| Atributo     | Constituição | Sabedoria | Força | Destreza | Arcano | Vínculo | Carisma |
| ------------ | ------------ | --------- | ----- | -------- | ------ | ------- | ------- |
| Valor        | 5            | -1        | 6     | 0        | -3     | 0       | -2      |
| Modificador  | +2           | -1        | +3    | 0        | -2     | 0       | -1      |
| Salvaguarda  | +9           | +6        | +10   | +7       | +5     | +7      | +6      |

**Perícias**: Atletismo +10; Intimidação +6 | **Idiomas**: Comum, Orquídeo

#### Habilidades

- **Maçada** (Ativa | Custo de Ações: uma Ação | Alcance: 1,5 metros | Alvo: uma criatura): você realiza um Ataque Físico Corpo a Corpo. Se acertar, o alvo recebe Grau 6 + 12 de Dano de Impacto.
```

## Lista de Conferência

Antes de dar um monstro por terminado, confira:

- O NV da ficha é o NV final da conferência, e não o de partida, e o Índice de Poder está entre 0,8 e 1,25 nos NVs 1/8 a 20, ou entre 0,9 e 1,1 nos NVs 21 a 30.
- O BD escrito vem da soma das Escalas ocultas (Tabela 5), distribuídas entre Atributos diferentes; monstros fracionários usam BD 0 e não têm Escalas. O BA e a CA usam os degraus de Escala do maior Atributo ligado a uma Escala e batem com a Tabela 1, ou o desvio está contabilizado na conferência.
- A CA, o BA, a CD e os PVs batem com a Tabela 1 (e com o Papel), ou o desvio está contabilizado no Fator de Defesa ou no Fator de Extras.
- Cada Salvaguarda é o Modificador do Atributo + BP (Nível + 2, ou 2 nos NVs fracionários), e a média dos Modificadores bate com o Mod. médio da Tabela 1, ou o desvio está no Fator de Defesa.
- Imunidades a tipos de dano são raras e só aparecem quando a natureza do monstro exige. Na dúvida, o monstro tem uma Resistência.
- Nenhuma instância de dano passa do teto por instância (Tabela 3), e a razão entre PVs e dano não passa de 2 para cima nem para baixo.
- Nenhuma Resistência passa da faixa Média da Tabela 6, e nenhuma vem de Escalas.
- Controle soma no máximo +50% e efeitos especiais, no máximo +30%.
- Os custos de Mana de um Encontro não passam dos PMs da ficha, e cada Magia do monstro é uma Habilidade com o custo final.
- Cada Variante tem Índice de Poder entre 0,8 e 1,25 nos NVs 1/8 a 20, ou entre 0,9 e 1,1 nos NVs 21 a 30, calculado como um monstro completo, e mantém o mesmo NV do monstro base.
- Os campos que o monstro não utiliza foram omitidos (incluindo "#### Espólios" e "#### Variantes", quando não houver), e os valores estão escritos já somados (CA, BA, CD, PVs e PMs).
- O monstro está no arquivo "Nível N" do NV da ficha (o NV fracionário vai para o "Nível 0"), e a tabela-índice do arquivo está atualizada, em ordem alfabética, sem nenhuma pontuação interna.