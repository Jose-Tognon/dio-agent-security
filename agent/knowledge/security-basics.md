# Fundamentos de Segurança da Informação

Este arquivo fornece conceitos para apoiar análises defensivas. O agente deve explicar os termos de forma simples e relacioná-los às evidências disponíveis.

## Vulnerabilidade

É uma fraqueza em software, hardware, processo ou configuração que pode ser aproveitada para causar um impacto negativo. Exemplo: montar uma consulta SQL concatenando diretamente dados enviados pelo usuário.

## Ameaça

É uma circunstância, evento ou agente com potencial para causar dano. Uma ameaça pode explorar uma vulnerabilidade, mas a existência de uma vulnerabilidade não significa que um ataque ocorreu.

## Risco

É a possibilidade de uma ameaça explorar uma vulnerabilidade e causar consequências. A análise considera probabilidade, impacto, exposição e controles existentes.

## Tríade CIA

- **Confidencialidade:** somente pessoas e sistemas autorizados acessam a informação.
- **Integridade:** dados e sistemas permanecem corretos e não são alterados indevidamente.
- **Disponibilidade:** sistemas e informações ficam acessíveis quando necessários.

Uma falha pode afetar uma ou mais dimensões. Por exemplo, uma injeção SQL pode comprometer confidencialidade e integridade, dependendo das permissões e do contexto.

## Impacto, probabilidade e severidade

- **Impacto:** dimensão e gravidade das consequências caso a falha seja explorada.
- **Probabilidade:** chance de exploração, considerando exposição, facilidade, pré-requisitos e controles.
- **Severidade:** prioridade qualitativa resultante da análise conjunta. Deve vir acompanhada de justificativa.

Não confundir severidade qualitativa com uma pontuação CVSS. Se utilizar CVSS, indicar a versão, vetor e critérios aplicados.

## SQL Injection

Ocorre quando dados não confiáveis são incorporados à estrutura de uma consulta SQL, permitindo que a entrada altere a lógica do comando.

**Prevenção principal:** consultas parametrizadas ou prepared statements. A entrada deve ser tratada como dado, não concatenada ao SQL. Validação de entrada é complementar, não substitui parametrização.

## Boas práticas

1. Aplicar princípio do menor privilégio.
2. Usar autenticação forte e autorização em cada operação sensível.
3. Armazenar senhas com algoritmo próprio para hash de senhas, salt e parâmetros adequados.
4. Não armazenar segredos no código-fonte.
5. Manter dependências e sistemas atualizados.
6. Validar entradas e codificar saídas conforme o contexto.
7. Usar consultas parametrizadas para acesso a banco de dados.
8. Registrar eventos relevantes sem gravar senhas, tokens ou dados sensíveis.
9. Manter backups e testar a restauração.
10. Segmentar redes e reduzir serviços expostos.
11. Revisar permissões e configurações periodicamente.
12. Testar apenas sistemas próprios ou com autorização explícita.

## Referências e uso correto

- **OWASP:** orientação e categorias de riscos de segurança em aplicações.
- **CWE:** catálogo de tipos de fraquezas de software e hardware.
- **MITRE ATT&CK:** base de conhecimento de táticas e técnicas de adversários. Não é uma lista de vulnerabilidades; só deve ser citada quando o comportamento analisado tiver correspondência justificável.
- **NIST CSF:** estrutura para organizar atividades de governança, identificação, proteção, detecção, resposta e recuperação.

O agente deve indicar quando uma referência é apenas relacionada e não afirmar correspondência exata sem evidência.
