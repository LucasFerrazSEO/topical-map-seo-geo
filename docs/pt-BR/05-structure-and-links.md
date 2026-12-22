[Sumário](README.md) · [Anterior](04-page-section-or-nothing.md) · [Próximo](06-geo-layer.md) · [English](../en/05-structure-and-links.md)

# Estrutura e links

Dê a cada página um papel, uma página mãe e uma busca de que ela seja dona. Depois ligue as páginas quando o leitor tiver um motivo para passar de uma à outra. Essa é a estrutura inteira de um topical map (mapa de tópicos). O resto deste capítulo explica cada escolha.

Os exemplos continuam com a Northside Rug Care, a empresa fictícia do [capítulo 2](02-before-the-map.md).

## Papel na hierarquia

O campo `type` diz o quanto a página é ampla.

| Tipo | Papel | Exemplo |
|---|---|---|
| `pillar` | Apresenta o assunto principal e leva às partes dele | Limpeza de tapetes em Chicago |
| `cluster` | Cobre uma parte que tem decisão própria | Limpeza de tapete de lã |
| `support` | Responde a uma pergunta mais específica | Mancha de vinho tinto em tapete de lã |

Um mapa pequeno pode ter um único pillar. O formato oferece três níveis, e um nível com uma só página pode ser desnecessário.

## Core e outer

O campo `section` diz o que a página faz pelo negócio. A seção core (principal) reúne os produtos, os serviços e as comparações que carregam o negócio. A seção outer (de apoio) reúne as páginas que apoiam a core e levam o leitor de volta a ela.

Os dois campos são independentes. Uma página `support` pode ser core. "Convênio e pagamento", na [clínica odontológica, em inglês](../../examples/dental-clinic/README.md), é específica e ajuda a fechar o agendamento.

Se a seção outer crescer muito mais rápido que a core, revise o cabeçalho. O site pode estar escrevendo para pessoas que não consegue atender.

## Página mãe

O campo `parent` aponta para a página logo acima. Para escolhê-la, pergunte aonde o leitor iria para dar um passo atrás.

Cada página tem uma só página mãe. Quando duas parecem possíveis, escolha a mais próxima do objetivo do leitor e use um link para a outra. O pillar não tem página mãe, então o valor dele é `null`.

A página mãe descreve o mapa. Ela não precisa coincidir com as pastas da URL.

## Uma owner query por página

A owner query (busca dona) é a única busca de que a página é dona no site. A query network (rede de buscas) lista as outras que a mesma página responde. Nenhuma busca deve aparecer em duas páginas.

Isso dá à equipe um teste simples. Quando alguém sugerir uma página, procure a busca dela no mapa. Se já tiver dona, a sugestão vira uma melhoria naquela página.

## Links com motivo

Cada item de `links_to` tem um destino e um motivo. Escreva o motivo do ponto de vista do leitor.

| Motivo fraco | Motivo útil |
|---|---|
| SEO | A mancha não saiu e o leitor precisa da oficina |
| Conteúdo relacionado | O pagamento decide este tratamento |
| Passar força | O leitor ainda está comparando duas soluções |

O motivo também ajuda a escrever o texto âncora e a posicionar o link. Se o leitor precisa da oficina depois de tentar limpar a mancha, o link vai logo depois das instruções.

