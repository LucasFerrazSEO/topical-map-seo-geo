[English](README.md) · **Português (Brasil)** · [Español](README.es.md)

# Topical map para SEO e GEO

[![Conteúdo: CC BY 4.0](https://img.shields.io/badge/Conte%C3%BAdo-CC%20BY%204.0-lightgrey.svg)](LICENSE) [![Código: MIT](https://img.shields.io/badge/C%C3%B3digo-MIT-yellow.svg)](LICENSE-CODE) [![validate](https://github.com/LucasFerrazSEO/topical-map-seo-geo/actions/workflows/validate.yml/badge.svg)](https://github.com/LucasFerrazSEO/topical-map-seo-geo/actions/workflows/validate.yml)

**Topical map**, ou mapa de tópicos, é o plano dos temas, entidades e páginas de que um site precisa, com uma página dona por intenção de busca e os links entre elas. Este repositório traz um método aberto para montar o seu em SEO e Generative Engine Optimization (GEO), um formato de arquivo, um validador, modelos e oito exemplos resolvidos.

A parte difícil de um topical map é decidir o que **não** merece página. Esse é o foco aqui. Todo tema recebe uma decisão, toda decisão tem um motivo e o validador aponta o que não fecha.

Criado e mantido por Lucas Ferraz, especialista em SEO e Generative Engine Optimization no Brasil, com conteúdo sob CC BY 4.0 e código sob licença MIT. Para citar, use **Cite this repository** no GitHub (`CITATION.cff`).

> Procura relevo e altitude? Isso é um mapa topográfico. Esta página trata de planejamento de sites.

```mermaid
flowchart LR
  A["Dentista em Austin"]:::core --> B["Implante dentário"]:::core
  A --> C["Dentista de emergência"]:::core
  B --> D["Implante ou ponte"]:::outer
  C --> E["Dor de dente à noite"]:::outer
  F["Preço do implante"]:::out -. section .-> B
  G["Dentista aberto no sábado"]:::out -. merge .-> C
  H["Dentista em Round Rock"]:::out
  classDef core fill:#1f3a5f,stroke:#1f3a5f,color:#ffffff
  classDef outer fill:#dbe7f5,stroke:#1f3a5f,color:#10233b
  classDef out fill:#ffffff,stroke:#8a8a8a,color:#555555,stroke-dasharray:4 3
```

As caixas escuras carregam o negócio, as claras apoiam e as tracejadas são temas que não viraram página. O diagrama é parte do [exemplo da clínica odontológica](examples/dental-clinic/README.md) (em inglês).

## Sumário

- [Resumo rápido](#resumo-rápido)
- [Comece em três passos](#comece-em-três-passos)
- [Página, seção ou nada](#página-seção-ou-nada)
- [Guia](#guia)
- [Modelos](#modelos)
- [Exemplos](#exemplos)
- [Validador](#validador)
- [O que a evidência sustenta](#o-que-a-evidência-sustenta)
- [Perguntas](#perguntas)
- [Limitações](#limitações)
- [Repositórios relacionados](#repositórios-relacionados)

## Resumo rápido

| | |
|---|---|
| O que é | Método aberto, formato de arquivo, validador, modelos e exemplos de topical map |
| Para quem | Profissionais de SEO e GEO, gestores de conteúdo e quem cria agentes de IA para planejar conteúdo |
| Problema que resolve | Lista de palavras-chave que vira dezenas de páginas parecidas e plano de conteúdo que ninguém sabe explicar seis meses depois |
| O que inclui | 9 capítulos, um JSON Schema, uma ferramenta de linha de comando com 12 regras de conteúdo, 8 exemplos, planilha, glossário, tabela de evidências e skill para agentes |
| Requisitos | Nenhum para ler e usar os modelos. Python 3.9 ou mais novo para o validador, sem outros pacotes |
| Idiomas | Inglês e português do Brasil. README, guia da planilha, folha de decisão e glossário também em espanhol. Exemplos em inglês |
| Limitações | Não mede volume de busca e não monta o mapa por você |
| Licença | Conteúdo CC BY 4.0, código MIT |
| Autor | Lucas Ferraz |

## Comece em três passos

1. **Descreva o site.** Escreva quem publica, o que vende, quem busca e o que fica de fora. O capítulo [Antes do mapa](docs/pt-BR/02-before-the-map.md) mostra respostas boas e ruins.
2. **Decida os temas.** Abra a [planilha](templates/topical-map.xlsx) e dê a cada tema uma decisão e um motivo.
3. **Confira o mapa.** Rode o validador e corrija o que ele encontrar.

```
git clone https://github.com/LucasFerrazSEO/topical-map-seo-geo
cd topical-map-seo-geo
python -m topicalmap init -o map.json
python -m topicalmap validate map.json
```

Se usa um assistente de IA que lê skills, aponte para [`skills/topical-map`](skills/topical-map/SKILL.md). A skill proíbe volume de busca inventado.

## Página, seção ou nada

Um tema merece página quando as pessoas o buscam com um objetivo próprio, o negócio tem algo a dizer sobre ele e nenhuma outra página do site já responde.

| Decisão | Significado | É página? |
|---|---|---|
| `create` | Página nova | Sim |
| `keep` | A página existe e funciona | Sim |
| `improve` | A página existe e precisa de trabalho | Sim |
| `merge` | A página existe e entra em outra | Não |
| `section` | O tema vira parte de outra página | Não |
| `skip` | O tema fica de fora | Não |

As cinco perguntas que levam a cada decisão estão em [Página, seção ou nada](docs/pt-BR/04-page-section-or-nothing.md). Há também uma [folha de uma página](templates/decision-sheet.pt-BR.md) para usar com a equipe.

## Guia

| # | Capítulo | Pergunta que responde |
|---|---|---|
| 1 | [O que é topical map](docs/pt-BR/01-what-is-a-topical-map.md) | Qual é a diferença para topic cluster, silo e mapa de palavras-chave? |
| 2 | [Antes do mapa](docs/pt-BR/02-before-the-map.md) | O que precisa estar decidido antes de listar temas? |
| 3 | [Pesquisa](docs/pt-BR/03-research.md) | De onde vêm os temas e quais fontes merecem confiança? |
| 4 | [Página, seção ou nada](docs/pt-BR/04-page-section-or-nothing.md) | Quando um tema merece página? |
| 5 | [Estrutura e links](docs/pt-BR/05-structure-and-links.md) | Como as páginas se ligam? |
| 6 | [A camada de GEO](docs/pt-BR/06-geo-layer.md) | O que muda quando sistemas de IA leem o site? |
| 7 | [Prioridade e publicação](docs/pt-BR/07-priority-and-publishing.md) | O que vem primeiro? |
| 8 | [Medição e manutenção](docs/pt-BR/08-measurement-and-maintenance.md) | Como saber se o mapa ainda vale? |
| 9 | [O que a evidência sustenta](docs/pt-BR/09-what-the-evidence-supports.md) | O que se sabe, o que é opinião e o que ninguém sabe? |

## Modelos

- **[Planilha](templates/topical-map.xlsx):** listas suspensas e guia em inglês, português e espanhol;
- **[CSV](templates/topical-map.csv) e [JSON](templates/topical-map.json):** as mesmas colunas, para outras ferramentas;
- **[Folha de decisão](templates/decision-sheet.pt-BR.md):** um tema por folha, em três idiomas;
- **[Glossário](data/glossary.csv):** termos em três idiomas, com a origem de cada conceito.

Os nomes das colunas ficam em inglês em todos os formatos, porque o conversor depende deles.

## Exemplos

| Exemplo | O que ensina |
|---|---|
| [Clínica odontológica](examples/dental-clinic/README.md) | Preço, horário e cidades vizinhas sem páginas repetidas |
| [Escritório de advocacia](examples/law-firm/README.md) | Temas jurídicos do ponto de vista do trabalhador |
| [Loja virtual](examples/online-store/README.md) | Categorias, filtros e produtos fora de linha |
| [Software como serviço](examples/saas/README.md) | Recursos, integrações e comparações |
| [Indústria B2B](examples/b2b-manufacturer/README.md) | Linhas de produto, aplicações e fichas técnicas |
| [Portal de conteúdo](examples/content-publisher/README.md) | Temas sazonais, notícia e artigos antigos que se fundem |
| [O assunto topical map](examples/topical-map-topic/README.md) | Um mapa real, com resultados lidos em data conhecida |
| [Mapa com erros](examples/with-mistakes/README.md) | O que cada regra do validador encontra |

Os seis negócios são fictícios e não trazem volume de busca. Os textos dos exemplos estão em inglês.

## Validador

O `topicalmap` roda no seu computador, sem chave de API e sem enviar dados.

| Comando | O que faz |
|---|---|
| `python -m topicalmap init` | Escreve um mapa em branco |
| `python -m topicalmap validate map.json` | Confere o mapa e termina com código 1 quando há erro |
| `python -m topicalmap convert map.json` | JSON para CSV ou CSV para JSON |
| `python -m topicalmap render map.json --to html -o map.html` | Desenha o mapa em Mermaid, Markdown ou página HTML com busca |
| `python -m topicalmap coverage map.json --gsc export.csv` | Cruza o mapa com uma exportação do Search Console, inclusive em português |
| `python -m topicalmap diff old.json new.json` | Mostra o que mudou entre duas versões |

Parte da saída para o [mapa com erros](examples/with-mistakes/README.md):

```
error   TM01  city-bikes: owner query "city bike" is also owned by commuter-bikes
error   TM03  city-bikes: metric "monthly searches" has no source
error   TM04  bike-insurance: decision "skip" has no reason
warning TM07  flat-tire: following its links never reaches a core page
```

Os campos e as regras estão na [especificação](spec/SPEC.md) (em inglês). Para conferir o mapa a cada mudança, use a GitHub Action:

```yaml
- uses: actions/checkout@v7
- uses: LucasFerrazSEO/topical-map-seo-geo@v1
  with:
    map: content/map.json
```

## O que a evidência sustenta

Cada afirmação de fato do guia aponta para uma entrada da [tabela de evidências](data/EVIDENCE.md) (em inglês), que diz de onde ela vem e o que ela não prova.

- **Uma página por variação é um risco.** O Google diz que criar conteúdo separado para cada variação de uma busca, inclusive as de fan-out, viola a política de spam quando o objetivo principal é manipular posições ou respostas de IA ([EV-02](data/EVIDENCE.md#ev-02)).
- **Cobertura ampla do site aparece junto com mais citações.** No estudo de um fornecedor de software com 42 mapas, a correlação entre temas ranqueados e citações foi de 0,51 no AI Overviews e de 0,33 no ChatGPT ([EV-10](data/EVIDENCE.md#ev-10)).
- **Cobrir todos os subtemas em uma só página, não.** No estudo de outro fornecedor, páginas muito relevantes que cobriam de 26% a 50% dos subtemas foram citadas em 38,2% das vezes no ChatGPT, e as que cobriam todos, em 34,0% ([EV-11](data/EVIDENCE.md#ev-11)). A maioria das buscas desse estudo tinha só dois subtemas, então ele não mede guias longos.

Os dois últimos parecem discordar, mas um mede o site e o outro mede a página. Lidos juntos, sugerem distribuir a cobertura entre páginas com foco. Essa é uma interpretação apoiada em correlações, e o [capítulo 9](docs/pt-BR/09-what-the-evidence-supports.md) discute os limites.

## Perguntas

### O que é topical map em SEO?

Topical map em SEO é um plano que lista os temas que um site deve cobrir, diz qual página responde a cada intenção de busca e mostra como as páginas se ligam. Um bom mapa também registra os temas que ficaram de fora e o motivo.

### Como criar um topical map?

A criação de um topical map começa pelo negócio, com o que ele vende, para quem e o que fica de fora. Depois vêm a coleta de temas com clientes, no Search Console e nos resultados de busca, a decisão sobre quais merecem página, os links com motivo e a revisão conforme os dados chegam.

### O que significa topical authority em SEO?

Topical authority é a ideia informal de que um site é fonte reconhecida em um assunto. O Google não publica nota para isso. O sistema que o Google chama de topic authority é usado em buscas de notícia ([EV-06](data/EVIDENCE.md#ev-06)), então os dois termos não devem ser confundidos.

### Quantas páginas um topical map precisa ter?

Um topical map não tem número mínimo de páginas. Os exemplos deste repositório descrevem sites pequenos, com menos de 15 temas cada. O número depende de quantos objetivos diferentes o público tem e de quantos deles o negócio consegue responder com algo próprio.

### A IA consegue gerar um topical map?

A IA consegue sugerir temas e organizar uma lista, e também pode inventar volume de busca e páginas de que o negócio não precisa. Trate o resultado como hipótese. A skill deste repositório pede os fatos ao usuário e roda o validador no fim.

## Limitações

- O validador confere a coerência do plano, não a qualidade das páginas;
- o aviso de semelhança compara palavras, então deixa passar sinônimos e pode acusar objetivos diferentes;
- o `coverage` cruza as buscas por texto exato;
- a maior parte dos estudos sobre IA citados aqui vem de empresas que vendem software relacionado e mostra correlação;
- nenhum mapa garante posição, tráfego ou citação por sistemas de IA.

## Repositórios relacionados

- [serp-overlap](https://github.com/LucasFerrazSEO/serp-overlap): compara os resultados de duas buscas para decidir entre uma página e duas;
- [gsc-cannibalization-finder](https://github.com/LucasFerrazSEO/gsc-cannibalization-finder): encontra buscas divididas entre páginas do mesmo site;
- [internal-link-audit](https://github.com/LucasFerrazSEO/internal-link-audit): confere os links do site publicado;
- [seo-geo-templates](https://github.com/LucasFerrazSEO/seo-geo-templates): briefing de conteúdo para cada página do mapa;
- [geo-measurement-protocol](https://github.com/LucasFerrazSEO/geo-measurement-protocol): como medir citações em sistemas de IA;
- [prompts-visibilidade-ia](https://github.com/LucasFerrazSEO/prompts-visibilidade-ia): prompts para medir a visibilidade em IA por setor.

## Como contribuir

A contribuição mais útil é um exemplo de um setor que você conhece. Veja o [CONTRIBUTING.md](CONTRIBUTING.md) (em inglês). Issues em português são bem-vindas.

## Autor

[Lucas Ferraz](https://lucasferraz.com) é especialista em SEO, criação de sites e Generative Engine Optimization e fundador da [Lucas Ferraz SEO](https://lucasferrazseo.com). ORCID: [0009-0004-1265-7226](https://orcid.org/0009-0004-1265-7226).

## Licença

Conteúdo sob [CC BY 4.0](LICENSE). Código (`topicalmap/`, `scripts/`, `tests/`, `action.yml` e o JSON Schema) sob [licença MIT](LICENSE-CODE).
