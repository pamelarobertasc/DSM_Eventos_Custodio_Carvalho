# Sistema Web de Gestão de Eventos Acadêmicos

Projeto da disciplina Desenvolvimento Web II, do curso de
Desenvolvimento de Software Multiplataforma da Fatec Porto Ferreira.

Professor Vagner dos Santos.

## Integrantes

- Pâmela Roberta de Souza Custódio
- Adriana Carla Rodrigues Moura

## Objetivo

Desenvolver um sistema web para gerenciar eventos acadêmicos,
aplicando arquitetura MVC, persistência com banco de dados e
versionamento com Git e GitHub.

## Tecnologias

- Python
- Flask
- Flask-SQLAlchemy
- SQLite
- HTML e Jinja
- Git e GitHub

## Como executar no Windows

### 1. Obter o projeto

```powershell
git clone https://github.com/pamelarobertasc/DSM_Eventos_Custodio_Carvalho.git
cd DSM_Eventos_Custodio_Carvalho
```

### 2. Criar o ambiente virtual

```powershell
py -m venv venv
```

### 3. Instalar as dependências

```powershell
.\venv\Scripts\python.exe -m pip install -r requirements.txt
```

### 4. Iniciar a aplicação

```powershell
.\venv\Scripts\python.exe app.py
```

Abra http://127.0.0.1:5000 no navegador.

Para encerrar o servidor, pressione Ctrl+C no terminal.

## Estrutura do projeto

| Caminho | Responsabilidade |
|---|---|
| app.py | Inicializa o Flask, registra as rotas e prepara o banco |
| extensions.py | Disponibiliza a instância compartilhada do SQLAlchemy |
| controllers/ | Recebe as requisições e coordena as operações |
| models/ | Define Evento, Participante, Inscricao e Usuario |
| dao/ | Concentra o acesso aos dados de eventos, usuários, participantes e inscrições |
| templates/ | Contém as páginas, os formulários e as listagens |
| data/ | Guarda o exemplo anterior de dados em memória |
| docs/DER.md | Documenta as entidades e seus relacionamentos |
| requirements.txt | Lista as dependências |
| .gitignore | Define os arquivos ignorados pelo Git |

## Banco de dados

A aplicação utiliza SQLite no arquivo instance/eventos.db.

Na inicialização, as tabelas ausentes são criadas pelo SQLAlchemy.
Para o banco antigo de eventos, a aplicação acrescenta a coluna vagas
caso ela ainda não exista.

Faça uma cópia do banco antes de atualizar uma instalação existente.

O ambiente virtual, os arquivos de cache e o banco local são ignorados
pelo Git. Cada instalação cria seu próprio ambiente e banco.

## Modelagem

O sistema possui três entidades:

- Evento, com nome, data, local e quantidade de vagas.
- Participante, com nome e e-mail único.
- Inscricao, que associa um participante a um evento.

O mesmo participante pode ter somente uma inscrição por evento.

Consulte o diagrama e as regras em [docs/DER.md](docs/DER.md).

## Funcionalidades implementadas

- Cadastro de eventos.
- Listagem dos eventos cadastrados.
- Edição de nome, data, local e vagas.
- Exclusão de eventos.
- Validação dos campos no servidor.
- Persistência dos dados após reiniciar a aplicação.
- Modelos e relacionamentos de participantes e inscrições.
- Cadastro, listagem e edição de participantes.
- Validação de e-mail único para participantes.
- Exclusão de participantes por administradores, removendo suas inscrições.
- Cadastro e listagem de inscrições.
- Bloqueio de inscrições duplicadas no mesmo evento.
- Cancelamento de inscrições por administradores.
- Validação do limite de vagas antes de cadastrar inscrições.
- Bloqueio da redução de vagas para menos que o total de inscritos.

## Rotas disponíveis

