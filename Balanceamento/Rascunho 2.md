## Visão geral

O objetivo da reformulação é eliminar a multiplicação por Vigor ÷ 2 no dano, que inflava os números e adicionava uma conta desnecessária. O Vigor deixa de ser multiplicador de dano e passa a ser apenas um recurso de decisão. Em contrapartida, os Ataques deixam de exigir um Teste para acertar, e o crítico passa a depender da Postura do alvo.

Legenda de status:

- **Decidido**: conclusão fechada.
- **A confirmar**: sugestão minha que você ainda não validou explicitamente.
- **Em aberto**: depende de decisão ou de trabalho seu.

---

## 1. Dano

**Decidido**

- O dano de uma instância é **Dano Base + Bônus de Dano**, sem multiplicação por Vigor. O custo de Vigor de um Ataque deixa de influenciar o dano diretamente.
- Ordem de cálculo: soma-se Dano Base e Bônus de Dano, **subtrai-se o Bloqueio** do alvo (mínimo 0) e, **só então, aplica-se o crítico** (dobro).
- Ataque Crítico: **dobra o dano já reduzido pelos Bloqueios**. O dano adicional de 10 vezes o Nível deixa de existir.
- Morte direta: o limiar sobe de 2x para **3x os PVs Máximos**.

**A confirmar**

- O limiar de Morte direta é comparado ao dano final da instância, depois dos Bloqueios e do dobro do crítico. Falta definir se os PVs Temporários entram na conta.

**Em aberto**

- Escalas sem o multiplicador de Vigor: você vai reformular pessoalmente. Isso afeta Armas (Custo de Moedas), Magias (Dano Base X e a regra de Truque, que depende de "3 de Vigor ou mais" e "4 de Vigor ou mais") e o intervalo de Dano Base das Armas (4 a 6 no NV 1), que precisa ser recalibrado sem o fator Vigor ÷ 2.

---

## 2. Acertar Ataques: Precisão no lugar de Evasão

**Decidido**

- Ataques **não pedem mais Teste** para acertar. A Evasão deixa de existir.
- **Precisão = 7 + Bônus de Proficiência** no tipo de Ataque usado (Corpo a Corpo, à Distância, Desarmado ou Mágico). Ela independe de Atributos.
- Não há uma Proficiência separada em Precisão. Aumentar o grau da Proficiência no tipo de Ataque aumenta a Precisão.
- Um atacante Destreinado tem Precisão 7.
- Ataques Mágicos também usam Precisão e podem ser Desviados.
- Magias em Área: **cada alvo Desvia individualmente**. Isso substitui o Teste único contra a Evasão de cada alvo.

**A confirmar (regra de tradução dos efeitos legados)**

- Vantagem para atacar vira Desvantagem no Desviar do alvo, e Desvantagem para atacar vira Vantagem no Desviar.
- Bônus de Teste de ±N para acertar vira ±N na Precisão.

---

## 3. Desviar

**Decidido**

- Todos os personagens ganham a Reação **Desviar**, que custa **2 de Vigor**.
- Desviar é uma **Salvaguarda de Destreza**, com CD igual à **Precisão** do atacante. Se o defensor passar, o Ataque não acerta.
- Desviar tem **Proficiência própria**, com graus como a dos tipos de Ataque (Treinado, Especialista, Mestre e Lendário), e é precificada como a de Ataques.
- Um Ataque Desviado **não causa dano à Postura**.
- Uma criatura com a Postura quebrada (vulnerável a crítico) **não pode Desviar**.
- Armaduras pesadas impõem penalidades ao Desviar. Os valores ficam para o Capítulo 4.

**A confirmar**

- Os quatro graus de sucesso da Salvaguarda de Desviar. Sugestão: Sucesso Crítico causa dano à Postura do atacante, e Falha Crítica causa dano extra à Postura de quem falhou.
- A Guarda não se aplica a um Ataque que foi Desviado. A ordem natural é Desviar primeiro e Guarda depois, após ser atingido.

---

## 4. Graus de Proficiência

**Decidido**

- Cada grau acima de Treinado soma **+1** ao Bônus de Proficiência, em vez de +2.
- Nova fórmula: **Bônus de Proficiência = Nível + 2 + 1 x quantidade de graus acima de Treinado**.

