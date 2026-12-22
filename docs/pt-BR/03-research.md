[Sumário](README.md) · [Anterior](02-before-the-map.md) · [Próximo](04-page-section-or-nothing.md) · [English](../en/03-research.md)

# Pesquisa

Comece pelo que o negócio vende e pelo que os clientes perguntam. Depois use os dados de busca para confirmar, corrigir e completar essa lista. A ordem importa porque as primeiras fontes falam do seu negócio e as últimas falam de todo mundo.

Nesta etapa você coleta candidatos ao topical map (mapa de tópicos). A decisão sobre as páginas vem no [próximo capítulo](04-page-section-or-nothing.md).

## Seis fontes por ordem de confiança

| # | Fonte | O que ela diz | O que ela não diz |
|---|---|---|---|
| 1 | O que o negócio vende | Quais temas podem trazer receita | Como as pessoas buscam por eles |
| 2 | Perguntas reais de clientes | As dúvidas que atrasam a compra, com as palavras que as pessoas usam | Quantas outras pessoas têm a mesma dúvida |
| 3 | Search Console | Buscas em que o site já aparece | Temas que o site nunca cobriu |
| 4 | Resultados de busca | O tipo de página mostrado para uma busca | Se o seu negócio deve competir ali |
| 5 | Sites concorrentes | Temas que você pode ter esquecido | Se aquelas páginas funcionam ou por que existem |
| 6 | Buscas de fan-out observadas | Perguntas relacionadas, geradas durante uma busca com IA | Uma lista estável de temas |

Confiança, aqui, é o quanto a fonte ajuda a dizer se o tema pertence a este mapa. É uma ordem de trabalho sugerida por este repositório, então adapte se o seu caso pedir.

## O que anotar de cada fonte

### O que o negócio vende

Liste cada produto, serviço e lugar atendido, com as palavras da nota fiscal. Acrescente a margem ou a importância como alta, média ou baixa. Pergunte quais serviços a empresa quer deixar de vender, porque eles não devem ganhar páginas novas.

### Perguntas reais de clientes

Leia mensagens, e-mails, anotações de ligações e avaliações. Converse com quem atende o telefone. Copie a pergunta como ela foi feita, com o mês e o canal, e retire nomes e dados pessoais.

"Vai encolher?" é um material melhor que "benefícios da lavagem de tapete de lã". A primeira é uma pergunta com uma pessoa preocupada por trás.

### Search Console

Exporte as buscas com impressões e a página que recebeu cada uma. Procure três coisas.

- **Buscas sem página adequada:** o site aparece, mas a página fala de outra coisa;
- **uma busca em várias URLs:** sinal a investigar, porque duas páginas podem estar competindo;
- **palavras que você não usava:** os clientes podem chamar o seu serviço por outro nome.

Se você já tem um mapa, a ferramenta pode compará-lo com a exportação.

```
python -m topicalmap coverage map.json --gsc queries.csv
```

### Resultados de busca

Pesquise cada busca importante no lugar e no idioma do seu mercado. Registre a data, o lugar, o dispositivo e o tipo de página que aparece, como página de serviço, guia, lista, vídeo ou loja. Se você vende um serviço e a página de resultados só mostra definições, a pessoa provavelmente ainda está aprendendo.

### Sites concorrentes

Abra o menu, as páginas de serviço e o sitemap de alguns sites que atendem o mesmo público. Anote o tema, nunca o texto. Ao lado de cada tema, escreva o que o seu negócio poderia dizer sobre ele. Um concorrente pode ter outro source context (quem publica, o que oferece e como ganha dinheiro) ou uma página que ninguém revisa há anos.

### Buscas de fan-out observadas

O Google diz que o AI Overviews e o AI Mode usam query fan-out, um conjunto de buscas relacionadas que o modelo gera para trazer mais resultados ([EV-01, em inglês](../../data/EVIDENCE.md#ev-01)). O Google não publica as buscas geradas para cada resposta.

Se a ferramenta ou a API que você usa mostra as buscas que executou, registre o prompt, o produto, a data e a rodada. Repita o mesmo prompt algumas vezes. Em um estudo feito com o Gemini, só cerca de 27% das buscas de fan-out se mantiveram entre rodadas repetidas ([EV-14](../../data/EVIDENCE.md#ev-14)). Uma rodada é um retrato do momento.

Use o que se repete como fonte de perguntas. A maioria delas será seção ou parágrafo de páginas que você já planejou.

## Como registrar um número

Todo número do mapa precisa de uma fonte, uma data e uma origem. Sem isso, ninguém distingue uma medição de um palpite, e o validador recusa o arquivo (regra TM03).

| `origin` | Quando usar | Exemplo |
|---|---|---|
| `measured` | Você leu o valor na fonte | Impressões lidas no seu próprio Search Console |
| `derived` | Você calculou o valor a partir de outros | URLs em comum entre duas páginas de resultados |
| `claimed` | Outra pessoa afirma e você não conseguiu conferir | Volume de busca estimado por uma ferramenta de palavras-chave |

Esta é uma entrada real do [mapa deste assunto, em inglês](../../examples/topical-map-topic/map.json), copiada como está no arquivo.

```json
{
  "name": "URLs shared with topical map seo",
  "value": 3,
  "source": "Comparison of the organic results of Google United States, read through SerpApi",
  "date": "2026-12-22",
  "origin": "derived"
}
```

Uma boa fonte permite que outra pessoa repita a leitura. "Google" é vago. "Resultados orgânicos do Google Estados Unidos", com uma data, já basta para tentar de novo.

Se você não tem número, deixe `metrics` de fora. Um campo vazio é honesto, e a decisão pode se apoiar no motivo.

## Uma lista de temas escrita por IA é suficiente?

Não, uma lista escrita por IA é um conjunto de hipóteses a conferir. O assistente pode sugerir nomes e perguntas que você esqueceu, mas não conhece as suas notas fiscais, as suas recusas nem as suas ligações.

Antes de um tema sugerido entrar no mapa, encontre-o em pelo menos uma das seis fontes acima. Três perguntas ajudam.

1. O negócio vende isso, ou isso ajuda alguém a comprar?
2. Um cliente já perguntou, ou o site já aparece para isso?
3. Os resultados de busca deste mercado mostram páginas sobre isso?

Se nenhuma das três tiver um sim, deixe o tema de fora. Nunca copie um volume de busca de uma resposta de IA sem a fonte, porque você não consegue dar a ele uma data nem uma origem.

## Erros comuns

- **Começar pela ferramenta de palavras-chave:** você recebe o que todo mundo recebe, antes de saber o que é seu;
- **misturar países:** resultados lidos em um mercado não descrevem outro;
- **coletar sem data:** seis meses depois você não vai saber o que ainda vale;
- **transformar cada busca de fan-out em página:** o Google trata conteúdo separado para cada variação, feito principalmente para manipular posições ou respostas de IA, como abuso de conteúdo em escala ([EV-02](../../data/EVIDENCE.md#ev-02));
- **nunca parar:** quando uma fonte nova só repete o que você tem, passe às decisões.

## Próximo passo

Agora você tem uma lista longa, com fontes. O próximo capítulo a reduz com cinco perguntas que transformam cada tema em página, seção ou nada.
