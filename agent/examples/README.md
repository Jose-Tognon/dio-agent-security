# Exemplos locais: SQL Injection

Os programas usam SQLite em memória e dados fictícios. Nenhum servidor é aberto e nenhum dado do banco é salvo em disco. A senha de demonstração (`aluno` / `senha123`) é pública e não deve ser reutilizada em aplicações reais.

## Exemplo corrigido completo

```bash
python app.py
```

`app.py` usa parâmetros SQL, armazena um hash de senha com salt usando scrypt e não imprime a consulta nem a senha.

Credenciais fictícias para executar o exemplo:
- Usuário: `aluno`
- Senha: `senha123`

## Exemplo de parametrização SQL

```bash
python app_secure.py
```

`app_secure.py` demonstra especificamente a parametrização da consulta para evitar SQL Injection. Ele ainda compara senhas em texto puro no banco em memória e serve apenas para demonstrar essa mitigação isolada; não é um modelo completo para autenticação em produção.

## Cuidados

Os dois programas são material didático local, não componentes prontos para produção. Uma aplicação real também precisa de gestão segura de credenciais, controles de autenticação, limites de tentativas, configuração e logging adequados.

