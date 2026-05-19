# Tarefa - MongoDB

Este documento apresenta a resolução da atividade individual de configuração, modelagem e manipulação do SGBD NoSQL MongoDB para o sistema de gerenciamento de atividades em projetos.

---

## 1. Links do Projeto e Inicialização

*   **Programa de Manipulação (CRUD):** [Link para o script/programa principal](./app.ts) *(Ajuste a extensão do arquivo conforme a linguagem escolhida, ex: app.js, main.py, etc.)*
*   **Script de Inicialização do Banco de Dados:** [Link para o script de seed/população](./seed-init.js)
*   **Configuração do Servidor (Docker Compose):** [Link para o docker-compose.yml](./docker-compose.yml)

---

## 2. Resumo sobre o MongoDB

O **MongoDB** é um sistema de gerenciamento de banco de dados NoSQL de código aberto, amplamente utilizado no mercado e classificado como **orientado a documentos** (*document database*). Ao contrário dos bancos relacionais tradicionais, que organizam as informações em tabelas fixas compostas por linhas e colunas, o MongoDB armazena dados em estruturas flexíveis semelhantes a objetos JSON, chamadas de **BSON** (Binary JSON).

### Principais Características como SGBD NoSQL:

*   **Esquema Flexível (Schemaless):** Em uma mesma coleção, os documentos não são obrigados a possuir a mesma estrutura ou os mesmos campos. Isso confere grande agilidade ao desenvolvimento de software, permitindo que a modelagem dos dados evolua de forma orgânica juntamente com a aplicação, eliminando a necessidade de migrações estruturais complexas (`ALTER TABLE`).
*   **Modelagem por Documentos Incorporados (Embedded Documents):** O MongoDB permite o aninhamento de registros. Dados correlacionados (como uma lista de tarefas associadas a um projeto específico) podem ser salvos de forma nativa dentro de um único documento principal. Essa abordagem reduz drasticamente a necessidade de operações de junção de tabelas (*JOINs*), resultando em leituras de dados altamente performáticas.
*   **Linguagem de Consulta Poderosa (MQL):** Possui uma linguagem de consulta rica (*MongoDB Query Language*) que suporta filtragens complexas, indexação secundária avançada, consultas geoespaciais nativas e um poderoso framework de agregação (*Aggregation Framework*) para análise de dados em tempo real.
*   **Escalabilidade e Alta Disponibilidade Nativas:** Foi projetado desde a sua concepção para ambientes distribuídos. Suporta nativamente replicação de dados para tolerância a falhas (*Replica Sets*) e distribuição horizontal de dados entre múltiplos servidores (*Sharding*) para lidar com grandes volumes de tráfego.

---

## 3. Modelo de Dados Adotado

Para o cenário proposto (Gerenciamento de Atividades em Projetos com Empregados), optou-se pela estratégia de **documentos incorporados** para as Atividades dentro da coleção de Projetos, dado que uma atividade não existe de forma independente fora do contexto de um projeto. Os Empregados são mantidos em uma coleção separada e referenciados por seus respectivos identificadores exclusivos (`_id`), evitando redundâncias desnecessárias.

## 4. Inicialização do Servidor (Docker)

O servidor foi configurado via Docker Compose com controle de acesso ativado. 

### Comandos de Inicialização:
```bash
# Para subir o servidor
docker compose up -d

# String de Conexão da Aplicação:
mongodb://app_user:user_atividades_2026@localhost:27017/AtividadesProj?authSource=AtividadesProj