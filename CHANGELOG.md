# Changelog

Todas as mudanças importantes deste projeto serão documentadas neste arquivo.

## [1.3] - 2026-12-31

### Adicionado
- Módulo `healthcheck.py` para verificar a integridade do processo principal.
- Registro de PID e horário de criação do processo para evitar falsos resultados em casos de reutilização de PID.
- Health Check automático no Docker utilizando a instrução `HEALTHCHECK`.
- Testes automatizados para os cenários de saúde, falha e execução direta do módulo.

### Melhorado
- Monitoramento do estado do container, permitindo identificar situações `healthy` e `unhealthy`.
- Recuperação automática do estado `healthy` após a normalização da verificação.
- Cobertura de testes ampliada para 132 testes, mantendo 100% de cobertura.

## [1.2] - 2026-12-16

### Adicionado
- Persistência de dados utilizando volumes Docker.
- Armazenamento de histórico, configurações e logs em diretório persistente.
- Suporte à variável de ambiente `DIRETORIO_DADOS` para configurar o local de armazenamento.

### Melhorado
- Preservação dos dados mesmo após a remoção e recriação dos containers.
- Organização dos caminhos de armazenamento em um módulo dedicado (`caminhos.py`).

## [1.1] - 2026-12-14

### Adicionado
- Publicação automática de imagens Docker pelo GitHub Actions.
- Versionamento automático das imagens Docker.
- Suporte às tags de versão e `latest`.
- Documentação de execução com Docker Compose.

### Melhorado
- Pipeline de CI/CD com execução automatizada dos testes.
- Verificação de 100% de cobertura de testes antes da publicação.

## [1.0] - 2026-12-13

### Adicionado
- Monitoramento de CPU, memória RAM e disco.
- Histórico de utilização dos recursos em CSV.
- Análise de médias e valores máximos.
- Gráfico de utilização da CPU.
- Sistema de logs com rotação de arquivos.
- Testes automatizados.
- Containerização com Docker.