| Método | Endereço | Funcionamento |
|---|---|---|
| GET | / | Exibe o formulário e a lista de eventos |
| POST | / | Valida e cadastra um evento |
| GET | /eventos | Exibe o formulário e a lista de eventos |
| POST | /eventos | Valida e cadastra um evento |
| GET | /editar/ID | Exibe o formulário do evento escolhido |
| POST | /editar/ID | Valida e salva as alterações |
| POST | /excluir/ID | Exclui o evento escolhido |
| GET | /sobre | Exibe a identificação do projeto |
| GET | /participantes/ | Lista participantes e exibe o formulário |
| POST | /participantes/ | Valida e cadastra um participante |
| GET | /participantes/editar/ID | Exibe o formulário de edição |
| POST | /participantes/editar/ID | Valida e atualiza o participante |
| POST | /participantes/excluir/ID | Exclui o participante e suas inscrições; exige admin |
| GET | /inscricoes/ | Lista inscrições e exibe o formulário |
| POST | /inscricoes/ | Valida participante, evento, duplicidade e vagas; cadastra a inscrição |
| POST | /inscricoes/cancelar/ID | Cancela a inscrição; exige admin |

Substitua ID pelo identificador do evento.

Após uma escrita bem-sucedida, a aplicação redireciona para a lista
com o código HTTP 303.

Dados inválidos recebem resposta 400.
Um evento inexistente nas rotas de edição ou exclusão recebe resposta 404.

## Roteiro de teste manual

1. Cadastre dois eventos com datas válidas.
2. Edite o nome e as vagas de um deles.
3. Exclua o outro evento.
4. Reinicie o servidor.
5. Confira se o evento restante mantém as alterações.
6. Tente cadastrar um evento com quantidade negativa de vagas.
7. Acesse /editar/999999 e confira a resposta para um ID inexistente.

## Escopo atual

A interface permite gerenciar eventos e participantes, realizar
inscrições e cancelar inscrições.

As páginas de eventos, participantes e inscrições exigem login.
Usuários comuns podem cadastrar, consultar e editar eventos e
participantes, além de realizar inscrições.

A exclusão de eventos e participantes e o cancelamento de inscrições
são restritos ao perfil administrador. As permissões são conferidas
no servidor.

Participantes são registros separados das contas de acesso.
O formulário permite selecionar um participante cadastrado para
inscrevê-lo em um evento.

### Regras de vagas

- Vagas em branco: evento sem limite de inscrições.
- Zero vagas: nenhuma inscrição permitida.
- Cada inscrição ocupa uma vaga.
- A mesma pessoa não pode ter duas inscrições no mesmo evento.
- O cancelamento libera a vaga ocupada.
- O sistema recusa inscrições quando o evento está lotado.
- Não é permitido reduzir a capacidade abaixo do total de inscritos.
- Excluir um participante ou evento também remove suas inscrições.

### Testes de participantes e inscrições

1. Cadastrar um participante.
2. Tentar cadastrar outro com o mesmo e-mail e conferir a recusa.
3. Editar um participante mantendo seu próprio e-mail.
4. Inscrever um participante em um evento.
5. Repetir a inscrição e conferir a recusa.
6. Cancelar a inscrição como administrador e inscrever novamente.
7. Criar um evento com uma vaga e realizar uma inscrição.
8. Tentar inscrever outra pessoa e conferir a recusa por lotação.
9. Tentar reduzir a capacidade abaixo do total de inscritos.
10. Cancelar uma inscrição e conferir a liberação da vaga.
11. Conferir que usuários comuns não podem excluir nem cancelar.
12. Reiniciar o servidor e conferir a persistência dos registros.



## SQL direto e ORM

No SQL direto, o código escreve comandos como INSERT e SELECT.
Com o ORM, os registros são representados por objetos Python.

O EventoDAO concentra as operações de banco. O controller chama
seus métodos para cadastrar, consultar, atualizar e excluir eventos.

## Etapa 3 — Sessão e autenticação

- Cadastro de usuários com e-mail único.
- Senhas armazenadas em hash.
- Login e logout.
- Proteção das rotas de eventos por autenticação.
- Perfil comum pode cadastrar, listar e editar eventos.
- Perfil admin também pode excluir eventos.
- Mensagens de sucesso e erro.
- Contador de visitas associado à sessão.
- Contador de acessos durante a execução do servidor.
- Preferência de tema armazenada em cookie por 30 dias.
- Formulários protegidos com token CSRF.
- Templates com estrutura compartilhada em base.html.

### Criar uma conta

Abra http://127.0.0.1:5000/cadastro e preencha os dados.
Novas contas recebem o perfil comum.

### Promover uma conta a administrador

Após cadastrar a conta, execute na raiz do projeto:

