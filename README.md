

# Monitor de Sistemas

**Versão atual: 1.3**

Monitor de recursos computacionais desenvolvido em Python, com coleta e análise da utilização de CPU, memória RAM e disco.

A aplicação identifica situações de utilização elevada, monitora recursos próximos dos limites configurados e registra alertas e normalizações. Também oferece histórico de utilização, análise estatística e geração de gráficos.

O projeto conta com testes automatizados, integração contínua com GitHub Actions e suporte à execução em containers Docker e Docker Compose, além da possibilidade de execução em segundo plano utilizando systemd no Linux.

## Principais recursos

- Monitoramento de CPU, memória RAM e disco.
- Configuração personalizada dos limites de utilização.
- Identificação de alertas, proximidade dos limites e normalizações.
- Prevenção de alertas repetidos.
- Registro de eventos com rotação de logs.
- Histórico persistente em CSV.
- Análise estatística e geração de gráficos.
- Execução local, com Docker ou Docker Compose.
- Execução em segundo plano com systemd.
- Health Check para verificar se o processo principal continua ativo e validar sua identidade.
- 132 testes automatizados e 100% de cobertura nos módulos configurados para análise.

## Tecnologias utilizadas

- Python — linguagem utilizada no desenvolvimento.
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
- systemd — gerenciamento da execução do monitor como serviço em segundo plano.
- JSON e CSV — configuração e armazenamento do histórico.
- Logging — registro de eventos e alertas.

## Estrutura do projeto

O projeto foi organizado em módulos para separar responsabilidades e facilitar a manutenção do código.

| Arquivo | Responsabilidade |
|---|---|
| `monitor.py` | Executa o programa e coordena os módulos. |
| `servico.py` | Inicia o monitoramento diretamente, sem o menu interativo, permitindo sua execução como serviço em segundo plano. |
| `healthcheck.py` | Verifica se o processo principal está ativo e valida sua identidade por meio do PID e do horário de criação. |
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
| `test_*.py` | Contém os arquivos de testes unitários e de integração. |
| `requirements.txt` | Lista as dependências do projeto e desenvolvimento. |
| `requirements-docker.txt` | Lista as dependências necessárias para a imagem Docker. |
| `Dockerfile` | Define a construção da imagem Docker e a configuração do Health Check. |
| `.dockerignore` | Define os arquivos ignorados durante a construção da imagem. |
| `compose.yaml` | Define a configuração de execução com Docker Compose. |
| `.coveragerc` | Define as configurações da ferramenta Coverage.py. |
| `.gitignore` | Define os arquivos e diretórios ignorados pelo Git. |
| `setup.cfg` | Armazena configurações utilizadas pelas ferramentas do projeto. |
| `.github/workflows/test.yml` | Configura a execução automatizada dos testes pelo GitHub Actions. |

## Requisitos

Para execução local:

- Linux (Ubuntu ou outra distribuição).
- Python 3.14.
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

Para configurar a inicialização automática junto com o sistema operacional:

```bash
sudo systemctl enable monitor-sistemas
```

Para desativar a inicialização automática:

```bash
sudo systemctl disable monitor-sistemas
```

**Observação:** o serviço pode ser iniciado e interrompido manualmente. O comando `enable` configura sua inicialização automática durante a inicialização do sistema, enquanto `disable` remove essa configuração.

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

O volume compartilha a pasta do projeto com o container, permitindo utilizar os arquivos de histórico, configuração e log armazenados no diretório compartilhado.

### Utilizar a imagem publicada no Docker Hub

As imagens oficiais do projeto estão disponíveis em:

https://hub.docker.com/r/luizrgoivinho/monitor-sistemas

Para baixar a versão mais recente:

```bash
sudo docker pull luizrgoivinho/monitor-sistemas:latest
```

Para baixar a versão 1.3:

```bash
sudo docker pull luizrgoivinho/monitor-sistemas:1.3
```

### Executar a imagem publicada com persistência de dados

Crie o volume Docker:

```bash
sudo docker volume create monitor-dados
```

Em ambientes Linux com servidor gráfico X11, libere temporariamente o acesso gráfico:

```bash
xhost +local:docker
```

Execute a aplicação utilizando a versão mais recente:

```bash
sudo docker run --rm -it \
  -e DISPLAY=$DISPLAY \
  -e DIRETORIO_DADOS=/dados \
  -v /tmp/.X11-unix:/tmp/.X11-unix \
  -v monitor-dados:/dados \
  luizrgoivinho/monitor-sistemas:latest
```

O volume `monitor-dados` armazena os arquivos de histórico, configuração e log, preservando os dados mesmo após a remoção do container.

Após terminar de utilizar a aplicação, revogue a autorização gráfica:

```bash
xhost -local:docker
```

## Execução com Docker Compose

O Docker Compose permite construir e executar a aplicação utilizando as configurações definidas no arquivo `compose.yaml`.

### Preparar o volume de dados

Antes da primeira execução, crie o volume externo utilizado para armazenar os dados da aplicação:

```bash
sudo docker volume create monitor-dados
```

### Liberar o acesso gráfico

Em ambientes Linux com servidor gráfico X11, libere temporariamente o acesso gráfico para o Docker:

