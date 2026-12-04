Este apêndice serve apenas para refazer as tabelas do documento Balanceamento de PDJs e Monstros caso uma premissa mude. Ele usa um PDJ típico, cujos valores no NV 1 e no NV 20 batem com a seção 2 do documento principal. Os números dos Níveis intermediários são médias suavizadas, sem os degraus dos Níveis em que se ganha 2 PAs. A tabela do PDJ típico está na seção 2.11 do documento principal.

## 1. PDJ típico, NV 1 a 20

- Âncoras do NV 1: PDJ médio com CA 18, BA 5 (BP 3 + duas Escalas D), 9 PVs e PMs (d8 e 2 de Constituição) e dano de 6,5 por acerto (Grau 3 e +2 de BD), ou 7,8 por Turno com 1,20 acertos. Usa-se 8 na conta dos PVs do monstro: 4 Rodadas x 4 PDJs x 8 = 128, arredondado para 130. O teto do NV 1 é CA 25 e BA 11, e o chão da CA é 10 (sem Armadura, o BP não entra). O monstro de NV 1 tem CA 13 e BA 10, para acertar 65% das vezes.
- PAs: PA = 6 + NV + ⌊NV/5⌋. No NV 20 são 30 PAs, divididos em três partes iguais (Constituição, Atributo da Arma e Atributo da Armadura).
- Degraus de Escala do PDJ típico: s = 1 + 4 x (NV - 1) / 19, de 1 (Atributo 2 no NV 1) a 5 (Atributo 10 no NV 20). Cada Escala avança s degraus, e o Modificador de Constituição também vale s.
- Postos das Escalas: a soma dos postos das Escalas da Arma vai de 2 (duas Escalas D) no NV 1 a 15 (três Escalas S) no NV 20, ou seja, 2 + 13 x (NV - 1) / 19. Na Armadura, vai de 2 a 10 (duas Escalas S), ou seja, 2 + 8 x (NV - 1) / 19.
- Tier dos itens: a coluna Tier do Item da tabela do PDJ típico dá o Grau da Arma. A Armadura típica tem 4 + 3 x (Tier - 3) / 7 de CA, a média entre uma Armadura barata e uma boa (4 no NV 1 e 7 no NV 20).
- PVs do PDJ: 8 + s + (NV - 1) x (4,5 + s).
- CA do PDJ: 10 + BP + Armadura + (1 + 6,5 x (NV - 1) / 19, das Escalas) + 3 x (NV - 1) / 19 (Habilidades).
- BA do PDJ: BP + 2 x s + 10 x (NV - 1) / 19 (Habilidades).
- Dano por acerto do PDJ (H): média do Grau do Tier + soma dos postos da Arma x s + 20 x (NV - 1) / 19 (Habilidades e outros bônus, em média). No NV 20 isso dá 16,5 + 75 + 20 = 111,5.
- Acertos por Rodada do PDJ: 1,2 + 0,75 x (NV - 1) / 19.
- R (Resistência Física típica): soma dos postos da Armadura x s.

## 2. PDJ típico, NV 21 a 30

Usa o PDJ do NV 20, com as fórmulas abaixo (ex = NV - 20).

- PAs: 30 + ex. Um terço dos PAs novos vai para cada parte: Constituição, Atributo da Arma e Atributo da Armadura.
- Escalas: sem teto. Cada ponto de Atributo na Arma vale +7,5 de BD (três Escalas S) e +1 de BA. Cada ponto na Armadura vale +5 de Resistência Física e +0,75 de CA.
- PVs do PDJ: 8 + c + (NV - 1) x (4,5 + c), com c = 5 + ex ÷ 6.
- Dano por acerto do PDJ (H): 16,5 + 75 + NV + 2,5 x ex. R: 50 + 1,67 x ex.
- CA do PDJ: 10 + BP + 7,5 + (7 + 0,3 x ex) + 0,15 x NV + 0,25 x ex.
- BA do PDJ: BP + 10 + (10 + 0,25 x ex) + 0,33 x ex.

|NV|PVs do PDJ|H|R|
|---|---|---|---|
|20|194|112|50|
|25|262|129|58|
|30|339|147|67|

