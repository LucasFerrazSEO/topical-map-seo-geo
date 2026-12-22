[Sumário](README.md) · [Anterior](07-priority-and-publishing.md) · [Próximo](09-what-the-evidence-supports.md) · [English](../en/08-measurement-and-maintenance.md)

# Medição e manutenção

A manutenção de um topical map (mapa de tópicos) consiste em comparar o mapa com o que o Google Search Console mostra, corrigir as decisões que falharam e guardar cada versão. O comando `coverage` faz a primeira comparação, e o `diff` mostra o que mudou entre duas versões.

## Compare o mapa com o Search Console

1. No Search Console, abra o relatório de desempenho, escolha um período e exporte as consultas;
2. descompacte o arquivo e guarde o CSV com as consultas;
3. rode o comando na pasta deste repositório.

```
python -m topicalmap coverage map.json --gsc search-console.csv
```

O CSV precisa de uma coluna de consulta e de uma coluna de impressões. O comando reconhece os cabeçalhos em inglês, português e espanhol. A coluna de página é opcional e habilita mais uma lista. Para ter consulta e página na mesma linha, exporte os dados pela API do Search Console com as duas dimensões.

Para testar com a [clínica odontológica](../../examples/dental-clinic/README.md) (em inglês), salve o conteúdo abaixo como `search-console.csv`. Os números foram inventados para demonstrar o comando.

```csv
Query,Page,Clicks,Impressions
teeth whitening austin,https://www.example.com/teeth-whitening/,9,310
teeth whitening austin,https://www.example.com/dentist-open-saturday/,0,85
emergency dentist austin,https://www.example.com/dentist-open-saturday/,2,140
dentist in round rock,https://www.example.com/contact/,0,35
teeth cleaning austin,https://www.example.com/services/,3,75
```

```
python -m topicalmap coverage examples/dental-clinic/map.json --gsc search-console.csv
```

## Leia cada lista do relatório

| Lista | O que mostra aqui | O que fazer |
|---|---|---|
| Páginas com impressões | `teeth-whitening` e `emergency-dentist` | Ler quais buscas trazem cada página e comparar com `questions` |
| Páginas sem impressões | 8 páginas, a maioria ainda planejada | Ignorar as planejadas. Em página publicada, conferir primeiro a indexação e os links |
| Buscas fora do mapa | "teeth cleaning austin" e "dentist in round rock" | Passar cada uma pelas cinco perguntas do [capítulo 4](04-page-section-or-nothing.md) |
| Buscas em que aparece outra URL | "teeth whitening austin", exibida com a página de sábado | Investigar, como explica a próxima seção |

Quatro detalhes evitam leituras erradas.

- **Correspondência:** as buscas são cruzadas por texto exato, sem considerar maiúsculas, acentos e pontuação, então um sinônimo que não está em `query_network` (a rede de buscas que a mesma página responde) aparece fora do mapa;
- **Temas já decididos:** "dentist in round rock" está no mapa com a decisão `skip` e mesmo assim aparece fora dele, porque o comando só olha páginas;
- **Seções:** coloque a busca de uma seção no `query_network` da página que a contém, e as impressões dela contam para essa página;
- **Ausência:** o Search Console omite buscas feitas por poucas pessoas ([EV-18](../../data/EVIDENCE.md#ev-18), em inglês), então uma busca que não aparece não é prova de zero.

A opção `--min-impressions` muda o corte das duas últimas listas, que começa em 10. A opção `--format json` devolve os mesmos dados para uso em script.

## Confirme a canibalização antes de agir

Canibalização são duas páginas do mesmo site disputando a mesma busca. Ela só fica visível com a busca e a página na mesma linha. Uma lista de buscas não diz qual página apareceu, e uma lista de páginas não diz para qual busca.

Quando outra URL aparecer para uma busca, pergunte nesta ordem.

1. A outra página aparece para essa busca em mais de um período?
2. As duas páginas respondem à mesma pergunta, para o mesmo objetivo?
3. A página que aparece é pior para o leitor do que a planejada?

Se as três respostas forem sim, aja. Se só a primeira for sim, o site pode simplesmente ter duas páginas úteis para uma busca, e você pode deixá-las como estão.

## Quando juntar páginas

Junte quando duas páginas respondem à mesma pergunta e uma delas consegue reunir o conteúdo útil das duas. Pouco tráfego, sozinho, não é motivo.

1. Escolha a página que fica, olhando os links, as buscas e o encaixe com a owner query (a busca dona, da qual só uma página do mapa é a responsável);
2. leve para ela o que só a outra página tem;
3. redirecione a URL antiga para ela;
4. atualize os links internos;
5. no mapa, mude o nó antigo para `merge` e preencha `target` e `reason`.

Mantenha no arquivo o nó que foi fundido. Ele evita que alguém sugira a mesma página no ano que vem.

## Compare duas versões do mapa

Guarde uma cópia antes de cada revisão ou use o histórico do Git. Depois, compare.

```
python -m topicalmap diff map-before.json map.json
```

Esta é a saída depois que a clínica publicou a página de emergência e acrescentou uma página sobre limpeza dentária.

```
added    teeth-cleaning
changed  emergency-dentist
           status: "planned" -> "published"
           url: null -> "/emergency-dentist/"
```

O comando compara os nós pelo `id`. Se você renomear um id, ele aparece como um nó removido e outro acrescentado. Mudanças no cabeçalho `map` não são listadas.

## Uma rotina de 30 e de 90 dias

Esses intervalos são um hábito de trabalho, sem fonte oficial por trás. Adapte-os à frequência com que o site muda.

**A cada 30 dias**

- atualize `status` e `url`;
- rode `validate` e `coverage`;
- decida as buscas novas que têm relação com o negócio;
- confira se as páginas publicadas recebem links do grupo atual.

**A cada 90 dias**

- compare as versões com `diff` e releia os motivos;
- procure fusões, com busca e página juntas;
- revise `source_context` (quem publica o site, o que oferece e como ganha dinheiro) e `out_of_scope` se o negócio mudou;
- atualize preços, datas e outros fatos informados em `attributes`;
- repita a medição nos sistemas de IA.

## Meça a citação em IA com várias execuções

Uma resposta isolada prova pouco, porque as buscas por trás dela mudam. Um estudo encontrou que só cerca de 27% das buscas de fan-out (as relacionadas que o sistema executa para montar a resposta) se mantiveram iguais em execuções repetidas de um prompt no Gemini ([EV-14](../../data/EVIDENCE.md#ev-14)).

Use perguntas fixas, sessões limpas e várias execuções em cada sistema. Registre se a marca foi mencionada, se a página foi citada e a data. O [geo-measurement-protocol](https://github.com/LucasFerrazSEO/geo-measurement-protocol) descreve os prompts, as rodadas e as fórmulas.

No mapa, um resultado desses entra em `metrics` com a fonte, a data e a origem `measured`. A regra TM03 recusa um número sem esses dados.

## Erros comuns

- **Criar uma página para cada busca fora do mapa:** muitas delas pertencem a uma página que já existe;
- **Chamar de canibalização porque dois títulos se parecem:** títulos não mostram qual página aparece;
- **Apagar do arquivo um tema com `skip`:** o motivo desaparece junto com ele;
- **Comparar períodos de tamanhos diferentes:** use o mesmo número de dias e anote eventos como feriados;
- **Concluir a partir de uma só resposta de IA:** repita antes de registrar como resultado.

## Próximo passo

Você já tem o ciclo completo. O último capítulo mostra até onde vai a evidência por trás dele.
