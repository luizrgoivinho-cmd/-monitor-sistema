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
- Execução do monitoramento em segundo plano como serviço Linux utilizando systemd.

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
- systemd — gerenciamento da execução do monitor como serviço em segundo plano no Linux.
- JSON e CSV — configuração e armazenamento do histórico.
- Logging — registro de eventos e alertas.

## Estrutura do projeto

O projeto foi organizado em módulos para separar as responsabilidades e facilitar a manutenção do código.

| Arquivo | Responsabilidade |
|---|---|
| `monitor.py` | Executa o programa e coordena os módulos. |
| `servico.py` | Inicia o monitoramento diretamente, sem o menu interativo, permitindo sua execução como serviço em segundo plano. |
| `coleta.py` | Realiza a coleta dos dados de CPU, memória RAM e disco. |
| `configuracao.py` | Carrega e valida as configurações do programa. |
| `caminhos.py` | Define o diretório utilizado para armazenar os dados da aplicação. |
| `config.json` | Armazena os limites dos recursos e o intervalo de monitoramento. |
| `funcoes.py` | Contém funções de validação, identificação e controle de alertas. |
| `interface.py` | Apresenta as informações e o menu no terminal. |
| `logs.py` | Configura o sistema de registro de eventos e alertas. |
| `historico.py` | Registra e consulta o histórico de utilização dos recursos. |
| `analise.py` | Calcula estatísticas dos dados históricos. |
| `graficos.py` | Gera gráficos de utilização da CPU. |
| `test_*.py` | Arquivos de testes unitários e de integração. |
| `test_servico.py` | Testa o funcionamento do módulo de execução como serviço. |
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

## Execução como serviço no Linux (systemd)

O projeto também permite executar o monitoramento em segundo plano utilizando o `systemd`, sem a necessidade de manter o menu interativo aberto.

### Criar o arquivo de serviço

Crie o arquivo de configuração:

```bash
sudo nano /etc/systemd/system/monitor-sistemas.service
```

Adicione a configuração abaixo, substituindo `SEU_USUARIO` e `/caminho/para/monitor-sistemas` pelos dados do seu ambiente:

```ini
[Unit]
Description=Monitor de Sistemas em Python
After=network.target

[Service]
Type=simple
User=SEU_USUARIO
WorkingDirectory=/caminho/para/monitor-sistemas
ExecStart=/caminho/para/monitor-sistemas/.venv/bin/python /caminho/para/monitor-sistemas/servico.py
Restart=on-failure
RestartSec=5

[Install]
WantedBy=multi-user.target
```

### Atualizar o systemd e iniciar o serviço

Após salvar o arquivo, atualize as configurações:

```bash
sudo systemctl daemon-reload
```

Inicie o monitoramento:

```bash
sudo systemctl start monitor-sistemas
```

### Consultar o estado do serviço

```bash
systemctl status monitor-sistemas
```

### Consultar os registros do serviço

```bash
journalctl -u monitor-sistemas -n 30 --no-pager
```

### Controlar a execução

Para interromper o monitoramento:

```bash
sudo systemctl stop monitor-sistemas
```

Para reiniciar o serviço:

```bash
sudo systemctl restart monitor-sistemas
```

**Observação:** o serviço pode ser iniciado e interrompido manualmente. Para configurá-lo para iniciar automaticamente junto com o sistema operacional, utilize `sudo systemctl enable monitor-sistemas`.

## Execução com Docker

O projeto pode ser executado utilizando uma imagem construída localmente ou uma imagem publicada no Docker Hub.

### Construir a imagem localmente

Na raiz do projeto, execute:

```bash
sudo docker build -t monitor-sistemas .
```

### Executar a imagem local

```bash
sudo docker run -it --rm -v "$(pwd):/app" monitor-sistemas
```

O volume compartilha a pasta do projeto com o container, permitindo preservar os arquivos de histórico, configuração e log no computador.

### Utilizar a imagem publicada no Docker Hub

As imagens oficiais do projeto estão disponíveis em:

https://hub.docker.com/r/luizrgoivinho/monitor-sistemas

Para baixar a versão 1.2:

```bash
sudo docker pull luizrgoivinho/monitor-sistemas:1.2
```

Também é possível utilizar a tag `latest` para obter a versão mais recente publicada:

```bash
sudo docker pull luizrgoivinho/monitor-sistemas:latest
```

### Executar a imagem publicada com persistência de dados

Crie o volume Docker:

```bash
sudo docker volume create monitor-dados
```

Em ambientes Linux com servidor gráfico X11, libere o acesso gráfico:

```bash
xhost +local:docker
```

Execute a aplicação:

```bash
sudo docker run --rm -it \
  -e DISPLAY=$DISPLAY \
  -e DIRETORIO_DADOS=/dados \
  -v /tmp/.X11-unix:/tmp/.X11-unix \
  -v monitor-dados:/dados \
  luizrgoivinho/monitor-sistemas:1.2
```

O volume `monitor-dados` armazena os arquivos de histórico, configuração e log, preservando os dados mesmo após a remoção do container.

Após terminar de utilizar a aplicação, revogue a autorização gráfica:

```bash
xhost -local:docker
```

## Execução com Docker Compose

O Docker Compose permite executar a aplicação utilizando as configurações definidas no arquivo `compose.yaml`.

### Preparar o volume de dados

Antes da primeira execução, crie o volume externo:

```bash
sudo docker volume create monitor-dados
```

Esse volume armazena os dados da aplicação e permanece disponível mesmo após a remoção dos containers.

### Iniciar a aplicação

Em ambientes Linux com servidor gráfico X11, libere temporariamente o acesso gráfico:

```bash
xhost +local:docker
```

Execute:

```bash
sudo docker compose run --build --rm monitor
```

O parâmetro `--build` constrói a imagem localmente antes da execução.

O Docker Compose conecta o volume `monitor-dados` ao diretório `/dados` dentro do container.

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

Atualmente, o projeto possui **115 testes automatizados**, distribuídos entre testes unitários e testes de integração.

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
- Funcionamento do módulo de execução como serviço, incluindo tratamento de configurações inválidas ou ausentes.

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

O projeto utiliza GitHub Actions para automatizar a execução dos testes e a publicação das imagens Docker.

O fluxo automatizado realiza:

- Preparação do ambiente Python.
- Instalação das dependências.
- Execução dos 115 testes automatizados.
- Verificação da cobertura de código.
- Validação do requisito mínimo de 100% de cobertura.

Essa automação ajuda a identificar problemas antes que alterações sejam integradas ao repositório principal.

### Publicação automática no Docker Hub

Após a aprovação dos testes, o GitHub Actions constrói e publica automaticamente a imagem Docker no Docker Hub, conforme o evento que acionou o fluxo.

O processo funciona da seguinte maneira:

- **Atualizações na branch `master`:** publicam a imagem com a tag `latest`.
- **Envio de tags de versão (`v*`):** publicam a imagem com a respectiva versão e também atualizam a tag `latest`.

Por exemplo, ao enviar a tag `v1.2`, o fluxo publica as imagens:

- `luizrgoivinho/monitor-sistemas:1.2`
- `luizrgoivinho/monitor-sistemas:latest`

As imagens publicadas estão disponíveis no [Docker Hub](https://hub.docker.com/r/luizrgoivinho/monitor-sistemas).