Toda instância de dano possui um tipo, que indica a natureza da agressão sofrida pelo alvo. Existem 12 tipos de dano, divididos entre Dano Físico e Dano Mágico.

## Fórmula de dano

Toda instância de dano tem um componente aleatório e pode ter um componente fixo. Ambos são valores definidos pela fonte do dano. O dano mínimo capaz de ser causado é 0. O componente aleatório é o resultado de uma rolagem de uma combinação de dados, enquanto o componente fixo é um número inteiro que é adicionado ao dano, comumente chamado de bônus de dano.

**Dano = componente aleatório + componente fixo**

## Tipos de dano

### Dano Físico

Dano Físico vem de ferimentos causados por forças ou elementos físicos e químicos. Existem 5 tipos de Dano Físico:

- **Dano Cortante**: causado por lâminas e outras bordas afiadas.
- **Dano Perfurante**: causado por elementos capazes de perfurar, como pontas e espinhos.
- **Dano de Impacto**: causado por uma força direta e contundente, que exerce pressão no local atingido.
- **Dano Ácido**: vem de itens, Magias e outros efeitos que utilizem algum agente corrosivo para causar dano.
- **Dano Venenoso**: focado em causar dano interno por meio de peçonhas e produtos químicos.

### Dano Mágico

Existem 7 tipos de Dano Mágico, causados por efeitos mágicos, como as próprias Magias que causam dano. Os Danos Ígneo, Elétrico e Gélido são chamados, em conjunto, de Dano Elemental e representam três elementos distintos da natureza.

- **Dano Ígneo**: representa o elemento fogo.
- **Dano Elétrico**: representa o elemento eletricidade.
- **Dano Gélido**: representa o elemento gelo.
- **Dano Luminoso**: representa a energia positiva e bondosa.
- **Dano Sombrio**: representa a energia negativa e maligna.
- **Dano Psíquico**: representa o dano mental infligido a um oponente.
- **Dano Sanguíneo**: afeta uma Criatura internamente, manipulando o sangue dela de diversas maneiras.

## Defesa

Toda Criatura possui um valor de Defesa individual para cada um dos 12 tipos de dano. Caso algum efeito influencie sua Defesa Física ou Mágica, ele influencia todas as Defesas Físicas ou todas as Defesas Mágicas, respectivamente. Quando você recebe dano, o valor da Defesa é subtraído do dano, e só então o resultado é descontado dos seus PVs.

Caso uma mesma instância de dano cause 2 tipos de dano diferentes (por exemplo, um golpe que cause Dano de Impacto e Dano Perfurante ao mesmo tempo), a Defesa em questão, seja Física ou Mágica, se aplica uma vez para cada tipo causado.

Na grande maioria das vezes você só precisa de preocupar com Defesa Física e Defesa Mágica num geral. Algumas Criaturas podem possuir uma ou outra Defesa individual com valores mais altos ou mais baixos.

### Defesas negativas

Ter um valor de Defesa negativo faz com que ele seja somado ao dano recebido, em vez de subtraído. Por exemplo, se você tiver -5 de Defesa Física e receber 10 de Dano de Impacto, o dano total recebido será de 15.

## Imunidades

Ser Imune a um determinado tipo de dano ou efeito faz com que você não seja mais afetado por ele. Em casos raros, Imunidades são ignoradas, e isso está explícito na descrição do efeito em questão.

## Absorção

Ser capaz de absorver um tipo de dano significa que, ao receber dano daquele tipo, você recuperará PVs em vez de perder PVs. A quantidade recuperada é a mesma que deveria ser perdida se você não tivesse a Absorção. A recuperação conta como uma instância de cura. Caso você tenha Absorção de um tipo de dano, sua Defesa àquele tipo de dano é anulada.

## Dano adicional

Sempre que um efeito conceder dano adicional a uma instância de dano, seja ele um aumento no componente aleatório (dados adicionais), seja no componente fixo (valores numéricos adicionais), e não especificar o tipo, você escolhe um dos tipos capazes de serem causados pela fonte do dano. A escolha é feita a cada instância de dano.

Caso o efeito especifique o tipo, restrinja as opções ou diga a quem cabe a escolha, o que ele determina prevalece. Alguns efeitos também podem repetir uma mesma instância de dano causada anteriormente. Caso isso aconteça, as escolhas feitas para a instância anterior valem para a repetida. Os efeitos que concedem dano adicional se acumulam entre si sem limite algum.