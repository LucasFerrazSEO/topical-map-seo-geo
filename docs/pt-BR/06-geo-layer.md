[Sumário](README.md) · [Anterior](05-structure-and-links.md) · [Próximo](07-priority-and-publishing.md) · [English](../en/06-geo-layer.md)

# A camada de GEO

Generative Engine Optimization (GEO) acrescenta quatro campos a cada página do topical map (mapa de tópicos). São as entidades que ela nomeia, os atributos que ela informa, as perguntas que ela responde e o seu unique input, ou seja, o que ela tem e os resultados atuais não têm. As páginas, as owner queries (a busca dona de cada página) e os links continuam os mesmos. Não existe um segundo mapa para a busca com IA.

GEO é o trabalho de tornar uma marca e suas páginas mais fáceis de encontrar, entender e citar por sistemas de resposta com IA. No mapa, isso significa planejar também as passagens da página, além da página em si.

## O que vai em cada campo

| Campo | Pergunta que responde | Exemplo da [clínica odontológica](../../examples/dental-clinic/README.md) (em inglês) |
|---|---|---|
| `entities` | Que coisas a página nomeia? | implante dentário, coroa, enxerto ósseo |
| `attributes` | Que fatos sobre elas precisam estar na página? | faixa de preço, número de consultas, tempo de cicatrização |
| `questions` | Que perguntas recebem resposta direta? | Quantas consultas são necessárias? |
| `unique_input` | O que há aqui que os resultados atuais não têm? | A faixa de preço cobrada pela clínica |

A página de implantes aparece assim no mapa, reduzida a esses campos.

```json
{
  "id": "dental-implants",
  "entities": ["dental implant", "crown", "bone graft"],
  "attributes": ["price range", "number of visits", "healing time", "who should not do it"],
  "questions": [
    "How much does a dental implant cost at the clinic?",
    "How many visits does it take?",
    "Who cannot have an implant?"
  ],
  "unique_input": "Price range charged by the clinic and the sequence of visits explained by the dentist who performs the surgery"
}
```

Preencha `attributes` antes de `questions`. Um atributo sem valor é um buraco na página, e uma pergunta costuma ser um atributo dito com as palavras do cliente.

O validador avisa quando uma página não tem pergunta (regra TM12) e quando uma página nova não tem unique input (regra TM08).

## Uma passagem que responde sozinha

Uma passagem autossuficiente responde a uma pergunta sem depender do texto em volta. Veja a pergunta "Quantas consultas são necessárias para um implante dentário?".

**Passagem fraca**

> Como vimos acima, isso depende de cada caso. Em geral são algumas, mas a nossa equipe vai explicar tudo a você.

Fora da página, ninguém sabe o que é "isso", quantas são "algumas" nem quem é "a nossa equipe".

**Passagem melhor**

> O implante dentário na Quenverly Dental leva quatro consultas, que são a avaliação, a cirurgia, a revisão da cicatrização e a colocação da coroa. Quando o paciente precisa de enxerto ósseo, há mais uma consulta antes da cirurgia.

A clínica é fictícia, e o processo dela também. O que importa é a construção.

- **Sujeito:** a passagem nomeia o tratamento e a clínica;
- **Resposta:** o número vem na primeira frase;
- **Condição:** a exceção fica ao lado da regra;
- **Origem:** só a clínica pode afirmar essa sequência, então ela é unique input.

Escreva uma passagem assim para cada item de `questions`. O restante da página pode ter o ritmo que você preferir.

## Perguntas de fan-out viram seção, página ou nada

