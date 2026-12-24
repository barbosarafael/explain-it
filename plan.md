# Lesson plan: API vs MCP

Full version: 24 screens, 5 of them questions. The running example is booking a dentist appointment in a calendar.

Lesson text is in PT-BR, exactly as the learner sees it.

| Screen | Part | Title or question | Text or options |
|---|---|---|---|
| 1 | Parte técnica: API | API | A API é a porta de entrada de um sistema. O programa manda um pedido e recebe uma resposta. |
| 2 | Parte técnica: API | Endpoint: o endereço | Todo pedido vai para um endereço, o endpoint. Aqui, /eventos leva aos eventos da agenda. |
| 3 | Parte técnica: API | Método: a ação | O método diz o que fazer. No mesmo endereço, GET busca e POST cria. |
| 4 | Parte técnica: API | PATCH e DELETE | PATCH altera um evento que já existe. DELETE apaga o evento. |
| 5 | Parte técnica: API | Header: quem está pedindo | O header leva informações sobre o pedido. Aqui, leva a chave que prova quem você é. |
| 6 | Parte técnica: API | Body: os dados | O body leva os dados do evento. Eles vão em JSON, um formato de texto que os sistemas entendem. |
| 7 | Parte técnica: API | Status: o resultado | A resposta traz um número, o status. Com a chave, 201: criado; sem ela, 401: não autorizado. |
| 8 | Pausa: sua vez | Qual pedido cria um evento novo? | GET /eventos / POST /eventos / PATCH /eventos/7 |
| 9 | Parte técnica: MCP | O problema: cada API é de um jeito | Cada API tem endereços e regras próprias. Sem um padrão, cada app de IA precisa de uma ligação para cada sistema. |
| 10 | Parte técnica: MCP | MCP: um padrão só | MCP é um padrão aberto para ligar apps de IA a sistemas. Cada lado se adapta uma única vez. |
| 11 | Parte técnica: MCP | Host e client | O host é o app de IA que você usa. Dentro dele, cada client cuida de uma conexão. |
| 12 | Parte técnica: MCP | Server: a ponte | O server mostra à IA o que o sistema sabe fazer. Por trás, ele costuma chamar a API. |
| 13 | Parte técnica: MCP | Tool e resource | Uma tool é uma ação que a IA pode executar. Um resource é um conteúdo que ela pode ler. |
| 14 | Parte técnica: MCP | Prompt | No MCP, um prompt é um modelo pronto de instrução. Você escolhe um, e a IA já sabe o que fazer. |
| 15 | Parte técnica: MCP | tools/list: o que você oferece? | O client pergunta quais tools existem com tools/list. A resposta diz o que cada uma faz e quais dados ela pede. |
| 16 | Parte técnica: MCP | tools/call: faça isto | A IA escolhe a tool e preenche os dados. O client envia tudo com tools/call, em formato JSON-RPC. |
| 17 | Exemplo prático | Só com API | O programador escreve o pedido inteiro no código. Método, endpoint, header e body já ficam definidos. |
| 18 | Exemplo prático: sua vez | O dentista mudou para as 11h. Complete o pedido. | GET / POST / PATCH |
| 19 | Exemplo prático | Com MCP | Você pede em português, e a IA escolhe a tool. O server recebe e chama a mesma API. |
| 20 | Exemplo prático | MCP não substitui a API | O programador vai direto à API. A IA chega à mesma API passando pelo MCP. |
| 21 | Exemplo prático | Lado a lado | Na API, o programador define o pedido no código. No MCP, a IA escolhe a tool na hora. |
| 22 | Quiz: pergunta 1 de 3 | Você pede isso a um app de IA com MCP. Quem escolhe a tool? | O programador / O server / A IA |
| 23 | Quiz: pergunta 2 de 3 | Um site sem IA faz sempre este mesmo pedido. O que ele usa? | Só o MCP / Só a API / O MCP e a API |
| 24 | Quiz: pergunta 3 de 3 | Qual é a relação entre MCP e API? | O MCP pode usar a API / O MCP substitui a API / O MCP é igual à API |

## Known simplification

In the lesson, the programmer defines the request with an API and the AI picks the tool with MCP. That is the typical case, but an AI can also pick actions without MCP.

## Sources

- [MCP specification, version 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28/server)
- [MCP blog: version 2026-07-28](https://blog.modelcontextprotocol.io/posts/2026-07-28/)

The API part was not checked against an official source.
