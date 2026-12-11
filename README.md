# Monitor de Sistemas

Projeto desenvolvido em Python para monitorar o uso de recursos do computador, como CPU, memória RAM e disco, identificando situações de utilização elevada e registrando alertas.

O projeto também possui suporte ao Docker e Docker Compose, permitindo executar a aplicação em containers.

## Funcionalidades

- Monitoramento do uso da CPU.
- Monitoramento do uso da memória RAM.
- Monitoramento do uso do disco.
- Configuração de limites personalizados por meio de arquivo JSON.
- Identificação de utilização elevada dos recursos.
- Identificação de recursos próximos dos limites configurados.
- Identificação da normalização dos recursos.
- Prevenção de alertas repetidos.
- Registro de alertas em arquivos de log com rotação.
- Armazenamento do histórico de monitoramento em arquivo CSV.
- Consulta ao histórico de utilização dos recursos.
- Análise estatística dos dados históricos.
- Geração de gráficos de utilização da CPU.
- Interface interativa por meio de menu no terminal.
- Execução da aplicação utilizando Docker e Docker Compose.
- Persistência dos arquivos de histórico e log por meio de volumes.

## Tecnologias utilizadas

- Python
- psutil — coleta de informações do sistema.
- Matplotlib — geração de gráficos.
- unittest — testes automatizados.
- unittest.mock — simulação de funções durante os testes.
- Coverage.py — análise da cobertura dos testes.
- Git e GitHub — versionamento e hospedagem do projeto.
- GitHub Actions — integração contínua e execução automatizada dos testes.
- Docker — criação e execução de containers.
- Docker Compose — gerenciamento da execução da aplicação.
- Linux (Ubuntu) — ambiente de desenvolvimento.
- JSON e CSV — configuração e armazenamento do histórico.
- Logging — registro de eventos e alertas.

## Estrutura do projeto

O projeto foi organizado em módulos para separar as responsabilidades e facilitar a manutenção do código.

| Arquivo | Responsabilidade |
|---|---|
| `monitor.py` | Executa o programa e coordena os módulos. |
| `coleta.py` | Realiza a coleta dos dados de CPU, memória RAM e disco. |
| `configuracao.py` | Carrega e valida as configurações do programa. |
| `config.json` | Armazena os limites dos recursos e o intervalo de monitoramento. |
| `funcoes.py` | Contém funções de validação, identificação e controle de alertas. |
| `interface.py` | Apresenta as informações e o menu no terminal. |
| `logs.py` | Configura o sistema de registro de eventos e alertas. |
| `historico.py` | Registra e consulta o histórico de utilização dos recursos. |
| `analise.py` | Calcula estatísticas dos dados históricos. |
| `graficos.py` | Gera gráficos de utilização da CPU. |
| `test_*.py` | Arquivos de testes unitários e de integração. |
| `test_integracao.py` | Testa a integração entre os módulos do projeto. |
| `requirements.txt` | Lista as dependências do projeto e desenvolvimento. |
| `requirements-docker.txt` | Lista as dependências necessárias para a imagem Docker. |
| `Dockerfile` | Define a construção da imagem Docker. |
| `.dockerignore` | Define os arquivos ignorados durante a construção da imagem. |
| `compose.yaml` | Define a configuração de execução com Docker Compose. |
| `.coveragerc` | Define as configurações da ferramenta Coverage.py. |
| `.gitignore` | Define os arquivos e diretórios ignorados pelo Git. |
| `setup.cfg` | Armazena configurações utilizadas pelas ferramentas do projeto. |
| `.github/workflows/test.yml` | Configura a execução automatizada dos testes pelo GitHub Actions. |

## Requisitos

Para execução local:

- Linux (Ubuntu ou outra distribuição).
- Python 3.14 ou superior.
- pip (gerenciador de pacotes Python).

Para execução com containers:

- Docker.
- Docker Compose.

## Instalação local

Clone o repositório:

```bash
git clone https://github.com/luizrgoivinho-cmd/-monitor-sistema.git
```

Entre na pasta do projeto:

```bash
cd ./-monitor-sistema
```

Crie um ambiente virtual:

```bash
python3 -m venv .venv
```

Ative o ambiente virtual:

```bash
source .venv/bin/activate
```

Instale as dependências:

```bash
python -m pip install --upgrade pip
pip install -r requirements.txt
```

## Execução local

Execute o programa:

```bash
python monitor.py
```

## Execução com Docker

O projeto possui um Dockerfile que permite construir uma imagem contendo o ambiente necessário para executar a aplicação.

### Construir a imagem

Na raiz do projeto, execute:

```bash
sudo docker build -t monitor-sistemas .
```

### Executar o container

```bash
sudo docker run -it --rm -v "$(pwd):/app" monitor-sistemas
```

O volume compartilha a pasta do projeto com o container, permitindo preservar os arquivos de histórico e log no computador.

## Execução com Docker Compose

O Docker Compose facilita a execução da aplicação sem precisar informar manualmente todas as configurações do container.

### Iniciar a aplicação

