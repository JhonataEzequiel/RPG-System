Este documento reúne as mudanças discutidas na revisão das Raças e na reescrita da escala numérica do sistema. Cada seção diz o que foi decidido, o que ainda é só sugestão e quais arquivos são afetados.

Legenda: **[Decidido]** foi aprovado por você. **[Sugestão]** foi proposto, mas ainda não confirmado. **[Aberto]** depende de uma decisão sua.

## 1. Escala de dano das Armas e Escalas

### 1.1 Proposta 1: upgrades de Arma com aumento fixo [Decidido]

- O Dano Base da Arma deixa de ser multiplicado pelo Nível dela.
- Cada upgrade concede um aumento fixo no Dano Base. O exemplo discutido foi +50% por upgrade.
- Dano Base no NV 1: entre 6 e 15, a depender do custo de Vigor e do tipo da Arma (leve, média ou pesada). Os valores podem ser ajustados.
- [Aberto] Definir se o +50% é sobre o Dano Base do NV 1 (linear) ou composto sobre o valor anterior. Todos os cálculos abaixo supõem linear: Dano Base = Base do NV 1 x (1 + 0,5 x upgrades). Em uma Arma NV 10, com 9 upgrades, isso dá 5,5 vezes a Base. Composto, daria cerca de 38 vezes, o que anula o objetivo.

### 1.2 Proposta 2: Escalas só em valores pares de Atributo [Decidido]

- A Escala concede +1 x fator da letra a cada valor par do Atributo (E = 1, D = 2, C = 3, B = 4, A = 5, S = 6).
- Exemplo: uma Escala S com Atributo 10 concede 6 x 5 = 30 de dano, metade do que concede hoje (60).
- Justificativa dos valores ímpares: eles continuam úteis pelo Dado do Atributo, pelos requisitos de Habilidades, itens e Magias e pelos usos próprios de cada Atributo (Evasão, Guarda, PVs, PMs).

### 1.3 Resultado para a Espada Longa no Nível 20

Premissas: 2 Escalas S, Atributo 10 nos dois, Dano Base 8 no NV 1 e 3 de Vigor por Ataque.

||Dano Base|Escalas|Dano por Ataque|
|---|---|---|---|
|Atual|8 x 10 = 80|2 x 60 = 120|(80 + 120) x 1,5 = 300|
|Propostas 1 + 2|8 x 5,5 = 44|2 x 30 = 60|(44 + 60) x 1,5 = 156|

Dano por Ataque ao longo dos Níveis (Escala na letra máxima permitida pelo Nível da Arma, Atributo no Limite):

|Nível do personagem|1|5|9|13|17|20|
|---|---|---|---|---|---|---|
|Atual|21|66|123|192|258|300|
|Propostas 1 + 2|15|36|63|96|135|156|
|Redução|-29%|-45%|-49%|-50%|-48%|-48%|

### 1.4 Arquivos afetados

- **Custo de Moedas**: seções 3.1, 3.2, 3.3 e 3.3.1 (Dano Base, Escalas, aprimoramento e "O Nível da Arma multiplica o Dano Base"). Também precisa de revisão: o preço do Dano Base (1 PO 5 PP por ponto) e os preços das Escalas, que foram pensados para o modelo antigo.
- **Custos de Mana**: seção "Escalas e Dano Mágico" (mesma regra de Escalas pares para as Escalas de conjuração).
- **Layout de Magias**: apenas se a definição de X mudar.
- **Capítulo 4 - Equipamentos** e **Capítulo 6 - Magias**: ainda não foram revistos.
- [Aberto] Armaduras e Escudos: hoje o Nível multiplica o Bloqueio base (Custo de Moedas, seções 4.3 e 5.2). Para ficar coerente com a Proposta 1, decidir se eles também passam a ter aumento fixo por upgrade e se as Escalas de Armadura também usam só valores pares.

## 2. Equilíbrio entre PVs, Bloqueio e dano

### 2.1 Modelo usado

- Dano por Ataque: 139 (Espada Longa, Nível 20), 2 Ataques por Rodada, duelo de 4 Rodadas contra outro jogador.
- O Bloqueio é um valor fixo subtraído de cada instância de dano. Logo, Y = 8 x (139 - Z), em que Y são os PVs Máximos e Z o Bloqueio.
- Sem Bloqueio, seriam 1112 PVs no Nível 20, ou cerca de 56 por Nível.

| Mitigação (X) | Bloqueio (Z) | PVs Máximos (Y) | PVs por NV | Multiplicador |
| ------------- | ------------ | --------------- | ---------- | ------------- |
| 30%           | 42           | 778             | 39         | x1,43         |
| 40%           | 56           | 667             | 33         | x1,67         |
| 50%           | 70           | 556             | 28         | x2,00         |
| 60%           | 83           | 445             | 22         | x2,50         |

