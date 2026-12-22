[Sumário](README.md) · [Anterior](01-what-is-a-topical-map.md) · [Próximo](03-research.md) · [English](../en/02-before-the-map.md)

# Antes do mapa

Antes de listar qualquer tema do topical map (mapa de tópicos), escreva o source context (o contexto de quem publica), a central entity (entidade central), o público, o mercado e o que fica de fora. Essas cinco respostas preenchem o cabeçalho do mapa, e todas as decisões seguintes dependem delas.

Sem essas respostas, qualquer tema parece razoável. Com elas, a maioria dos temas duvidosos se resolve em uma linha.

Os exemplos deste capítulo usam uma empresa fictícia, a Northside Rug Care, que lava tapetes em Chicago. Alguns termos são conceitos de trabalho criados por profissionais da área. A coluna `origin` do [glossário](../../data/glossary.csv) dá o crédito de cada um.

## Source context

Source context diz quem publica o site, o que oferece e como ganha dinheiro. É um conceito de trabalho, e não uma métrica do Google ([EV-16, em inglês](../../data/EVIDENCE.md#ev-16)).

| | Exemplo |
|---|---|
| Ruim | Somos uma empresa apaixonada por tapetes e comprometida com a qualidade |
| Bom | Empresa de lavagem de tapetes com oficina própria. Ganha dinheiro com lavagem e conserto, com coleta em casa. Não vende tapetes |

A versão ruim serve para qualquer empresa, então não exclui nada. A versão boa já toma uma decisão, porque uma página que compara marcas de tapete não ajuda uma empresa que não vende tapetes.

Para testar o seu, tire o nome da empresa. Se a frase puder descrever um concorrente com outro modelo de negócio, acrescente de onde vem o dinheiro.

## Central entity

A central entity é a única coisa de que o site inteiro trata. Toda página deve ter com ela uma relação que você consiga dizer em voz alta.

| | Exemplo |
|---|---|
| Ruim | Casa, decoração e bem-estar |
| Bom | Limpeza de tapetes |

"Casa, decoração e bem-estar" são três assuntos, e cada um encheria um site. Com "limpeza de tapetes", uma página sobre traças em tapetes de lã tem relação clara. Uma página sobre como escolher cortinas não tem nenhuma.

Um negócio local pode usar a si mesmo como central entity, como faz a [clínica odontológica, em inglês](../../examples/dental-clinic/README.md). Um site que explica um assunto usa o assunto. Escolha uma e mantenha.

## Público

O público diz quem busca e o que essa pessoa precisa decidir. Idade e renda raramente ajudam aqui. A decisão ajuda.

| | Exemplo |
|---|---|
| Ruim | Mulheres e homens de 25 a 60 anos que cuidam da casa |
| Bom | Pessoas que têm um tapete de lã ou feito à mão, têm medo de estragá-lo e precisam decidir entre limpar em casa e mandar lavar |

A versão boa já sugere temas, como o que é seguro fazer em casa, quando parar e o que acontece na oficina.

Se dois públicos tomam decisões diferentes, cite os dois. Uma empresa que atende hotéis e famílias tem dois conjuntos de perguntas, mesmo quando o serviço é igual.

## Mercado

O mercado é o país, a região ou a cidade atendida. Ele decide o idioma, o lugar em que você lê os resultados de busca e quais páginas locais fazem sentido.

| | Exemplo |
|---|---|
| Ruim | Todo lugar |
| Bom | Chicago e os subúrbios cobertos pela rota de coleta |

Escreva o lugar em que a empresa consegue entregar, mesmo que ela espere crescer. Uma página informativa pode atrair leitores de outros países, mas o cabeçalho registra quem o negócio consegue atender hoje.

## Fora do escopo

O campo `out_of_scope` lista os temas que você decidiu não cobrir, cada um com um motivo. O validador avisa quando ele está vazio (regra TM10).

| | Exemplo |
|---|---|
| Ruim | Temas irrelevantes |
| Bom | Instalação de carpete, porque a empresa não tem instaladores e recusa esses pedidos |

Escreva os temas que alguém vai sugerir, aqueles próximos o bastante para tentar. "Física quântica" não precisa entrar na lista. "Como escolher um tapete" precisa.

Um tema pode sair da lista depois. Se a empresa começar a vender tapetes, o source context muda primeiro, e o item é revisto em seguida.

## O cabeçalho no arquivo

Os nomes dos campos ficam em inglês, e os textos podem ficar no seu idioma.

```json
{
  "name": "Northside Rug Care, uma empresa fictícia de lavagem de tapetes",
  "fictional": true,
  "source_context": "Empresa de lavagem de tapetes com oficina própria. Ganha dinheiro com lavagem e conserto, com coleta em casa. Não vende tapetes.",
  "central_entity": "limpeza de tapetes",
  "audience": "Pessoas que têm um tapete de lã ou feito à mão e precisam decidir entre limpar em casa e mandar lavar",
  "language": "pt-BR",
  "market": "Chicago e os subúrbios cobertos pela rota de coleta",
  "out_of_scope": [
    {"topic": "Instalação de carpete", "reason": "A empresa não tem instaladores e recusa esses pedidos."},
    {"topic": "Como escolher um tapete", "reason": "A empresa não vende tapetes, então o leitor não tem próximo passo aqui."}
  ]
}
```

## A mesma pergunta em dois sites

Veja a pergunta "como tirar mancha de vinho tinto de tapete de lã". Ela faz sentido para os dois sites abaixo, e o mapa a trata de formas diferentes.

| | Empresa de lavagem de tapetes | Loja virtual de tapetes |
|---|---|---|
| Como ganha dinheiro | Lavagem e conserto | Venda de tapetes novos |
| Do que o leitor precisa em seguida | Saber se a mancha ainda sai e quem consegue tirar | Saber qual material é mais fácil de manter |
| Decisão | `create`, com página própria na seção outer (páginas que apoiam o negócio) | `section` do guia de cuidados que acompanha os produtos |
| O que a empresa pode acrescentar | Fotos de manchas que tratou e os casos que recusou | Instruções de cuidado dos materiais que vende |
| Para onde a página leva | Para a página sobre lavagem de tapetes de lã | Para os tapetes sugeridos para sala de jantar |

A busca é a mesma dos dois lados, e o volume de busca também. O source context muda a decisão, o conteúdo e o link. Por isso copiar o mapa de outro site dá resultado ruim, mesmo quando os dois tratam do mesmo assunto.

## Erros comuns

- **Copiar o slogan:** frases institucionais não excluem nenhum tema;
- **descrever a empresa que você quer ser:** o mapa pediria páginas sem nada real por trás;
- **preencher o cabeçalho sem ajuda:** pergunte a quem vende e a quem atende o telefone, porque essas pessoas sabem quais pedidos são recusados;
- **mudar o cabeçalho para encaixar um tema:** se um tema popular não cabe, ele vai para `out_of_scope`, e o cabeçalho fica como está.

## Próximo passo

Com o cabeçalho pronto, colete os temas. O próximo capítulo lista as fontes por ordem de confiança e mostra como registrar um número para que outras pessoas possam conferi-lo.