O Google recomenda que toda página importante para você tenha link de pelo menos uma outra página do site e afirma que não existe número ideal de links ([EV-05, em inglês](../../data/EVIDENCE.md#ev-05)). Uma página que não recebe nenhum é órfã. O campo `parent` não é um link, então uma página pode ter página mãe e ainda assim ser órfã.

## Pontes entre temas

A ponte contextual é a ideia que conecta dois temas e justifica um link entre eles. Você precisa de uma quando as páginas pertencem a ramos diferentes.

Suponha que a empresa também tenha uma página sobre traças. A ponte entre "traças em tapetes de lã" e "conserto de tapetes" é o buraco que as traças deixam. A frase que leva o link se escreve sozinha.

Se a única conexão que você encontra é que as duas páginas estão no mesmo site, não há ponte. Deixe o link de fora.

## Um mapa pequeno

As setas contínuas mostram a hierarquia. As pontilhadas mostram os links que o leitor segue durante a leitura.

```mermaid
flowchart LR
  A["Limpeza de tapetes em Chicago"] --> B["Limpeza de tapete de lã"]
  B --> C["Mancha de vinho tinto em tapete de lã"]
  C -. "a mancha não saiu" .-> B
  B -. "o que fazer até a coleta" .-> C
  A -. "material mais delicado" .-> B
```

Este é o mesmo mapa no formato deste repositório. O campo `unique_input` guarda o unique input (contribuição própria), aquilo que a página tem e os resultados atuais não têm.

```json
{
  "spec_version": "1.0",
  "map": {
    "name": "Northside Rug Care, uma empresa fictícia de lavagem de tapetes",
    "fictional": true,
    "source_context": "Empresa de lavagem de tapetes com oficina própria. Ganha dinheiro com lavagem e conserto.",
    "central_entity": "limpeza de tapetes",
    "audience": "Pessoas que têm um tapete de lã ou feito à mão e têm medo de estragá-lo",
    "language": "pt-BR",
    "market": "Chicago",
    "out_of_scope": [{"topic": "Instalação de carpete", "reason": "A empresa não tem instaladores."}]
  },
  "nodes": [
    {
      "id": "rug-cleaning", "title": "Limpeza de tapetes em Chicago",
      "type": "pillar", "section": "core", "parent": null,
      "owner_query": "limpeza de tapetes chicago", "intent": "transactional", "decision": "create",
      "questions": ["Como funciona a coleta?"],
      "unique_input": "Fotos da oficina e da rota de coleta",
      "links_to": [{"to": "wool-rug-cleaning", "reason": "Material mais delicado que a empresa lava"}]
    },
    {
      "id": "wool-rug-cleaning", "title": "Limpeza de tapete de lã",
      "type": "cluster", "section": "core", "parent": "rug-cleaning",
      "owner_query": "limpeza de tapete de lã chicago", "intent": "commercial", "decision": "create",
      "questions": ["O tapete vai encolher?"],
      "unique_input": "Etapas da lavagem explicadas pela pessoa responsável pela oficina",
      "links_to": [{"to": "wine-stain-wool-rug", "reason": "O que fazer até a coleta"}]
    },
    {
      "id": "wine-stain-wool-rug", "title": "Mancha de vinho tinto em tapete de lã",
      "type": "support", "section": "outer", "parent": "wool-rug-cleaning",
      "owner_query": "mancha de vinho tinto em tapete de lã", "intent": "informational", "decision": "create",
      "questions": ["O que devo fazer nos primeiros minutos?"],
      "unique_input": "Fotos de manchas que a empresa tratou e das que recusou",
      "links_to": [{"to": "wool-rug-cleaning", "reason": "A mancha não saiu"}]
    }
  ]
}
```

## O que o validador confere

Salve o arquivo e rode `python -m topicalmap validate map.json`. Estas regras tratam da estrutura.

| Regra | Nível | O que encontra |
|---|---|---|
| TM01 | erro | Duas páginas com a mesma owner query |
| TM02 | erro | Página mãe que não existe, que não é página ou que fecha um ciclo |
| TM05 | erro | Link para um nó que não existe ou que não virou página |
| TM06 | aviso | Página com página mãe que nenhuma página do mapa linka |
| TM07 | aviso | Página outer cujos links nunca chegam a uma página core |
| TM09 | aviso | Páginas sob a mesma página mãe cujas owner queries têm a maioria das palavras em comum |
| TM11 | aviso | Busca reivindicada por duas páginas, na owner query ou na query network |

A TM06 ignora páginas sem página mãe, porque supõe que elas estejam na navegação do site. A TM09 compara palavras, e não significado. O limite dela foi escolhido por este projeto e não tem relação com nenhum número do Google, então leia as duas páginas antes de fundi-las.

Para ver vários achados de uma vez, valide o [mapa com erros](../../examples/with-mistakes/map.json).

## Erros comuns

- **Ligar tudo a tudo:** o leitor deixa de saber qual é o próximo passo;
- **ligar só para baixo:** o leitor de uma página de apoio não encontra caminho até o serviço;
- **esconder órfãs no sitemap:** uma página listada ali ainda precisa de um link de outra página;
- **usar o menu como mapa:** o menu mostra poucas páginas e não dá motivos;
- **esquecer links antigos depois de uma fusão:** atualize as páginas que apontavam para a URL antiga.

## Próximo passo

A estrutura está pronta para leitores e buscadores. O próximo capítulo acrescenta o que o mapa precisa para os sistemas de resposta com IA.