### 2.2 Sugestão [Sugestão]

- X de cerca de 40%, ou seja, Z de cerca de 62 e Y de cerca de 560 PVs Máximos no Nível 20.
- O multiplicador de PVs passa de x5 para **x2**, que continua sendo um inteiro.
- O Bloqueio de 62 é alcançável: uma Armadura de Bloqueio base 6 no NV 10 dá 33, e uma Escala S com Atributo 10 soma 30.
- Observação: o multiplicador x2 supõe um guerreiro d8 com Constituição 10. Os cálculos usaram cerca de 290 pontos antes do multiplicador no Nível 20, contando os pontos retroativos da Constituição.

### 2.3 Arquivos afetados caso o x5 mude para x2 [Aberto]

- **Capítulo 2 - Criação de personagens**: PVs Máximos iniciais "(dado + Constituição) x 5" e a Dado de Vida.
- **Capítulo 2.1 - Evoluindo de Nível**: PVs adicionais "multiplicado por 5" e Pontos retroativos (5 PVs por ponto de Constituição).
- **Capítulo 1.11 - Descansos**: Dado de Vida recupera "5 vezes o valor do dado".
- **Revenã**: "Corpo Decaído" cita "antes de multiplicar por 5".
- **Custo de PHs**: "+5 PVs Máximos" (0,15 PH) e "+5 PVs Máximos por Nível" (1 PH).
- **Custos de Mana**, **Custo de Moedas** e **Custo de PHs**: todas as tabelas usam "5 de dano", "5 PVs" e "5 de Bloqueio" como unidade. Elas precisam ser recalculadas se a escala mudar, e talvez o "5" vire outro valor.
- Bloqueios vindos de Habilidades e Raças, como o Casco do Tártaro (10 x Nível) e a Joia Bruta do Anão (dobro do Nível), precisam ser reavaliados para o novo patamar.

## 3. Evasão [Aberto]

Hoje: Evasão = 4 + Destreza + Outros.

Problema: o Teste de Ataque soma o Bônus de Proficiência (que sobe 1 por Nível) e o Dado do Atributo cresce com o Nível, enquanto a Evasão só cresce com a Destreza (máximo 10). Já no Nível 5, um atacante sempre acerta Evasão máxima.

Sugestão: **Evasão = 4 + Destreza + Bônus de Proficiência (Treinado) + Outros.**

- A chance de acerto contra Destreza máxima fica entre 46% e 58% em todos os Níveis, em vez de 92% a 100%.
- A dualidade entre personagem evasivo e personagem com muito Bloqueio continua, porque a diferença entre Destreza 0 e Destreza 10 permanece de cerca de 45 a 50 pontos percentuais de chance de ser atingido.
- Os nomes Evasão e Bloqueio são mantidos. "Resistência" costuma significar "metade do dano" em outros jogos, e a Evasão funciona como CD de um Teste.
- Alternativa deixada de lado por enquanto: tornar a Evasão uma Proficiência com graus.

Arquivos afetados: Capítulo 1.6 (fórmula de Evasão) e Capítulo 1.12 (Incapacitado, que já define Evasão 0, sem mudança). Raça Halfling (Agilidade nos Pés, +1 de Evasão), Custo de PHs (+1 de Evasão) e Custo de Moedas (tabela de preço de Evasão e penalidade de Evasão das Armaduras) precisam ser revistos.

## 4. Mecânicas adiadas

Estas mecânicas foram citadas, mas você pediu para tratá-las depois. Elas dependem da nova escala: Ataque Crítico (10 x Nível), Guarda (Força x Nível), Casco do Tártaro, Joia Bruta do Anão, o Dano de queda e o Sangramento.

## 5. Tipos de ação [Sugestão]

Ideia: criar categorias de atividade, como a "move action" do Pathfinder 2e, para que as regras fiquem mais claras.

- A palavra "Ação" já está ocupada por Ação Livre, então a categoria precisa de outro nome.
- Esboço inicial: Movimentação, Ataque, Conjuração, Interação e Defesa (Guarda).
- A categoria entraria como campo no Layout de Habilidades, logo depois do tipo, por exemplo `(Ativa | Movimentação | Custo de Vigor: 1)`.
- É preciso definir "atividade", que hoje é usada de forma solta.
- Benefício imediato: "Invisível" (que lista Andar, Correr, Desengajar e Esgueirar) e "Desencaixar" (que diz "Ações Livres ou Andar") ficariam mais curtos.

Arquivos afetados:

