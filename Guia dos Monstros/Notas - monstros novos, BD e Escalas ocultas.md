Resumo da conversa de 03/12/2026. Serve de ponto de partida para retomar o assunto.

## 1. O que foi criado

Seis monstros novos, todos conferidos pelo Índice de Poder (faixa válida: 0,8 a 1,25):

| NV | Monstro | Arquivo | Papel | Índice | Observação |
|---|---|---|---|---|---|
| 1/8 | Goblin | Nível 0 | Canhão de Vidro | 1,18 | Adaga, Grau 2 + 0, 15 PVs |
| 1 | Lobo | Nível 1 | Equilibrado | 0,86 | 220 PVs (tabela: 210); Mordida derruba (Caído), uma vez por alvo |
| 2 | Orc | Nível 2 | Equilibrado | 1,16 | Machadada Grau 3 + 2; Grito de Guerra (Amedrontado) |
| 3 | Ogro | Nível 3 | Equilibrado | 0,98 | Clavada Grau 5 + 10, 1 Ataque de Três Ações, derruba |
| 4 | Aranha Gigante | Nível 4 | Controlador | 0,97 | Teia (Agarrado) e Mordida Venenosa (Atordoado); Grau 5 + 13 |
| 5 | Troll | Nível 5 | Equilibrado | 1,03 | Regeneração Grau 4 + 4 (470 PVs); Garras Grau 4 + 9; Fraqueza 5 a Ígneo e Ácido |

Pontos de atenção:

- No NV 1/8 o dano mínimo de 1 por instância pesa muito. Com Papel Equilibrado o Goblin passaria de 1,25, então ele é Canhão de Vidro.
- Os Modificadores de Atributo ficaram um pouco acima do Mod. médio da tabela. Isso já foi contado no Índice (cerca de +1% a +3%).
- Os Espólios (Pele de Lobo, Glândula de Veneno etc.) foram inventados e podem ser trocados.

## 2. Problema levantado

Os Atributos não influenciam o dano dos monstros, e não existe fórmula de BD para eles. Hoje o BD é só "o que sobra do orçamento de dano" (Grau + BD = dano por acerto da Tabela 2).

## 3. Primeira proposta (descartada por ser complexa)

BD = Atributo ofensivo × NV ÷ 3, arredondado para baixo, mínimo 0. Com limite de Atributo = (dano por acerto − 2,5) × 3 ÷ NV, por número de Ataques por Rodada (1, 2 ou 3):

| NV | 1 Ataque | 2 Ataques | 3 Ataques |
|---|---|---|---|
| 1 | 15 | 6 | 4 |
| 2 | 14 | 7 | 5 |
| 3 | 14 | 8 | 5 |
| 4 | 14 | 8 | 6 |
| 5 | 16 | 9 | 7 |

O limite existe porque o menor Grau (1, média 2,5) já soma ao BD. Se o BD sozinho passa do dano por acerto permitido, o monstro fica forte demais. Observação: o Orc (For 6) passava um ponto do limite de 3 Ataques (5), então For 5 seria mais limpo.

## 4. Proposta adotada: Escalas ocultas

Decisão do autor: monstros têm Escalas (D a S, até duas) como os PDJs. **Os jogadores e o Mestre nunca veem as Escalas**, só o BD pronto na ficha, como em "Golpe causa Grau 4 + 9".

**Fórmula proposta:** BD = (Atributo ÷ 2, arredondado para baixo) × (soma das duas Escalas, com D = 1, C = 2, B = 3, A = 4, S = 5).

Teste com os monstros criados (todos reproduzem o dano já escrito):

| Monstro | Atributo | Escalas | BD |
|---|---|---|---|
| Lobo | For 2 | D | 1 |
| Orc | For 6 | D | 3 |
| Ogro | For 10 | D + D | 10 |
| Aranha Gigante | For 10 | D + C | 15 |
| Troll | For 6 | D + C | 9 |

**Limitação:** duas Escalas não alcançam o dano dos Níveis altos. No NV 20, Atributo 20 com duas Escalas S dá BD máximo 100. Um monstro com 3 Ataques por Rodada precisa de cerca de 73, o de 2 Ataques de cerca de 93, e o de 1 Ataque de cerca de 152, que não fecha. Opções: terceira Escala oculta, ou multiplicador só para monstros de 1 Ataque acima do NV 15.

**BA e CA:** a ideia do autor era que as Escalas também influenciassem BA e CA. A recomendação foi manter ambos da Tabela 1, porque o BA já é cobrado à parte (0,05 de chance por ponto) e derivá-lo do Atributo contaria duas vezes. As Escalas serviriam só para o BD. **Esse ponto ainda precisa de decisão.**

## 5. Resistências

O autor quer evitar o cenário em que a Resistência anula o BD do jogador (na regra atual ela subtrai da instância inteira, mas o efeito sentido é o mesmo). Decisões e recomendações:

- Escalas de monstro **nunca concedem Resistência**.
- Defesa genérica vai em **PVs ou CA** (o Fator de Defesa da seção 4 já faz essa troca).
- Resistência só como identidade do monstro (Esqueleto resistente a Venenoso, Golem a Dano Físico), com **teto na faixa Média (40% do dano por acerto dos PDJs)**, para o jogador manter pelo menos 60% do golpe.
- Imunidades continuam raras.
- A Resistência dos PDJs continua subtraindo do dano dos monstros, e isso já está embutido nas tabelas (dano por acerto = orçamento + R).

## 6. Magias de monstros viram Habilidades

Monstros não conjuram Magias da lista. Cada efeito é uma **Habilidade própria**, cópia da Magia com as Metamagias já embutidas nos números finais (a depender do NV). O Mestre não precisa consultar a lista de Magias.

Consequências:

- O campo "BD de Magias" do Layout de Monstros deixa de ser necessário, porque todo dano vem escrito como Grau + BD.
- O custo de Mana da Habilidade é o custo final, e a conta de PMs por Encontro continua valendo.

## 7. Pendências

1. Confirmar a fórmula do BD por Escalas ocultas e resolver o problema dos Níveis altos (terceira Escala ou multiplicador).
2. Decidir se as Escalas influenciam BA e CA (recomendação: não).
3. Aplicar o teto de Resistência (faixa Média) no Layout de Monstros e nos documentos de balanceamento, inclusive o de monstros além do NV 20.
4. Remover "BD de Magias" do Layout e documentar o formato de Habilidade-Magia.
5. Reescrever as seis fichas com o BD derivado das Escalas (e ajustar o Orc para For 5 se a regra de limite de Atributo for mantida).
6. Fazer o Goblin usar um Atributo ofensivo menor, porque a fórmula por Escalas dá BD alto demais para ele.