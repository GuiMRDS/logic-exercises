# Trilha 2: Lógica, Estruturas de Dados, Sistemas e Arquitetura

As pastas seguem a mesma estrutura do repositório. É só copiar `Tests/` e `Desafios/` para a raiz:
os níveis 10 a 12 continuam a numeração dos seus `Tests` (do 29 em diante).

## Como funciona cada exercício

- O enunciado, a entrada e a saída esperada ficam nos comentários do topo, igual aos seus.
- A função ou classe já vem declarada com `pass`. Você escreve a solução no lugar.
- No final de cada arquivo há testes. Rode o arquivo:

```
python "Desafios/Lógica/01. Número de Armstrong.py"
```

Se aparecer `✅ Todos os testes passaram!`, está certo. Se aparecer `AssertionError`, a linha indica qual caso falhou.

- Exercícios em JS: entre na pasta e rode `node test.js`.
- A pasta `Gabarito/` tem uma solução para cada exercício. Tente resolver antes de abrir.

## Ordem sugerida

| #                                  | Exercício                           | Treina                                                              |
| ---------------------------------- | ----------------------------------- | ------------------------------------------------------------------- |
| **Lógica**                         |                                     |                                                                     |
| 01                                 | Número de Armstrong                 | `%`, `//`, laços                                                    |
| 02                                 | Sequência de Collatz                | while, condição de parada                                           |
| 03                                 | Conversor de bases                  | divisões sucessivas                                                 |
| 04                                 | Números romanos                     | tabela de conversão, olhar o próximo item                           |
| 05                                 | Validador de CPF                    | algoritmo de dígito verificador                                     |
| 06                                 | Anagramas                           | contagem com dicionário                                             |
| 07                                 | Troco com menos notas               | algoritmo guloso (use no seu `CaixaEletronico.py`)                  |
| 08                                 | Pirâmide                            | laços aninhados, formatação                                         |
| 09                                 | Compressão de texto                 | percorrer string com estado                                         |
| 10                                 | Girar matriz                        | índices em matriz                                                   |
| **Estruturas de dados** (`Tests/`) |                                     |                                                                     |
| 29–31                              | Stack e Queue                       | pilha, fila, complexidade amortizada                                |
| 32–34                              | Árvore Binária                      | recursão, BFS, propriedades de BST                                  |
| 35–37                              | Grafos                              | BFS, DFS em grid, ordenação topológica                              |
| **Sistemas**                       |                                     |                                                                     |
| 01                                 | Conta bancária                      | classes, exceções, extrato (evolução do `CaixaEletronico.py`)       |
| 02                                 | Estacionamento                      | regras de cobrança, horas                                           |
| 03                                 | Biblioteca                          | várias regras de negócio ao mesmo tempo                             |
| 04                                 | Urna eletrônica                     | dicionários no lugar de variáveis (evolução do `SistemaVotacao.py`) |
| 05                                 | Controle de estoque (JS)            | JSON, `map`/`filter`/`reduce` (continuação do seu Exercício 4)      |
| 06                                 | Carrinho de compras                 | cupons, frete, estado que muda                                      |
| **Arquitetura**                    |                                     |                                                                     |
| 01                                 | Separar responsabilidades           | SRP, refatorar sem quebrar comportamento                            |
| 02                                 | Strategy: cálculo de frete          | trocar if/elif por classes, Aberto/Fechado                          |
| 03                                 | Repository e injeção de dependência | separar regra de negócio de persistência                            |
| 04                                 | Observer: eventos do pedido         | desacoplar com eventos                                              |
| 05                                 | Camadas MVC (JS)                    | Controller → Service → Repository (como no `projetoAgenda`)         |
| 06                                 | Design: encurtador de URL           | design de sistema: API, banco, cache, base62                        |
