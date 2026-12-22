[Sumário](README.md) · [Anterior](03-research.md) · [Próximo](05-structure-and-links.md) · [English](../en/04-page-section-or-nothing.md)

# Página, seção ou nada

Um tema merece página própria quando as pessoas o buscam com um objetivo distinto, o negócio tem algo a dizer sobre ele e nenhuma outra página do site já responde. Se faltar uma das três condições, o tema vira seção, entra em outra página ou fica de fora.

É essa decisão que dá valor a um topical map (mapa de tópicos). Listar temas é fácil, e qualquer ferramenta devolve centenas. O trabalho está em dizer não e escrever o motivo.

## A decisão em cinco perguntas

Responda nesta ordem e pare na primeira resposta que decidir.

| # | Pergunta | Se a resposta for não |
|---|---|---|
| 1 | O tema pertence a este negócio e a este público? | `skip` |
| 2 | Alguém precisa dessa resposta em um momento diferente, ou com um objetivo diferente, das páginas que já estão no mapa? | `section` da página mais próxima |
| 3 | O tema ainda está sem página no site? | `keep`, `improve` ou `merge` |
| 4 | O negócio tem algo próprio a acrescentar? | `section` ou `skip` |
| 5 | A página consegue ser completa sem repetir outra? | `section` |

O tema que passa pelas cinco vira `create`.

```mermaid
flowchart TD
  A["Pertence ao negócio?"] -- não --> S["skip"]
  A -- sim --> B["Outro objetivo ou momento?"]
  B -- não --> C["section"]
  B -- sim --> D["Já tem página?"]
  D -- sim --> K["keep, improve ou merge"]
  D -- não --> E["Algo próprio a acrescentar?"]
  E -- não --> C2["section ou skip"]
  E -- sim --> F["Completa sem repetir?"]
  F -- não --> C
  F -- sim --> P["create"]
```

## Como saber se duas buscas pedem a mesma página

Compare a primeira página de resultados das duas buscas, no mesmo dia e no mesmo lugar. Se a maioria dos resultados é igual, o Google está servindo um só tipo de página para as duas.

- **Muitas URLs em comum:** uma página provavelmente responde às duas buscas;
- **poucas ou nenhuma:** as buscas provavelmente precisam de páginas diferentes;
- **um número no meio:** a sobreposição não decide, então leia os resultados e compare os objetivos.

Não existe limite oficial. Os resultados mudam com o dia, o lugar e o dispositivo, então registre o número com a data e trate-o como pista. A ferramenta [serp-overlap](https://github.com/LucasFerrazSEO/serp-overlap) faz a comparação.

Um caso real está no [mapa deste assunto, em inglês](../../examples/topical-map-topic/README.md). As buscas "topical map seo" e "topical map template" tinham 3 URLs em comum em 2026-12-22, um número no meio. O que decidiu foi o objetivo. Quem procura um modelo está aprendendo a montar um mapa, então o modelo virou uma seção do guia.

## Por que não criar uma página por variação

O Google diz que criar conteúdo separado para cada variação de uma busca, principalmente para manipular posições ou respostas de IA, viola a política sobre abuso de conteúdo em escala ([EV-02, em inglês](../../data/EVIDENCE.md#ev-02)). A política olha para o propósito e para o valor ao leitor, e não para um número de páginas ([EV-03](../../data/EVIDENCE.md#ev-03)).

O query fan-out, conjunto de buscas relacionadas que um sistema de IA gera para montar a resposta, não muda isso. A lista dessas buscas varia entre rodadas ([EV-14](../../data/EVIDENCE.md#ev-14)), então ela serve como fonte de perguntas, e não como lista de URLs.

## Por que também não colocar tudo em uma página

Um estudo sobre o ChatGPT encontrou que, entre as páginas muito relevantes para a busca, as que cobriam de 26% a 50% dos subtemas foram citadas com frequência um pouco maior que as que cobriam todos ([EV-11](../../data/EVIDENCE.md#ev-11)). É uma correlação de um único produto. Ela não apoia a ideia de que uma página precisa cobrir tudo.

## Escreva o motivo

Daqui a seis meses, alguém vai sugerir a mesma página outra vez. O campo `reason` responde por você.

| Motivo fraco | Motivo útil |
|---|---|
| Volume baixo | A clínica não tem consultório naquela cidade, então a página repetiria a principal |
| Não é prioridade | O preço faz parte da decisão do tratamento e existe uma só tabela de preços |
| Parecida com outra página | A página repete a de emergência e muda só o dia da semana |

O validador exige um motivo para `merge`, `section` e `skip`, e uma página de destino para os dois primeiros (regra TM04).

## Erros comuns

- **Decidir só pelo volume:** uma pergunta com poucas buscas pode ser aquela que a recepção responde todos os dias;
- **separar por palavra em vez de objetivo:** singular e plural, ordem das palavras e sinônimos raramente pedem outra página;
- **criar uma página por cidade sem estar nela:** a página não tem nada local a dizer;
- **manter duas páginas antigas porque as duas recebem visitas:** confira quais buscas trazem cada uma antes de fundir.

## Próximo passo

Com as decisões tomadas, o próximo capítulo organiza as páginas que ficaram e os links entre elas.