|Grau|Bônus de Proficiência|
|---|---|
|Destreinado|0|
|Treinado|Nível + 2|
|Especialista|Nível + 3|
|Mestre|Nível + 4|
|Lendário|Nível + 5|

- O exemplo de Especialista em Intimidação do Capítulo 1.14 passa de 9 para 8.
- Os preços de aumentar um grau no Custo de PHs caem pela metade (veja a seção de arquivos afetados).

---

## 5. Postura

**Decidido**

- Todas as criaturas possuem **Postura**, um número que diminui conforme a criatura sofre Ataques.
- Ao chegar a 0, a criatura fica **vulnerável a um Ataque Crítico**.
- Ao receber o crítico, a Postura volta a 100%.
- A Postura de uma criatura no NV 1 é **30**.
- **Regeneração**: a Postura se regenera em X ao final da Rodada, independentemente de a criatura ter sofrido dano. X pode aumentar conforme algum parâmetro.
- A Postura Máxima pode aumentar com Armaduras e Habilidades.
- **Armaduras leves**: pouco Bloqueio e nenhum aumento de Postura.
- **Armaduras pesadas**: muito Bloqueio, aumento de Postura e penalidade ao Desviar.
- **Guarda**: reduz o dano à Postura pela metade, apenas na primeira Guarda de cada Rodada.
- O dano à Postura depende de um valor definido para cada Arma, dentro de uma faixa por categoria.

**A confirmar (valores sugeridos)**

|Categoria|Vigor|Postura por golpe (NV 1)|
|---|---|---|
|Leve|2|3 a 4|
|Média|3|6 a 8|
|Pesada|4|12 a 15|

- Preço: o mínimo da faixa não custa nada além do Dano Base, e cada ponto de Postura acima dele soma 1 PO. Alternativa: trocar Dano Base por Postura dentro da mesma categoria, com 1 ponto de Dano Base valendo cerca de 2 de Postura, sem alterar o preço.
- O dano à Postura é multiplicado pelo Nível da Arma, como o Dano Base.
- Postura Máxima por Nível: 30 x ⌈NV ÷ 2⌉ (exceção à Regra de Arredondamento).
- Regeneração: 10% da Postura Máxima por Rodada (3 no NV 1).
- A vulnerabilidade dura até o próximo Ataque contra a criatura.

**Em aberto**

- Valor final do X de regeneração, da Postura Máxima por Nível e do bônus de Postura das Armaduras (Capítulo 4).
- Se a Postura de PDJs entra em jogo, os inimigos poderão dar crítico neles. Vale testar a interação com a Morte direta.

---

## 6. Habilidade de Precisão para Armas pesadas

**Em aberto**

- Provavelmente **não é necessária** para o equilíbrio, pois a Postura superlinear já compensa o Vigor gasto.
- Se for mantida, o bônus deve ser reduzido para um quarto do Atributo da Escala, com máximo de +2 ou +3 de Precisão. Metade do Atributo chegaria a +5, o que equivale a toda a escala de graus.
- Definir se "Armas pesadas" corresponde ao Traço Pesada.

---

## 7. Arquivos afetados

### Já enviados

