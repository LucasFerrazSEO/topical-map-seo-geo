[Sumário](README.md) · [Anterior](06-geo-layer.md) · [Próximo](08-measurement-and-maintenance.md) · [English](../en/07-priority-and-publishing.md)

# Prioridade e publicação

Publique primeiro as páginas que estão perto da receita do negócio e que você já consegue escrever com informação própria. As outras vêm depois, em grupos pequenos, e cada grupo entra no ar com os links prontos.

Este repositório não traz fórmula de pontuação. Uma fórmula com pesos parece precisa, mas alguém escolheu os pesos. Uma conversa curta com o dono do negócio, anotada no mapa, é mais fácil de conferir.

## Quatro perguntas que definem a ordem

| # | Pergunta | Onde a resposta entra |
|---|---|---|
| 1 | Se esta página funcionar, o negócio ganha com ela diretamente? | `business_value` |
| 2 | Outra página depende desta para fazer sentido? | `priority` |
| 3 | O unique input (o que a página tem e os resultados atuais não têm) já existe ou alguém ainda precisa produzi-lo? | `priority` e `unique_input` |
| 4 | Quanto trabalho ela dá? | `priority` |

### Valor para o negócio

Use `high` para a página que vende ou agenda, `medium` para a que ajuda o leitor a decidir e `low` para a que ajuda sem caminho direto até a receita. Valor baixo não é sinônimo de inútil. Na [clínica odontológica](../../examples/dental-clinic/README.md) (em inglês), a página sobre cuidados depois de uma extração tem valor baixo e prioridade 2, porque os pacientes ligam para perguntar sobre isso e o texto já existe em papel.

### Dependência

Algumas páginas só funcionam depois de outras. Uma comparação entre implante e ponte envia o leitor para a página de implantes, então a página de implantes vem antes dela ou junto com ela. Uma página de pagamento que recebe link de todos os tratamentos também vem cedo.

### Informação própria disponível

A página com o unique input pronto pode começar hoje. Se ela depende de fotos, de uma tabela de preços ou de uma entrevista, marque a data dessa tarefa antes de marcar a data da página. Sem esse material, o rascunho vai repetir o que os resultados atuais já dizem.

### Esforço

Entre duas páginas de valor parecido, comece pela que dá menos trabalho. Uma página existente com a decisão `improve` (melhorar) muitas vezes se encaixa aqui, porque a URL já existe e pode já ter leitores.

## Como preencher os campos

| Campo | Valores | Como usar |
|---|---|---|
| `priority` | 1 a 5 | 1 é a primeira. Várias páginas podem ter o mesmo número |
| `business_value` | `high`, `medium`, `low` | Descreve o negócio e só muda quando o negócio muda |
| `status` | `planned`, `briefed`, `drafted`, `published` | Descreve o trabalho e muda toda semana |

Mantenha valor e prioridade separados. Na clínica, a página de emergência e a de alinhadores transparentes têm valor alto. A primeira tem prioridade 1 e a segunda tem prioridade 2, porque a clínica precisa corrigir o horário de funcionamento antes de qualquer outra coisa.

```json
{
  "id": "after-extraction",
  "business_value": "low",
  "priority": 2,
  "status": "planned"
}
```

Se a maior parte das páginas tem prioridade 1, a ordem ainda não foi decidida. O validador não confere isso.

## Publique em grupos já ligados por links

Um grupo é um conjunto de páginas em que cada uma tem um caminho de entrada e um caminho de saída no dia em que vai ao ar. O Google diz que toda página importante para você deve receber link de pelo menos uma outra página do seu site ([EV-05](../../data/EVIDENCE.md#ev-05), em inglês). Publicar em grupos facilita cumprir essa orientação.

O primeiro grupo da clínica teria estas quatro páginas.

1. a página inicial, melhorada, com links para as páginas novas;
2. a página de implantes;
3. a página de emergência, com a antiga página de sábado redirecionada para ela;
4. a página de convênios e pagamento.

A página de alinhadores e as páginas de apoio vêm nos grupos seguintes, cada página de apoio junto com a página para a qual ela leva ou depois dela.

Antes de publicar um grupo, confira quatro pontos.

- **Caminho de entrada:** pelo menos uma página publicada tem link para cada página nova;
- **Caminho de saída:** nenhum link aponta para uma página que ainda não está no ar, e esse link entra quando a página for publicada;
- **Fusões:** a URL antiga redireciona para a página que absorveu o conteúdo dela;
- **Mapa:** `status` e `url` estão atualizados.

O validador confere os links entre os nós do mapa, mas não sabe o que está no ar. Um link para uma página ainda em `planned` passa, então o segundo item precisa ser conferido por uma pessoa.

## Por que não publicar centenas de páginas de uma vez

O Google não informa um número de páginas que transforme um site em problema. A política dele sobre abuso de conteúdo em escala (scaled content abuse) fala de muitas páginas geradas com o objetivo principal de manipular posições e sem ajudar os usuários, não importa como foram criadas ([EV-03](../../data/EVIDENCE.md#ev-03)). Criar conteúdo separado para cada variação de uma busca com esse objetivo, inclusive as buscas de fan-out (as relacionadas que um sistema com IA executa para montar uma resposta), cai na mesma política ([EV-02](../../data/EVIDENCE.md#ev-02)).

O que decide, portanto, é o propósito. Um catálogo com centenas de produtos reais pode precisar de centenas de páginas. Uma clínica com um só endereço e centenas de páginas sobre cidades vizinhas tem outra explicação a dar.

Mesmo quando todas as páginas são legítimas, grupos pequenos têm vantagens práticas.

- **Revisão:** uma pessoa consegue ler dez páginas com atenção;
- **Aprendizado:** as perguntas que o primeiro grupo não respondeu melhoram o seguinte;
- **Correção:** um erro no modelo aparece em dez páginas e é corrigido em dez páginas;
- **Medição:** com menos mudanças no mesmo dia, fica mais fácil saber o que você está observando.

## Erros comuns

- **Ordenar só pelo volume de busca:** a página com mais buscas pode trazer pessoas que nunca vão comprar;
- **Começar pelas páginas de apoio porque são mais fáceis de escrever:** elas não têm para onde enviar o leitor;
- **Publicar um grupo e deixar os links para depois:** esse depois raramente chega;
- **Deixar `improve` para o fim:** as páginas atuais continuam fracas enquanto as novas entram no ar;
- **Mudar a prioridade sem dizer por quê:** use o campo `reason`, e a próxima versão do mapa guarda a explicação.

## Próximo passo

Com o primeiro grupo no ar, o mapa começa a receber dados. O próximo capítulo mostra o que ler e quando.