O Google diz que o AI Overviews e o AI Mode usam query fan-out, um conjunto de buscas relacionadas que o modelo gera para trazer mais resultados ([EV-01](../../data/EVIDENCE.md#ev-01), em inglês). Ele não publica as buscas de cada resposta. Ferramentas e testes manuais dão uma amostra, e um estudo encontrou que só cerca de 27% das buscas se mantiveram iguais em execuções repetidas no Gemini ([EV-14](../../data/EVIDENCE.md#ev-14)).

Por isso, colete as perguntas de várias execuções, agrupe as que pedem a mesma coisa e passe cada grupo pelas cinco perguntas do [capítulo 4](04-page-section-or-nothing.md).

| Pergunta de fan-out sobre implantes | Decisão | Motivo |
|---|---|---|
| Quanto custa um implante? | `section` | Faz parte da escolha do tratamento |
| Ponte é melhor que implante? | `create` | O leitor está em um momento anterior, comparando dois tratamentos |
| Quem inventou o implante dentário? | `skip` | Nenhum paciente precisa disso para marcar uma consulta |

Criar uma página para cada variação de fan-out, com o objetivo principal de manipular posições ou respostas de IA, viola a política do Google sobre abuso de conteúdo em escala ([EV-02](../../data/EVIDENCE.md#ev-02)).

## Cobertura do site e cobertura da página são coisas diferentes

Dois estudos costumam ser citados juntos, e eles medem unidades diferentes.

- **Site:** em 42 topical maps, a parcela de temas em que um site ranqueia teve correlação com as citações dele em IA, de 0,33 no ChatGPT a 0,51 no AI Overviews ([EV-10](../../data/EVIDENCE.md#ev-10));
- **Página:** no ChatGPT, entre páginas muito relevantes para a busca, as que cobriam de 26% a 50% dos subtemas foram citadas em 38,2% das vezes, e as que cobriam todos, em 34,0% ([EV-11](../../data/EVIDENCE.md#ev-11)).

Os dois resultados são correlações publicadas por empresas que vendem software relacionado. A leitura prática deste repositório é deixar o mapa cobrir o assunto e deixar cada página cobrir bem a própria pergunta. O [capítulo 9](09-what-the-evidence-supports.md) explica até onde essa leitura vai.

## Onde a marca precisa estar descrita fora do site

Uma resposta de IA pode se apoiar em páginas que não são suas. O mapa planeja o site, e esta lista curta anda ao lado dele.

- **Perfis de empresa:** o mesmo nome, endereço, telefone e horário de funcionamento do site;
- **Diretórios e associações do setor:** a categoria em que você quer ser encontrado;
- **Páginas de parceiros, fornecedores e eventos:** uma frase que diz o que a empresa faz e onde;
- **Perfis das pessoas que assinam o conteúdo:** função, área e link para a empresa;
- **Avaliações e reportagens independentes:** você não as escreve, mas pode ler o que dizem e corrigir dados errados na origem.

Escreva uma única descrição da empresa, a partir de `source_context` (quem publica o site, o que oferece e como ganha dinheiro) e de `central_entity` (a única coisa de que o site inteiro trata), e use os mesmos fatos em todos os lugares. As palavras podem mudar. Os fatos, não.

## O que não prometer

- **Citação:** nenhum campo do mapa faz um sistema de IA citar uma página;
- **Estabilidade:** a resposta vista hoje pode ser diferente na próxima execução;
- **Posição como garantia:** um estudo encontrou que 38% das páginas citadas no AI Overviews também estão entre os 10 primeiros resultados da mesma busca ([EV-15](../../data/EVIDENCE.md#ev-15)), então posição e citação coincidem só em parte.

## Erros comuns

- **Listar entidades para preencher o campo:** se a página não diz nada sobre a entidade, remova-a;
- **Transformar toda pergunta em heading:** uma página com trinta perguntas perdeu a sua owner query;
- **Escrever "entre em contato" como resposta sobre preço:** informe uma faixa ou diga o que faz o preço mudar;
- **Planejar o mesmo unique input para dez páginas:** nesse caso, ele não é exclusivo de nenhuma delas.

## Próximo passo

Cada página já tem um propósito e algo a dizer. O próximo capítulo decide qual delas vem primeiro.