## 3. Monstros

- N (dano líquido do monstro): 10% x 4 x PVs do PDJ. É o orçamento da Tabela 3.
- PVs do monstro: 4 Rodadas x 4 PDJs x acertos por Rodada x H (no NV 1, x 8), multiplicado pelo fator de salto: 1 até o NV 13, 1,08 no NV 14, diminuindo em 0,0133 por NV até 1 no NV 20.
- CA do monstro: BA do PDJ + 8. BA do monstro: CA do PDJ - 8. Assim os dois lados acertam 65% das vezes no primeiro Teste.
- Chances da Tabela 2: 0,65 no primeiro Teste. O segundo e o terceiro têm -0,25 e -0,50 (as Penalidades de -5 e -10, a 0,05 por ponto). Do NV 14 a primeira Penalidade some, e do NV 17 a segunda.
- CD: 8 + BP + (3 + 0,15 x NV), que falha cerca de 55% das vezes contra as Salvaguardas dos PDJs. A Salvaguarda média dos PDJs é BP + PA/6 - 4, arredondada. O Mod. médio da Tabela 1 é essa Salvaguarda menos o BP das Salvaguardas (Nível + 2, ou 2 nos NVs fracionários).
- Atributo típico: até o NV 19, o NV arredondado para cima ao par, de 2 a 20, com exceção do NV 1, que usa 1 (CA 13 pede Treino de CA 0 e nenhum degrau). Do NV 20 ao 30, o Atributo típico é 20. Os degraus de Escala são metade dele.
- Treino: Treino de BA = BA da Tabela 1 - BP - degraus de Escala. Treino de CA = CA da Tabela 1 - 10 - BP - degraus de Escala.
- BD máximo: número de Escalas x 5 x ⌈Atributo ÷ 2⌉. Até o NV 20 são 3 Escalas (3 x 5 x 10 = 150 no Atributo 20). Do NV 21 ao 30 são 4 Escalas (4 x 5 x 10 = 200).
- 4 instâncias: N ÷ (0,65 x 4) + R, que é N ÷ 2,6 + R.
- Teto: 1,5 x PVs do PDJ.
- Faixas de Resistência: 20%, 40%, 60% e 80% de H.
- Poder: PVs efetivos x dano líquido esperado por Rodada. O Poder de referência de cada NV é PVs da Tabela 1 x N da Tabela 3.

## 4. Cobertura das Resistências

A cobertura é a parte do dano dos PDJs que cada tipo atinge, usada na tabela de fatores da seção 5 do documento principal: todos os tipos 1,00; Dano Físico 0,60; Dano Mágico 0,35; um tipo de Dano Físico 0,25; um Dano Elemental 0,08; Luminoso ou Sombrio 0,05; Ácido, Venenoso, Psíquico ou Sanguíneo 0,03. O fator de uma Resistência é 1 ÷ (1 - cobertura x R/H), e o de uma Fraqueza é 1 ÷ (1 + cobertura x W/H).

## 5. Valor de Encontro

A Ameaça é w = raiz quadrada de (Poder ÷ 774), em que 774 é o Poder de um monstro de NV 1. O valor da seção 8 é w do monstro ÷ w do grupo x raiz de ((0,65 + 0,05 x Δ) ÷ (0,65 - 0,05 x Δ)), em que Δ é a diferença de NV, em média sobre os NVs 4 a 18. Com o Poder novo, os valores diferem em até 7% da tabela da seção 8, então ela foi mantida. Para os NVs 21 a 30, o método é o mesmo, com o Poder de cada NV (PVs x N) das Tabelas 1 e 3. A Ameaça nunca é mostrada ao Mestre nem aos jogadores, e por isso não aparece em nenhuma tabela do Guia dos Monstros.

A dificuldade de um Encontro é T = (soma dos valores)², porque um monstro a mais aumenta o dano e também o tempo para derrotar o conjunto. Isso dá T de 0,25 (Muito Fácil), 0,5 (Fácil), 1 (Mediano), 2 (Difícil) e 4 (Muito Difícil).