```bash
xhost +local:docker
```

### Iniciar a aplicação

Na raiz do projeto, execute:

```bash
sudo docker compose up --build
```

O Docker Compose construirá a imagem, caso necessário, e iniciará o container utilizando as configurações do arquivo `compose.yaml`.

### Encerrar a aplicação

Para interromper a execução, pressione `Ctrl + C` no terminal.

Depois, remova o container:

```bash
sudo docker compose down
```

O volume externo `monitor-dados` não é removido por esse comando, preservando os dados da aplicação.

Após terminar de utilizar a aplicação, revogue a autorização gráfica:

```bash
xhost -local:docker
```

**Observação:** o acesso gráfico depende de um ambiente Linux com X11 ou XWayland e de uma variável `DISPLAY` configurada. Em ambientes sem servidor gráfico, podem ser necessários ajustes adicionais.

## Verificar a saúde do container

O projeto possui um Health Check configurado no `Dockerfile`, permitindo que o Docker verifique periodicamente se o processo principal da aplicação continua ativo e valide sua identidade.

A verificação é executada com os seguintes parâmetros:

- **Intervalo:** 30 segundos entre as verificações.
- **Timeout:** 5 segundos para cada execução.
- **Start period:** 10 segundos de tolerância durante a inicialização.
- **Retries:** 3 falhas consecutivas antes de marcar o container como `unhealthy`.

Para consultar os containers em execução:

```bash
sudo docker ps
```

Para consultar o estado do container iniciado pelo Docker Compose:

```bash
sudo docker inspect --format='{{.State.Status}} | {{.State.Health.Status}}' monitor-sistemas
```

Se a aplicação tiver sido iniciada diretamente com `docker run`, utilize o ID ou o nome do container apresentado pelo comando `docker ps`:

```bash
sudo docker inspect --format='{{.State.Status}} | {{.State.Health.Status}}' ID_OU_NOME_DO_CONTAINER
```

Os estados possíveis são:

- `healthy` — o processo principal está ativo e passou na verificação.
- `unhealthy` — as verificações consecutivas falharam.
- `starting` — o Docker ainda está aguardando as primeiras verificações.

Para consultar o histórico das verificações, utilize:

```bash
sudo docker inspect --format='{{json .State.Health}}' ID_OU_NOME_DO_CONTAINER
```

O Health Check verifica a existência e a identidade do processo principal, mas não garante que todas as funcionalidades internas da aplicação estejam operando corretamente.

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

Atualmente, o projeto possui **132 testes automatizados**, distribuídos entre testes unitários e testes de integração.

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
- Verificação da integridade do processo principal, incluindo PID, horário de criação, processos inexistentes e situações de falha.

Os testes de coleta utilizam `unittest.mock` para simular as chamadas da biblioteca `psutil`, permitindo verificar o comportamento das funções sem depender dos valores reais do computador.

Os testes de integração utilizam simulações para verificar o funcionamento do `monitor.py`, incluindo a coleta dos recursos, identificação de alertas e prevenção de registros repetidos.

### Executar todos os testes

Com o ambiente virtual ativado, execute:

```bash
python -m unittest discover -v
```

### Executar os testes de um módulo específico

**Testes das funções:**

```bash
python -m unittest -v test_funcoes.py
```

**Testes da coleta:**

```bash
python -m unittest -v test_coleta.py
```

**Testes da interface:**

```bash
python -m unittest -v test_interface.py
```

**Testes de integração:**

```bash
python -m unittest -v test_integracao.py
```

**Testes do monitor:**

```bash
python -m unittest -v test_monitor.py
```

**Testes de análise:**

```bash
python -m unittest -v test_analise.py
```

**Testes de configuração:**

```bash
python -m unittest -v test_configuracao.py
```

**Testes de gráficos:**

```bash
python -m unittest -v test_graficos.py
```

**Testes do histórico:**

```bash
python -m unittest -v test_historico.py
```

**Testes de logs:**

```bash
python -m unittest -v test_logs.py
```

**Testes do serviço:**

```bash
python -m unittest -v test_servico.py
```

**Testes do Health Check:**

```bash
python -m unittest -v test_healthcheck.py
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
- Execução dos 132 testes automatizados.
- Verificação da cobertura de código.
- Validação do requisito mínimo de 100% de cobertura.

Essa automação ajuda a identificar problemas antes que alterações sejam integradas ao repositório principal.

### Publicação automática no Docker Hub

Após a aprovação dos testes, o GitHub Actions constrói e publica automaticamente a imagem Docker no Docker Hub, conforme o evento que acionou o fluxo.

O processo funciona da seguinte maneira:

- **Atualizações na branch `master`:** publicam a imagem com a tag `latest`.
- **Envio de tags de versão (`v*`):** publicam a imagem com a respectiva versão, sem o prefixo `v`, e também atualizam a tag `latest`.

Por exemplo, ao enviar a tag `v1.3`, o fluxo publica as imagens:

- `luizrgoivinho/monitor-sistemas:1.3`
- `luizrgoivinho/monitor-sistemas:latest`

As imagens publicadas estão disponíveis no [Docker Hub](https://hub.docker.com/r/luizrgoivinho/monitor-sistemas).

