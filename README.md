# PathFinder AI

Projeto da disciplina de Inteligência Artificial — Ciência da Computação, Instituto Federal de Sergipe (IFS), Campus Itabaiana.

**Versão atual:** v0.2 — Protótipo 1: corpo do sistema.

## Integrante

- Kauan Gutierrez Santos Estacio

## Descrição

O PathFinder AI propõe um simulador de algoritmos de busca cega e heurística em mapas bidimensionais com obstáculos. O usuário poderá definir uma origem e um destino e visualizar os estados explorados e o caminho encontrado. O objetivo é comparar BFS, DFS e A* quanto ao número de estados explorados, comprimento, custo do caminho e tempo de execução. UCS e Greedy são extensões opcionais.

## Tecnologias

- Python 3.10 ou superior.
- Tkinter (interface gráfica prevista).
- unittest (testes unitários da infraestrutura).
- Git e GitHub (versionamento).

## Estrutura do projeto

```text
PathFinder-AI/
├── docs/
│   ├── definicao-projeto.pdf
│   └── diagrama-classes.puml
├── pathfinder/
│   ├── __init__.py
│   ├── model.py
│   └── search.py
├── tests/
│   ├── __init__.py
│   └── test_model.py
├── main.py
├── README.md
├── requirements.txt
└── .gitignore
```

## Instalação e execução (Windows / PowerShell)

Abra a pasta do projeto no VS Code. Crie o ambiente virtual e execute o programa:

```powershell
python --version
python -m venv .venv
.\.venv\Scripts\python.exe main.py
```

Não há dependências externas nesta fase. A ativação do ambiente virtual é opcional. Para verificar o Tkinter:

```powershell
.\.venv\Scripts\python.exe -m tkinter
```

## Documentação

- [Documento de definição e UML](docs/definicao-projeto.pdf)
- [Diagrama de classes em PlantUML (fonte editável)](docs/diagrama-classes.puml)

## Resultados da Fase 01

A execução inicial e o teste do Tkinter foram confirmados pelo integrante responsável pela configuração local. Saída esperada do programa inicial:

```text
PathFinder AI
Ambiente configurado com sucesso!
```

Durante a configuração, o PowerShell bloqueou a execução de `Activate.ps1` com `PSSecurityException`. O ambiente pode ser utilizado sem ativação, chamando diretamente o executável Python da pasta `.venv`. A configuração e os testes locais foram posteriormente confirmados como concluídos.

Na Fase 01, ainda não existiam mapa funcional, algoritmos de busca, interface própria ou testes unitários da lógica.

## Fase 02 — Protótipo 1: corpo do sistema (03/12/2026)

A infraestrutura do mapa foi desenvolvida em um modelo de estudo orientado a objetos. O mapa é retangular, com coordenadas iniciadas em zero, quatro direções de movimento e custo unitário por movimento.

| Classe | Responsabilidade |
| --- | --- |
| `Position` | Coordenadas imutáveis (linha e coluna). |
| `Grid` | Dimensões, origem, destino, obstáculos e vizinhos válidos. |
| `SearchResult` | Estrutura dos futuros resultados e métricas. |
| `SearchAlgorithm` | Contrato abstrato do método `search`. |
| `BFS`, `DFS`, `AStar` | Especializações com assinaturas, sem implementação da busca. |

### Exemplo de execução

Entrada definida em `main.py`: mapa 6 × 8, origem (1, 1), destino (4, 6) e obstáculos em (2, 2), (2, 3), (2, 4) e (3, 4).

Saída observada no ambiente de validação do modelo:

```text
PathFinder AI - Fase 02
. . . . . . . .
. S . . . . . .
. . # # # . . .
. . . . # . . .
. . . . . . D .
. . . . . . . .
S: origem | D: destino | #: obstáculo | .: livre | B: ambos
Vizinhos livres da origem: [Position(row=0, col=1), Position(row=2, col=1), Position(row=1, col=0), Position(row=1, col=2)]
Algoritmos de busca: ainda não implementados.
```

### Testes unitários

```powershell
.\.venv\Scripts\python.exe -m unittest discover -s tests -v
```

Resultado observado no ambiente de validação do modelo: 19 testes executados, 19 aprovados, sem falhas ou erros.

```text
Ran 19 tests
OK
```

Cobertura funcional: igualdade e imutabilidade de posições, dimensões, limites, origem e destino, obstáculos, vizinhos, encapsulamento, representação textual e contratos de busca.

### Cenários manuais e tratamento de erros

| Cenário verificado no modelo | Resultado |
| --- | --- |
| Criar mapa 10 × 10 | 10 linhas de 10 células. |
| Definir origem em (0, 0) | Origem registrada no canto superior esquerdo. |
| Tentar bloquear a origem | `ValueError`: Origem e destino não podem ser bloqueados. |

O último caso representa uma entrada inválida rejeitada corretamente, não uma falha do teste.

O integrante deve conferir os resultados no ambiente local e registrar eventuais diferenças.

### Limitações atuais

- A interação ocorre pelo terminal e as alterações do cenário são feitas no código.
- O sistema não executa busca de caminhos: os métodos dos algoritmos lançam `NotImplementedError`.
- Não existem métricas reais de desempenho dos algoritmos nem interface gráfica própria nesta versão.
- O mapa não possui pesos variáveis ou movimentos diagonais.

## Planejamento

- Fase 01 — definição, UML, ambiente e repositório.
- Fase 02 — classes base, mapa e testes iniciais.
- Fase 03 — algoritmos de busca, integração e testes da lógica.
- Fase 04 — interface, refinamento, avaliação e apresentação.
