[Sumário](README.md) · [Próximo](02-before-the-map.md) · [English](../en/01-what-is-a-topical-map.md)

# O que é topical map?

Topical map, ou mapa de tópicos, é o plano dos temas, entidades e páginas de que um site precisa, com uma página dona por intenção de busca e os links entre elas. Antes que alguém escreva, ele diz quais páginas devem existir, pelo que cada uma responde e como o leitor passa de uma para a outra.

Pense em uma clínica odontológica que quer aparecer quando as pessoas da cidade procuram um dentista. Uma lista de palavras-chave mostraria "implante dentário", "preço do implante" e "dentista aberto no sábado". O mapa diz que o implante ganha uma página, que o preço é uma seção dessa página e que a página do sábado se junta à de emergência. Também diz por quê. O [exemplo completo, em inglês](../../examples/dental-clinic/README.md) tem 13 temas, e 10 deles são páginas.

## Outras duas coisas com nome parecido

- **Mapa topográfico:** mapa de relevo, com altitude e curvas de nível;
- **Topic Maps (ISO/IEC 13250):** um [padrão para representar conhecimento](http://www.isotopicmaps.org/sam/sam-model/), com vocabulário próprio e sem relação com o planejamento de sites.

Este repositório não trata de nenhum dos dois. Ao pesquisar o assunto, acrescente "SEO" à busca. Nos resultados lidos para o [mapa deste assunto](../../examples/topical-map-topic/map.json) em 2026-12-22, a busca sem essa palavra trouxe visualizadores de mapas topográficos.

## Qual é a diferença para planos parecidos?

A diferença está na pergunta que cada plano responde, embora os termos sejam fáceis de confundir.

| Termo | O que é | Pergunta que responde | O que deixa em aberto |
|---|---|---|---|
| Topical map | Plano de temas, entidades, páginas e links do site inteiro | Quais páginas devem existir, e por quê? | O texto de cada página |
| Topic cluster | Página principal e páginas de apoio ligadas a ela | O que apoia esta página principal? | O resto do site |
| Silo de conteúdo | Grupo de páginas que se ligam principalmente entre si, muitas vezes seguindo as pastas | Quais páginas ficam juntas? | Links úteis para outros grupos |
| Mapa de palavras-chave | Tabela que atribui buscas a URLs | Qual é o alvo de cada URL? | Por que a página existe e como se liga às outras |
| Arquitetura do site | Menus, pastas, URLs e navegação | Como um visitante ou um rastreador circula pelo site? | Se cada tema merece uma página |

Eles funcionam juntos. Um topical map pode ter vários clusters, contém a informação de um mapa de palavras-chave e alimenta a arquitetura do site. Se você já tem um mapa de palavras-chave, tem boa parte da matéria-prima. Faltam as decisões e os motivos.

## As partes de um mapa

Neste repositório, um mapa é um único arquivo com um cabeçalho e uma lista de nós.

**O cabeçalho** descreve o negócio. Ele reúne o source context (quem publica o site, o que oferece e como ganha dinheiro), a central entity (a entidade central, aquilo de que o site inteiro trata), o público, o idioma, o mercado e os temas que ficam de fora. O [capítulo 2](02-before-the-map.md) explica cada campo.

**Cada nó** é um tema com uma decisão. Estes são os campos que mais importam.

| Campo | O que diz | Exemplo |
|---|---|---|
| `owner_query` | A owner query (busca dona), a única busca de que esta página é dona no site | implante dentário austin |
| `query_network` | A query network (rede de buscas), com as outras buscas que a mesma página responde | implante de um dente |
| `intent` | O que a pessoa quer fazer | `commercial` |
| `decision` | `create`, `keep`, `improve`, `merge`, `section` ou `skip` | `create` |
| `reason` | Por que a decisão foi tomada | Tratamento com preço próprio e dentista responsável |
| `unique_input` | O unique input (contribuição própria), aquilo que a página tem e os resultados atuais não têm | A faixa de preço cobrada pela clínica |
| `links_to` | Para onde o leitor vai em seguida, com um motivo | Convênio e pagamento |

Os temas que não viraram página continuam no arquivo. Um mapa que mostra só as páginas aprovadas perde o raciocínio, e a mesma discussão recomeça alguns meses depois.

## O que um mapa não faz

Um mapa organiza decisões. Ele não escreve as páginas nem garante posição, tráfego ou citação em respostas de IA.

Também não gera uma nota de topical authority, a ideia informal de que um site é fonte reconhecida em um assunto. O Google descreve um sistema chamado topic authority, usado em buscas de notícia em áreas especializadas ([EV-06, em inglês](../../data/EVIDENCE.md#ev-06)). Essa descrição trata de veículos de notícia e não apresenta uma nota geral para qualquer site.

Há um texto oficial mais próximo do propósito de um mapa. Entre as perguntas de autoavaliação, o Google pergunta se o site tem um propósito ou foco principal e se produz muito conteúdo sobre muitos temas na esperança de que parte dele tenha bom desempenho ([EV-04](../../data/EVIDENCE.md#ev-04)). São perguntas para reflexão, e não uma métrica. O mapa dá a você um lugar para escrever as respostas. O [capítulo 9](09-what-the-evidence-supports.md) percorre os estudos e seus limites.

## Quando um topical map não vale a pena?

Um topical map não vale o trabalho quando não há decisão a tomar ou ninguém para colocá-la em prática. Estes são casos comuns.

- **O site tem uma oferta e poucas páginas:** uma lista com a owner query de cada página é suficiente;
- **a oferta ainda está mudando:** se a empresa não sabe o que vai vender no próximo trimestre, o mapa estará errado antes de ficar pronto;
- **o problema está em outro lugar:** um formulário de contato quebrado ou páginas bloqueadas para rastreamento não melhoram com mais planejamento;
- **ninguém vai escrever nem atualizar as páginas:** comece pelas duas ou três que a equipe consegue manter em bom estado;
- **a página é temporária:** um evento ou uma campanha precisa de uma página e de uma data para sair do ar.

O mapa começa a se pagar quando várias pessoas criam páginas, quando o site tem páginas antigas que se sobrepõem ou quando alguém pede "uma página para cada variação" e você precisa de uma resposta fundamentada.

## Erros comuns

- **Chamar uma lista de palavras-chave de mapa:** sem decisões e links, ela é material de pesquisa;
- **medir o mapa pelo tamanho:** um mapa longo sem nenhuma recusa provavelmente não foi revisado;
- **desenhar antes de decidir:** um diagrama arrumado pode esconder duas páginas que respondem à mesma pergunta;
- **tratar o mapa como concluído:** serviços novos, perguntas novas e resultados novos mudam as decisões.

## Próximo passo

Antes de listar qualquer tema, escreva de quem é o site e a quem ele atende. O próximo capítulo traz as cinco respostas que decidem o que pode entrar no mapa.
