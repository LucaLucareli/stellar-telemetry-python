# Data Structures and Algorithms - Space Mission Monitor

Este projeto é uma solução em Python para o monitoramento de uma missão espacial experimental, desenvolvido como parte da *Global Solution* acadêmica. O sistema interativo via terminal permite coletar dados de sensores, aplicar regras de negócio automáticas e exibir alertas em tempo real.

## Objetivo do Projeto
Desenvolver um sistema capaz de registrar e monitorar os sinais vitais de uma nave espacial (Temperatura, Energia e Comunicação).

## Regras de Negócio e Alertas Automáticos
O sistema analisa os dados coletados e dispara alertas no terminal para as seguintes situações críticas:
- **Temperatura > 80ºC:** `[!] Alerta de superaquecimento`
- **Energia < 20%:** `[!] Economia de energia`
- **Comunicação inativa (0):** `[!] Falha de comunicação`

## Funcionalidades
1. **Inserir Dados:** Coleta leituras manuais dos sensores através do terminal.
2. **Visualizar Status:** Exibe os últimos dados armazenados na memória.
3. **Executar Análise:** Verifica os dados ativos contra as regras de negócio.
4. **Histórico das Leituras:** Exibe a lista completa de leituras registradas no sistema.
5. **(Bônus) Simulação Contínua:** Módulo "secreto" (`Opção 99`) que gera dados aleatórios para os sensores em loop contínuo, simulando a telemetria ao vivo da nave.
6. **(Bônus) Cores e Animações no Terminal:** Elementos visuais implementados para dar dinamismo à interface de linha de comando (CLI), facilitando a identificação rápida de anomalias nos sensores.

## Arquitetura e Padrões (Design Patterns)
O código está com separação de responsabilidades nas seguintes camadas:

* **`domain/` (Domínio):** Contém os dados puros. Utiliza `dataclasses` (`SensorReading`) e `Enums` (`CommunicationStatus`).
* **`core/` (Regras de Negócio):** O módulo `monitor.py` possui a classe `SpaceMissionMonitor`, que armazena os estados e realiza a análise dos sensores isoladamente. A lógica de negócio é agnóstica à interface (não utiliza `prints`), retornando apenas listas de alertas.
* **`ui/` (Interface):** O módulo `console.py` centraliza tudo que é visual.
* **`main.py` (Controller/Entry Point):** Atua como o maestro, instanciando as regras de negócio e plugando-as nos comandos recebidos pela Interface Gráfica (Terminal).

## Explicação da Lógica Utilizada
A lógica do sistema é regida por um **laço de repetição contínuo** (`while True`) presente no arquivo principal, mantendo o usuário conectado ao menu. O roteamento das opções do usuário é feito através de **estruturas condicionais** (`if/elif/else`). 

Os dados lidos no teclado são transformados em objetos (instâncias da `dataclass SensorReading`) e salvos sequencialmente em uma **Lista** dentro da classe `SpaceMissionMonitor`, funcionando como o banco de dados em memória desta aplicação. A análise de risco (regras de negócio) aplica blocos `if` independentes para identificar múltiplas falhas simultâneas, retornando à interface a coleção exata de alertas necessários.

## Fluxograma Simples

```mermaid
flowchart TD
    A[Início do Programa] --> B(Exibir Menu Principal)
    B --> C{Escolher Opção}
    C -->|Opção 1| D[Inserir Dados Sensor]
    D --> E[Salvar na Memória / Lista]
    E --> B
    C -->|Opção 2| F[Recuperar Última Leitura]
    F --> G[Mostrar Status na Tela]
    G --> B
    C -->|Opção 3| H[Analisar Dados Atuais]
    H --> I{Temperatura > 80? <br/> Energia < 20? <br/> Com inativa?}
    I -->|Sim| J[Retornar Alertas Vermelhos]
    I -->|Não| K[Retornar Status Verde/OK]
    J --> L[Exibir Resultado Análise]
    K --> L
    L --> B
    C -->|Opção 4| M[Percorrer Lista Histórico - for]
    M --> B
    C -->|Opção 5| N[Quebrar Laço - break]
    N --> O[Fim da Execução]
```

## Como Executar

### Pré-requisitos
- Python 3.8+ instalado na máquina. (O projeto não utiliza bibliotecas externas, apenas a biblioteca padrão do Python).

### Passos
1. Abra o seu terminal.
2. Clone ou navegue até o diretório raiz do projeto.
3. Execute o script principal:

```bash
python3 main.py
```

## Desenvolvido por: 
| Nome                       | RM     |
| -------------------------- | ------ |
| Luca Almeida Lucareli      | 569061 |
| Henrique Almeida Lucareli  | 569183 |
| Enzo Seiji Delgado Tabuchi | 573156 |
