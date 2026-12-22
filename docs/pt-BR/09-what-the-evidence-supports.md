[Sumário](README.md) · [Anterior](08-measurement-and-maintenance.md) · [English](../en/09-what-the-evidence-supports.md)

# O que a evidência sustenta

A evidência sustenta planejar páginas por propósito, ligá-las entre si e evitar uma página para cada variação de uma busca. Ela não sustenta uma nota de topical authority (autoridade em um assunto), um número ideal de páginas nem garantia de citação. Este capítulo percorre a [tabela de evidências](../../data/EVIDENCE.md) (em inglês) e diz o que cada grupo de fontes consegue sustentar.

## O que o Google diz

Estas entradas vêm da documentação do próprio Google, por isso são as que têm mais peso aqui. Elas também trazem poucos números.

- **O fan-out existe:** o AI Overviews e o AI Mode usam um conjunto de buscas relacionadas para trazer mais resultados, e as buscas de cada resposta não são publicadas ([EV-01](../../data/EVIDENCE.md#ev-01));
- **Variações não são um plano:** criar conteúdo separado para cada variação, com o objetivo principal de manipular posições ou respostas de IA, viola uma política ([EV-02](../../data/EVIDENCE.md#ev-02)), e nenhum número de páginas define o abuso ([EV-03](../../data/EVIDENCE.md#ev-03));
- **Páginas locais parecidas precisam ter utilidade:** o abuso de páginas de entrada (doorway abuse) é criar, para buscas parecidas, páginas menos úteis do que a página para a qual elas levam, e ter páginas para várias cidades não é abuso por si só ([EV-17](../../data/EVIDENCE.md#ev-17));
- **Foco é uma pergunta:** a autoavaliação pergunta se o site tem um propósito ou foco principal, e isso não é uma métrica ([EV-04](../../data/EVIDENCE.md#ev-04));
- **Links importam para todas as páginas:** cada página importante para você deve receber link de outra página do site, e não há número ideal de links ([EV-05](../../data/EVIDENCE.md#ev-05)).

## O que as patentes e o vazamento mostram

Uma patente mostra o que uma empresa protegeu. Um documento vazado mostra que um campo existia. Nenhum dos dois mostra o que está em uso hoje.

| Fonte | O que mostra | O que não mostra |
|---|---|---|
| Patente sobre variantes de busca ([EV-07](../../data/EVIDENCE.md#ev-07)) | Um modelo treinado pode gerar variantes de uma busca no momento em que ela é feita | Que esse método produz o fan-out do AI Mode |
| Pedido de patente sobre sessões de busca ([EV-08](../../data/EVIDENCE.md#ev-08)) | Uma sessão pode manter o estado do usuário ao longo dos turnos de uma conversa | Que o produto funciona assim |
| Documentação vazada ([EV-09](../../data/EVIDENCE.md#ev-09)) | Existem atributos chamados `siteFocusScore` e `siteRadius` | Se são usados, onde ou com que peso |

## O que os estudos de fornecedores mediram

Todos os estudos da tabela foram publicados por uma empresa com produto relacionado. Isso não torna os dados errados, mas é motivo para ler os limites primeiro.

| Estudo | O que foi comparado | Resultado |
|---|---|---|
| [EV-12](../../data/EVIDENCE.md#ev-12) | Posição na recuperação e citação no ChatGPT | 58,4% citadas na primeira posição, 14,2% na décima |
| [EV-13](../../data/EVIDENCE.md#ev-13) | Páginas que ranqueiam para a busca principal e pelo menos uma busca de fan-out, em comparação com só a busca principal | 161% mais chance de citação no AI Overviews |
| [EV-14](../../data/EVIDENCE.md#ev-14) | Buscas de fan-out em execuções repetidas no Gemini | Cerca de 27% se mantiveram iguais |
| [EV-15](../../data/EVIDENCE.md#ev-15) | Páginas citadas no AI Overviews e os 10 primeiros resultados da mesma busca | 38% também estão entre os 10 primeiros |

EV-12, EV-13 e EV-15 mostram coisas que acontecem juntas. Uma página que ranqueia para mais buscas também pode ser melhor, mais antiga ou mais conhecida, e os estudos não separam esses motivos.

## Cobertura do site e cobertura da página

Dois estudos parecem discordar. Um associa cobertura ampla a mais citações. O outro encontra que cobrir tudo não sai na frente. Eles medem unidades diferentes.

| | [EV-10](../../data/EVIDENCE.md#ev-10) | [EV-11](../../data/EVIDENCE.md#ev-11) |
|---|---|---|
| Unidade | O site | A página |
| Pergunta | Sites que ranqueiam para mais temas de um mapa recebem mais citações em IA? | Entre páginas muito relevantes para a busca, cobrir mais subtemas acompanha mais citações? |
| Resultado | Correlações de 0,51 no AI Overviews, 0,48 no AI Mode, 0,36 no Gemini e 0,33 no ChatGPT | 38,2% citadas com 26% a 50% dos subtemas, 34,0% citadas com 100% |
| Sistemas | Quatro | Só o ChatGPT |
| Principal limite | Não mostra causa, e quem publicou vende software de topical map | Um só produto, quase sempre só dois subtemas por busca, e quem publicou vende software de conteúdo |

Um site pode cobrir um assunto inteiro com páginas que cobrem, cada uma, uma parte dele. Os dois resultados podem ser verdadeiros ao mesmo tempo.

Daí vem o conselho que atravessa este guia, que é distribuir a cobertura entre páginas com foco. **Essa é uma interpretação deste repositório.** Ela junta duas correlações medidas por empresas diferentes, com amostras diferentes e unidades diferentes. Nenhum estudo da tabela testou a combinação.

O estudo por página também é mais estreito do que o resumo que circula dele. Nele, 88,6% das buscas geraram exatamente duas buscas de fan-out, então cobrir todas costumava ser responder a duas perguntas. Ele não mostra que guias longos perdem citações.

Outras duas explicações continuam em aberto. Marcas conhecidas podem ranquear para mais temas e ser mais citadas por serem conhecidas. E a diferença entre 38,2% e 34,0% é pequena, então não justifica cortar conteúdo que os leitores usam.

Páginas com foco também têm um lado prático que não depende desses números. A owner query (a busca dona da página) continua clara, e cada fato tem um só lugar para ser atualizado.

## Respostas curtas a afirmações comuns

### O Google tem uma nota de topical authority?

O Google não publicou nenhuma. Ele descreveu um sistema chamado topic authority, usado em buscas com caráter de notícia em áreas especializadas, e o texto trata de veículos de notícia ([EV-06](../../data/EVIDENCE.md#ev-06)).

### Cobrir o fan-out inteiro ajuda?

Não há evidência aqui de que ajude. No estudo por página, a cobertura completa não teve a maior taxa de citação ([EV-11](../../data/EVIDENCE.md#ev-11)). A própria lista também muda de uma execução para outra ([EV-14](../../data/EVIDENCE.md#ev-14)), então não existe um todo estável a cobrir.

### Um site precisa de um certo número de páginas?

Nenhuma fonte da tabela dá um número. O mapa dá o número do seu caso, depois de separar os temas que viraram seção ou ficaram de fora.

### Ranquear no Google garante uma citação?

Não. Em um estudo, 38% das páginas citadas no AI Overviews também estavam entre os 10 primeiros resultados da mesma busca ([EV-15](../../data/EVIDENCE.md#ev-15)). As demais vieram de fora desse grupo.

### Source context é um conceito do Google?

Não. Source context (quem publica o site, o que oferece e como ganha dinheiro) é um conceito de trabalho de um profissional da área, baseado em estudos de caso sem grupo de controle ([EV-16](../../data/EVIDENCE.md#ev-16)). Este repositório o usa porque ele ajuda a dizer não a um tema.

## O que ninguém fora dessas empresas sabe ainda

- **Pesos:** se uma medida de foco participa do ranqueamento, e quanto;
- **Fan-out real:** quais buscas foram geradas para uma determinada resposta;
- **Causa:** se acrescentar a um site os temas que faltam aumenta as citações dele, com todo o resto igual;
- **Transferência:** se um resultado medido no ChatGPT vale no Gemini ou no AI Mode;
- **Duração:** quanto tempo vai durar um padrão visto em 2026.

Um teste no seu próprio site vale mais do que uma média emprestada. Mude um grupo de páginas, mantenha um grupo parecido como está, registre a data e repita a medição.

Se você conhece uma fonte que corrige uma entrada da tabela, abra uma issue com o link.