|Arquivo|O que muda|
|---|---|
|**Capítulo 1.1 - Vida**|Morte direta: limiar de 3x. Definir comparação com o dano final.|
|**Capítulo 1.4 - Atributos**|A descrição de Destreza cita "precisão em combate", mas a Precisão agora independe de Atributos. Rever o texto.|
|**Capítulo 1.5 - Interações com o mundo**|Tabela e fórmula dos graus de Proficiência (+1 por grau). Seção Críticos: Ataques deixam de ser Testes, e o crítico de Ataque passa a vir da Postura. Menções a "Bônus de Teste em Ataques". Pontos de Atuação e Vantagem aplicados a Ataques. Incluir Precisão e Proficiência em Desviar.|
|**Capítulo 1.6 - Combate**|Remover a Evasão. Reescrever Ataques e Tipos de Ataque (sem Teste, com Precisão). Nova Reação Desviar. Nova seção Postura. Magias em Área (cada alvo Desvia). Ataques de Oportunidade. Guarda (dano à Postura e interação com Desviar). Arremessar (supera a Evasão do alvo). Flanquear, Cobertura e Terreno Alto (Vantagem e Bônus de Teste para acertar). Fórmula de dano com a ordem Bloqueio e depois crítico.|
|**Capítulo 1.7 - Dano**|Ataques Críticos (dobro após os Bloqueios, sem os 10 x Nível). Ordem entre Bloqueios e crítico. Dano adicional (referência ao crítico).|
|**Capítulo 1.8 - Movimentação**|Desengajar e Ataques de Oportunidade: conferir a redação após a mudança nos Ataques.|
|**Capítulo 1.9 - Elementos do cenário**|Escuridão e Penumbra (Desvantagem e Bônus de Teste para acertar Ataques).|
|**Capítulo 1.10 - Pontos de Atuação**|Conferir se a Vantagem se aplica ao Desviar.|
|**Capítulo 1.12 - Condições**|Caído, Amedrontado e Furtivo (efeitos em Ataques). Incapacitado (Evasão 0 vira "não pode Desviar").|
|**Capítulo 1.14 - Perícias**|Exemplo de Intimidação (9 vira 8). Percepção Passiva cita "assim como a Evasão".|
|**Capítulo 2 - Criação de personagens**|Lista de Proficiências (incluir Desviar). Postura inicial. Graus de Proficiência.|
|**Capítulo 2.1 - Evoluindo de Nível**|"Aprendendo com os erros" (conferir a redação, já que Ataques não são mais Testes). Postura por Nível, se aplicável.|
|**Elfo**|Bem no Alvo (crítico com 4 ou mais) fica obsoleta e precisa ser substituída. Teletransporte Curto (Vantagem no próximo Ataque) precisa de tradução.|
|**Anão**|Joia Bruta e Guarda Gratuita: conferir a interação com o dano à Postura reduzido pela Guarda.|
|**Evolução de Nível e cálculo de XP**|"Aprendendo com os erros" duplicado. Postura de PDMs. Duração de 4 Rodadas do Encontro Moderado.|
|**Custos de Mana**|Fórmula do Dano Base X sem Vigor ÷ 2. Regra de Truque. Fator de efetividade (Ataque Mágico, Salvaguarda e Desviar). Preços de Bônus de Teste em Ataques, Evasão (inclusive de servos invocados) e "Sempre Falha/Sucesso em Ataques". Sucesso Crítico em Ataques (dano adicional de 10 x Nível). Magias em Área com Desviar.|
|**Custo de PHs**|Seção 1.2: preços de graus pela metade (Perícia 0,12 PH, tipo de Ataque 0,6 PH, Salvaguardas de um Atributo 0,15 PH, todas as Salvaguardas 1,05 PH) e texto "soma 2". Nova linha para Proficiência em Desviar. Evasão, Bônus de Teste em Ataques, dano em Ataques Críticos, "Sempre Falha/Sucesso em Ataques" e "Só vale com Vantagem".|
|**Custo de Moedas**|Tabela de Bônus de Teste de Ataque e Evasão (seção 1) e descontos de Evasão. Seção 3 (dano das Armas sem Vigor ÷ 2, intervalo de Dano Base, dano à Postura e seu preço, Escalas). Seção 4.2: penalidade de Evasão vira penalidade de Desviar, e bônus de Postura das Armaduras. Seção 5 (Guarda reforçada e Postura).|

### Provavelmente sem alteração

- Capítulo 1 (Introdução), 1.2, 1.3, 1.11, 1.13, 1.15, 2.2 e 3 (tabela de Raças).
- Cait-Sith e Gama: sem efeitos ligados a Evasão ou a Ataques como Teste.
- Layout de Habilidades e Layout de Magias: provavelmente sem alteração, a não ser que se decida criar campos novos (por exemplo, dano à Postura em Magias).

### Ainda não enviados (serão afetados)

- **Capítulo 4 - Equipamentos**: Armas (dano à Postura, Dano Base e Escalas), Armaduras (Postura e penalidade ao Desviar) e Escudos.
- **Capítulo 5 - Habilidades**: Habilidades que citam Evasão, Vantagem em Ataques, crítico ou Bônus de Teste em Ataques. Possível Habilidade de Precisão para Armas pesadas.
- **Capítulo 6 - Magias**: Ataques Mágicos com Precisão, Magias em Área com Desviar, Dano Base X e Truques.
- **Capítulo 7 e 8**: conferir menções a Evasão, Ataques e crítico.
- **Capítulo 9 - Glossário**: novos termos (Postura, Precisão, Desviar) e remoção da Evasão.