```powershell
.\venv\Scripts\python.exe -m flask --app app tornar-admin EMAIL_DA_CONTA
```

Substitua EMAIL_DA_CONTA pelo e-mail cadastrado no sistema.

A chave de assinatura da sessão fica em instance/secret_key.
Esse arquivo e o banco local são ignorados pelo Git.

## Etapa 4 — API e requisições assíncronas

- Consulta de eventos em JSON.
- Cadastro pela API com validação no servidor.
- Cadastro e atualização da lista com fetch.
- Mensagens para erros de validação e falhas de conexão.
- Cadastro tradicional disponível com JavaScript desativado.
- Consulta à API externa ViaCEP para preencher o local do evento.

### Rotas adicionais

| Método | Endereço | Funcionamento |
|---|---|---|
| GET e POST | /cadastro | Cria uma conta |
| GET e POST | /login | Autentica o usuário |
| POST | /sair | Encerra a sessão |
| POST | /tema | Guarda a preferência de tema |
| GET | /api/eventos | Retorna todos os eventos em JSON |
| GET | /api/eventos/ID | Retorna um evento em JSON |
| POST | /api/eventos | Recebe JSON e cadastra um evento |

### Cadastro pela API

Exemplo de corpo JSON:

```json
{
    "nome": "Feira Acadêmica",
    "data": "2026-11-20",
    "local": "Fatec",
    "vagas": 10
}
```

O cadastro exige autenticação e o cabeçalho X-CSRF-Token.
O token está na tag meta csrf-token da página autenticada.
O JavaScript do sistema envia esse cabeçalho automaticamente.

Nome e data são obrigatórios.
Local e vagas podem ser omitidos.
Vagas deve ser uma quantidade inteira não negativa.

### Respostas da API

| Código | Significado |
|---|---|
| 200 | Consulta realizada |
| 201 | Evento criado |
| 400 | Dados inválidos ou token de sessão inválido |
| 401 | Consulta sem autenticação |
| 404 | Evento não encontrado |

O cadastro bem-sucedido retorna o evento criado e o cabeçalho
Location com seu endereço de consulta.

### Integração externa

O sistema consulta https://viacep.com.br/ws/CEP/json/.

O endereço retornado aparece na tela e preenche o campo Local.
O usuário pode ajustar o texto antes de cadastrar.

A consulta trata CEP incompleto, CEP inexistente e falha de conexão.

Documentação do serviço: https://viacep.com.br/

### Conferência manual

- Cadastrar, entrar e sair de uma conta.
- Conferir permissões de usuário comum e admin.
- Cadastrar, editar, excluir e verificar persistência.
- Conferir mensagens, contadores e tema.
- Consultar a API com e sem autenticação.
- Consultar um ID inexistente.
- Cadastrar pela API com dados válidos e inválidos.
- Cadastrar e atualizar a lista sem recarregar a página.
- Cadastrar pelo formulário com JavaScript desativado.
- Parar o servidor e conferir a mensagem de falha na atualização.
- Reiniciar o servidor e consultar novamente.
- Consultar CEP válido, inexistente e incompleto.

## Publicação e versionamento

A aplicação está publicada no PythonAnywhere.

A entrega inclui o fluxo com a branch etapa-5-publicacao e o pull
request #1 integrado à main:

https://github.com/pamelarobertasc/DSM_Eventos_Custodio_Carvalho/pull/1

As alterações posteriores devem ser enviadas ao GitHub e atualizadas
no PythonAnywhere. Na pasta do projeto, execute:

```bash
git pull --ff-only origin main
```

Após a atualização, clique em Reload na aba Web do PythonAnywhere.

Antes de atualizar uma instalação existente, faça uma cópia de
segurança do banco. Preserve a pasta instance, que contém o banco
e a chave local da sessão.


## Documentação da API

As rotas, os campos, a autenticação e os exemplos de respostas
estão em [docs/API.md](docs/API.md).

## Aplicação publicada

Acesse: https://pamelacustodio.pythonanywhere.com

Para testar, clique em **Criar conta** e depois faça login.

Novas contas recebem o perfil comum. A exclusão de eventos é restrita ao perfil administrador.

O banco de dados da aplicação publicada é separado do banco utilizado no ambiente local.