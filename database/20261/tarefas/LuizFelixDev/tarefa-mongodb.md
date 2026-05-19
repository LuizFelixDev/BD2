# Tarefa - MongoDB

Este documento apresenta a resolução da atividade individual de configuração, modelagem e manipulação do SGBD NoSQL MongoDB para o sistema de gerenciamento de atividades em projetos.

---

## 1. Links do Projeto e Inicialização

* **Programa de Manipulação (CRUD):** [Link para o script/programa principal](https://www.google.com/search?q=./app.ts) *(Ajuste a extensão do arquivo conforme a linguagem escolhida, ex: app.js, main.py, etc.)*
* **Script de Inicialização do Banco de Dados:** [Link para o script de seed/população](https://www.google.com/search?q=./seed-init.js)
* **Configuração do Servidor (Docker Compose):** [Link para o docker-compose.yml](https://www.google.com/search?q=./docker-compose.yml)

---

## 2. Resumo sobre o MongoDB

O **MongoDB** é um sistema de gerenciamento de banco de dados NoSQL de código aberto, amplamente utilizado no mercado e classificado como **orientado a documentos** (*document database*). Ao contrário dos bancos relacionais tradicionais, que organizam as informações em tabelas fixas compostas por linhas e colunas, o MongoDB armazena dados em estruturas flexíveis semelhantes a objetos JSON, chamadas de **BSON** (Binary JSON).

### Principais Características como SGBD NoSQL:

* **Esquema Flexível (Schemaless):** Em uma mesma coleção, os documentos não são obrigados a possuir a mesma estrutura ou os mesmos campos. Isso confere grande agilidade ao desenvolvimento de software, permitindo que a modelagem dos dados evolua de forma orgânica juntamente com a aplicação, eliminando a necessidade de migrações estruturais complexas (`ALTER TABLE`).
* **Modelagem por Documentos Incorporados (Embedded Documents):** O MongoDB permite o aninhamento de registros. Dados correlacionados (como uma lista de tarefas associadas a um projeto específico) podem ser salvos de forma nativa dentro di um único documento principal. Essa abordagem reduz drasticamente a necessidade de operações de junção de tabelas (*JOINs*), resultando em leituras de dados altamente performáticas.
* **Linguagem de Consulta Poderosa (MQL):** Possui uma linguagem de consulta rica (*MongoDB Query Language*) que suporta filtragens complexas, indexação secundária avançada, consultas geoespaciais nativas e um poderoso framework de agregação (*Aggregation Framework*) para análise de dados em tempo real.
* **Escalabilidade e Alta Disponibilidade Nativas:** Foi projetado desde a sua concepção para ambientes distribuídos. Suporta nativamente replicação de dados para tolerância a falhas (*Replica Sets*) e distribuição horizontal de dados entre múltiplos servidores (*Sharding*) para lidar com grandes volumes de tráfego.

---

## 3. Modelo de Dados Adotado

Para o cenário proposto (Gerenciamento de Atividades em Projetos com Empregados), optou-se pela estratégia de **documentos incorporados** para as Atividades dentro della coleção de Projetos, dado que uma atividade não existe de forma independente fora do contexto de um projeto. Os Empregados são mantidos em uma coleção separada e referenciados por seus respectivos identificadores exclusivos (`_id`), evitando redundâncias desnecessárias.

---

## 4. Inicialização do Servidor (Docker)

O servidor foi configurado via Docker Compose com controle de acesso ativado.

### Comandos de Inicialização:

```bash
# Para subir o servidor
docker compose up -d

# String de Conexão da Aplicação:
mongodb://app_user:user_atividades_2026@localhost:27017/AtividadesProj?authSource=AtividadesProj

```

---

## 5. Alta Disponibilidade e Configuração Avançada (Replica Sets)

O projeto exige um sistema robusto para o gerenciamento de atividades. Para garantir alta disponibilidade e tolerância a falhas, o MongoDB utiliza o conceito de Replica Sets.

### 5.1. O que é um Replica Set e os Papéis de seus Membros

Um **Replica Set** no MongoDB é um grupo de instâncias `mongod` que hospedam o mesmo conjunto de dados. O objetivo principal dessa arquitetura é garantir a redundância dos dados e a alta disponibilidade do sistema. Se o servidor principal falhar, o cluster se recupera automaticamente sem interromper a aplicação `AtividadesProj`.

Cada membro do Replica Set assume um papel específico:

* **Membro Primário (Primary):** É o nó central e o único que recebe todas as operações de escrita da aplicação. Ele grava todas as modificações em um log de operações (chamado *oplog*). Existe apenas um primário ativo por vez.
* **Membros Secundários (Secondary):** São nós que replicam continuamente o *oplog* do Primário e aplicam as alterações em suas próprias cópias dos dados. Eles servem como cópias de segurança e podem assumir o papel de Primário caso o líder fique indisponível.
* **Árbitro (Arbiter):** É um nó opcional que não armazena dados e não pode se tornar um Primário. Sua única função é participar das votações de desempate (eleições) quando o nó Primário cai, garantindo que o cluster tenha um número ímpar de votos sem o custo de hardware de um servidor de dados completo.

---

### 5.2. Etapas Essenciais para Configuração de um Cluster de 3 Membros

Considerando a infraestrutura baseada em Docker, a transformação de uma instância única para um Replica Set composto por 3 membros envolve as seguintes etapas descritivas:

#### Etapa 1: Expansão da Infraestrutura no Docker Compose

O arquivo `docker-compose.yml` deve ser modificado para declarar três serviços distintos do MongoDB (por exemplo: `mongo1`, `mongo2` e `mongo3`). Cada serviço precisa de:

* Um volume de dados isolado para garantir a persistência independente.
* Mapeamento de portas exclusivas no hospedeiro para evitar conflitos (ex: `27017`, `27018` e `27019`).
* A inclusão do parâmetro `--replSet rs0` no comando de inicialização do container, informando ao motor do MongoDB o nome do conjunto de réplicas ao qual ele pertence.

#### Etapa 2: Configuração de Segurança Interna (Keyfile)

Como o ambiente utiliza controle de acesso por autenticação (`authSource`), o MongoDB exige que os nós se autentiquem entre si antes de permitir a replicação.

* Deve ser gerado um arquivo de chave criptográfica compartilhada (*keyfile*).
* Este arquivo precisa ser montado como volume dentro de todos os três containers.
* O comando de execução de cada nó deve incluir a flag `--keyFile` apontando para esse arquivo.

#### Etapa 3: Inicialização Lógica via Mongo Shell

Com os três containers rodando na mesma rede virtual do Docker, eles ainda operam de forma isolada até que o cluster seja explicitamente iniciado.

* É necessário acessar o terminal interativo do container principal (`mongo1`) via comando `docker exec` e abrir o terminal do banco (`mongosh`).
* No shell, executa-se o comando `rs.initiate()`, passando um objeto de configuração com o nome do Replica Set (`rs0`) e uma lista contendo os endereços internos de rede de cada membro (`mongo1:27017`, `mongo2:27017` e `mongo3:27017`).
* Pode-se atribuir uma prioridade maior ao nó principal no documento de configuração para garantir que ele inicie o cluster como o membro Primário.

#### Etapa 4: Adaptação da String de Conexão da Aplicação

Por fim, o script de manipulação (`app.ts`) precisa ter sua URI de conexão atualizada. O driver do MongoDB deve conhecer todos os membros do cluster para ser capaz de redirecionar as requisições automaticamente caso o nó Primário sofra uma queda.

A string de conexão passa a listar os múltiplos hosts separados por vírgula e inclui o parâmetro final obrigatório indicando o Replica Set ativo:

`mongodb://app_user:user_atividades_2026@localhost:27017,localhost:27018,localhost:27019/AtividadesProj?authSource=AtividadesProj&replicaSet=rs0`

```

```