Em ambientes Linux com servidor gráfico X11, libere temporariamente o acesso gráfico:

```bash
xhost +local:docker
```

Execute a aplicação:

```bash
sudo docker compose run --rm monitor
```

A configuração utiliza um volume para compartilhar a pasta do projeto com o container, permitindo preservar os arquivos de histórico e log no computador.

O acesso gráfico permite utilizar a funcionalidade de geração de gráficos da aplicação.

Após terminar de utilizar a aplicação, revogue a autorização gráfica:

```bash
xhost -local:docker
```

**Observação:** o acesso gráfico depende de um ambiente Linux com X11 e de uma variável `DISPLAY` configurada. Em ambientes Wayland ou sem interface gráfica, podem ser necessários ajustes adicionais.

## Configuração dos limites

Ao iniciar o programa, o usuário pode escolher entre utilizar os limites padrão ou personalizar os valores de utilização dos recursos.

Os limites podem ser configurados individualmente para:

- CPU.
- Memória RAM.
- Disco.

O valor padrão é de 80%, mas o usuário pode definir um limite entre 0 e 100%.

Quando o uso de um recurso ultrapassa o limite configurado, o programa identifica a situação como um alerta.

## Histórico de monitoramento

O programa armazena os dados coletados durante o monitoramento no arquivo `historico.csv`.

Cada registro contém:

- Data da coleta.
- Horário da coleta.
- Utilização da CPU.
- Utilização da memória RAM.
- Utilização do disco.

Esses registros permitem consultar o histórico de utilização dos recursos e realizar análises estatísticas.

## Registro de alertas

O programa registra os alertas e as normalizações dos recursos no arquivo `alerta.log`.

Cada registro contém:

- Data e horário do evento.
- Recurso monitorado.
- Percentual de utilização.
- Situação identificada.

Exemplo:

```text
2026-12-01 14:47:23,325 - WARNING - Uso do disco elevado: 77.0%
2026-12-01 14:48:10,125 - WARNING - Disco normalizado: 48.0%
```

O arquivo permite consultar o histórico de eventos identificados pelo monitor.

## Testes automatizados

O projeto utiliza a biblioteca `unittest`, nativa do Python, para verificar o funcionamento das funções e a integração entre os módulos.

Atualmente, o projeto possui **110 testes automatizados**, distribuídos entre testes unitários e testes de integração.

Os testes verificam:

- Validação dos limites de utilização.
- Escolha entre limites padrão e personalizados.
- Identificação de uso elevado da CPU, memória RAM e disco.
- Identificação de recursos próximos dos limites configurados.
- Identificação de situações normais e normalização dos recursos.
- Controle de alertas repetidos.
- Registro de alertas e configuração do sistema de logging.
- Configuração da rotação dos arquivos de log.
- Coleta de dados da CPU, memória RAM e disco.
- Registro e consulta do histórico de monitoramento em CSV.
- Cálculo de médias e valores máximos de utilização dos recursos.
- Geração de gráficos de utilização da CPU.
- Apresentação das informações e funcionamento do menu no terminal.
- Configuração dos limites durante a inicialização do monitor.
- Integração entre coleta, processamento dos dados e apresentação das informações.
- Comportamento do monitor diante de alertas e normalizações.

Os testes de coleta utilizam `unittest.mock` para simular as chamadas da biblioteca `psutil`, permitindo verificar o comportamento das funções sem depender dos valores reais do computador.

Os testes de integração utilizam simulações para verificar o funcionamento do `monitor.py`, incluindo a coleta dos recursos, identificação de alertas e prevenção de registros repetidos.

### Executar todos os testes

Com o ambiente virtual ativado, execute:

```bash
python -m unittest discover -v
```

### Executar os testes de um módulo específico

Testes das funções:

```bash
python -m unittest -v test_funcoes.py
```

Testes da coleta:

```bash
python -m unittest -v test_coleta.py
```

Testes da interface:

```bash
python -m unittest -v test_interface.py
```

Testes de integração:

```bash
python -m unittest -v test_integracao.py
```

Testes do monitor:

```bash
python -m unittest -v test_monitor.py
```

### Análise de cobertura dos testes

O projeto utiliza o Coverage.py para medir a cobertura dos testes automatizados, identificando quais partes do código foram executadas durante os testes.

Para executar os testes com análise de cobertura:

```bash
coverage erase
coverage run -m unittest discover -v
```

Para visualizar o relatório:

```bash
coverage report -m
```

O projeto alcançou **100% de cobertura de código** nos módulos configurados para análise, incluindo a verificação de linhas e desvios condicionais (*branches*).

## Integração contínua

O projeto utiliza GitHub Actions para automatizar a execução dos testes a cada atualização enviada para a branch `master`.

O fluxo automatizado realiza:

- Preparação do ambiente Python.
- Instalação das dependências.
- Execução dos 110 testes automatizados.
- Verificação da cobertura de código.
- Validação do requisito mínimo de 100% de cobertura.

Essa automação ajuda a identificar problemas antes que alterações sejam integradas ao repositório principal.