- Capítulo 1 (Introdução), 1.5, 1.6, 1.8, 1.10, 1.11, 1.12 e 1.14.
- Layout de Habilidades e Layout de Magias.
- Custo de PHs, Custos de Mana e Custo de Moedas, só se a categoria afetar preço (hoje eles só citam Ação Livre como desconto).
- Raças: Gama, Anão, Elfo (Teletransporte Curto), Okuri (Seguidor), Revenã (Desencaixar), Tártaro (Soltar e Colocar Casco), Gnomo (Alternar Forma) e Halfling (Desvio Rápido).
- Capítulos 4 a 7: ainda não revistos.

## 6. Capitalização de nomes de Condições [Decidido]

Regra: o nome da Condição em si é capitalizado ("estar Amedrontado 1", "ficar Furtivo"), mas verbos e palavras derivadas ficam em minúscula ("amedrontou", "encantou", "morre", "morreu", "amedrontamento").

Ocorrências encontradas no projeto:

- **Capítulo 1.12 - Condições**: "Morre" (4 vezes), "Morreu", "Amedrontou", "Amedrontamento", "Encantou" (3 vezes) e "Encantamento" (3 vezes).
- **Capítulo 1.1 - Vida**: "Morre" (1 vez).
- **Custos de Mana**: "Criatura Morta" (3 vezes).

Pontos a decidir [Aberto]:

- **Exaustão**: aparece em 1.12, 1.11, Custo de PHs e Custos de Mana, quase sempre em "Valor de Exaustão". Se for um termo do sistema, "Valor de Exaustão" continua capitalizado, e "exaustão" avulsa fica em minúscula.
- **Encantamento**: a tabela do 1.12 usa "Valor de Encantamento". Decidir se é termo do sistema ou derivado.
- **Criatura Morta**: decidir se "Morta" (feminino de Morto) continua capitalizado, por ser a Condição, ou vira "morta".

## 7. Novo capítulo 1.16 - Tipos de Criatura [Sugestão]

- Motivo: "Morto-Vivo" (Revenã) é usado sem definição, e os documentos de custo falam em "tipo de Criatura".
- A tabela de Idiomas já sugere vários tipos: Fada, Planta, Ínfero, Dracônico e Celestial.
- O capítulo precisaria definir: que Raça e tipo de Criatura são coisas distintas, a lista de tipos e se uma Criatura pode ter mais de um tipo.

## 8. Padronizações

- **Bônus de Teste** [Decidido para o texto atual]: usar a forma completa "Bônus de Teste +X" em vez de "+X". Os arquivos de Raças já foram ajustados.
- **Atalho "+X em Testes"** [Aberto]: se quiser aceitar a forma curta, adicionar ao 1.5 uma regra do tipo: "Quando uma regra concede ou impõe +X ou -X em Testes, Ataques, Salvaguardas ou Perícias, sem citar outro valor, isso é um Bônus de Teste." Lembrar que "+1 de Evasão", "+5 de dano" e "+1,5 metro de Deslocamento" não são Bônus de Teste. Os documentos de custo hoje misturam as duas formas ("+1 de Bônus de Teste em Ataques" e "+1 em Teste de Perícia").
- **Citar Habilidades** [Sugestão, já aplicada nos arquivos de Raças]: sempre `a Habilidade "Nome"`, com aspas. Nomes de efeitos dentro da própria Habilidade ficam sem aspas.
- **Dano adicional** [Sugestão, já aplicada em Praga]: especificar "Bônus de Dano" quando o dano adicional não afetar o Dano Base, porque o Dano Base é multiplicado por (Vigor ÷ 2) e o Bônus de Dano não.
- **Títulos das Raças** [Decidido]: Procedências usam `###` e as Habilidades delas `####`, sob `## Procedências`. Raças sem Procedência usam `## Habilidades de Raça` e `###` para as Habilidades.

## 9. Pendências nas Raças

- **Revenã Esqueleto, Desencaixar**: o texto diz que, se uma parte desencaixada receber dano, você não o recebe, mas depois diz que receber dano "em todos os seus membros" reduz seus PVs Máximos pela metade. Como as partes desencaixadas nunca passam dano ao corpo, não fica claro quando a segunda condição acontece. Definir o gatilho.
- **Revenã Zumbi, Regeneração dos Mortos**: o nome pode ser confundido com a Regeneração do 1.7. Considerar renomear.
- **Humano**: a Habilidade "Versatilidade Inata" hoje não faz nada, porque o Capítulo 2 já permite escolher qualquer Habilidade. Definir o que significa "não importando o custo".
- **Custo de PH das Raças**: as sugestões de ajuste feitas na conversa anterior (Gnomo Feérico, Gnomo da Natureza, Halfling, Okuri, Revenã, Siderium e Tártaro) ficaram para você aplicar. Antes de aplicá-las, vale esperar a decisão da seção 2, porque o custo de PVs e de Bloqueio muda junto com a escala.
- **Desvio Rápido**: o custo de Mana ficou em 2 PMs, e o desconto de Mana no Custo de PHs (1/20 por PM) pode afetar o preço final da Habilidade.