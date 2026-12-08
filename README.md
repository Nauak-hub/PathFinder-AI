# PathFinder AI

Projeto da disciplina de Inteligência Artificial — Ciência da Computação, Instituto Federal de Sergipe (IFS), Campus Itabaiana.

## Integrante

- Kauan Gutierrez Santos Estacio

## Descrição

O PathFinder AI propõe um simulador de algoritmos de busca cega e heurística em mapas bidimensionais com obstáculos. O usuário poderá definir uma origem e um destino e visualizar os estados explorados e o caminho encontrado. O objetivo é comparar BFS, DFS e A* quanto ao número de estados explorados, comprimento, custo do caminho e tempo de execução. UCS e Greedy são extensões opcionais.

## Tecnologias

- Python 3.10 ou superior.
- Tkinter (interface gráfica prevista).
- unittest (testes unitários previstos).
- Git e GitHub (versionamento).

## Estrutura do projeto

```text
PathFinder-AI/
├── docs/
│   ├── definicao-projeto.pdf
│   └── diagrama-classes.puml
├── pathfinder/
│   └── __init__.py
├── tests/
│   └── __init__.py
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

Nesta fase, ainda não existem mapa funcional, algoritmos de busca, interface própria ou testes unitários da lógica. Não há métricas de busca a apresentar.

## Planejamento

- Fase 01 — definição, UML, ambiente e repositório.
- Fase 02 — classes base, mapa e testes iniciais.
- Fase 03 — algoritmos de busca, integração e testes da lógica.
- Fase 04 — interface, refinamento, avaliação e apresentação.
