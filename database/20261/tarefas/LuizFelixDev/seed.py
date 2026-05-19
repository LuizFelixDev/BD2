from datetime import datetime
from bson.objectid import ObjectId
from pymongo import MongoClient

# URI de conexão usando as credenciais do container Docker
CONNECTION_STRING = "mongodb://app_user:user_atividades_2026@localhost:27017/AtividadesProj?authSource=AtividadesProj"

def main():
    try:
        # Inicializa o cliente de conexão
        client = MongoClient(CONNECTION_STRING)
        
        # Seleciona o Banco de Dados e as Coleções
        db = client["AtividadesProj"]
        empregados_coll = db["empregados"]
        projetos_coll = db["projetos"]

        # Limpa os dados existentes para garantir a idempotência ao reexecutar
        empregados_coll.delete_many({})
        projetos_coll.delete_many({})
        print("Banco de dados limpo para reinicialização.")

        # 1. Gerar os ObjectIds manualmente para poder mapear os relacionamentos
        emp_id1 = ObjectId()
        emp_id2 = ObjectId()
        emp_id3 = ObjectId()

        # Massa de dados para a Coleção de Empregados
        empregados_dados = [
            {
                "_id": emp_id1,
                "nome": "Luiz Henrique Guedes",
                "email": "luiz.guedes@empresa.com",
                "cargo": "Desenvolvedor Full-Stack Senior",
                "departamento": "Tecnologia"
            },
            {
                "_id": emp_id2,
                "nome": "Elizângela Felix",
                "email": "elizangela.felix@empresa.com",
                "cargo": "Gerente de Projetos",
                "departamento": "PMO"
            },
            {
                "_id": emp_id3,
                "nome": "Carlos Eduardo Silva",
                "email": "carlos.eduardo@empresa.com",
                "cargo": "Analista de Banco de Dados",
                "departamento": "Infraestrutura"
            }
        ]

        # Inserção na coleção de empregados
        empregados_coll.insert_many(empregados_dados)
        print("3 Empregados inseridos com sucesso!")

        # 2. Massa de dados para a Coleção de Projetos (com subdocumentos de Atividades embutidos)
        projetos_dados = [
            {
                "nome": "Sistema iService Mobile",
                "descricao": "Plataforma móvel baseada em geolocalização para oferta de serviços",
                "lider_projeto_id": emp_id2,  # Referência à Gerente Elizângela
                "data_inicio": datetime(2026, 3, 1),
                "atividades": [
                    {
                        "atividade_id": "act_101",
                        "titulo": "Modelagem Geográfica com PostGIS",
                        "descricao": "Mapear coordenadas para o raio de atendimento de prestadores",
                        "responsavel_id": emp_id1,  # Atribuído ao Luiz
                        "status": "Em Andamento",
                        "data_limite": datetime(2026, 6, 1)
                    },
                    {
                        "atividade_id": "act_102",
                        "titulo": "Configuração do Expo Router",
                        "descricao": "Estruturar a navegação nativa do aplicativo mobile",
                        "responsavel_id": emp_id1,
                        "status": "Concluído",
                        "data_limite": datetime(2026, 4, 15)
                    }
                ]
            },
            {
                "nome": "Migração de Infraestrutura AgroecoSys",
                "descricao": "Migrar automações críticas de planilhas para AppSheet",
                "lider_projeto_id": emp_id1,  # Referência ao Luiz Henrique como líder
                "data_inicio": datetime(2026, 4, 10),
                "atividades": [
                    {
                        "atividade_id": "act_201",
                        "titulo": "Criação de Expressões de Validação",
                        "descricao": "Validar regras de negócio nos formulários do AppSheet",
                        "responsavel_id": emp_id1,
                        "status": "Em Andamento",
                        "data_limite": datetime(2026, 5, 25)
                    },
                    {
                        "atividade_id": "act_202",
                        "titulo": "Configuração do Bot de Relatórios",
                        "descricao": "Implementar rotina de disparo de PDFs semanais para SEAPAC",
                        "responsavel_id": emp_id2,
                        "status": "Pendente",
                        "data_limite": datetime(2026, 6, 10)
                    }
                ]
            },
            {
                "nome": "Evolução do Mago Imports Core",
                "descricao": "Refatoração do sistema interno de vendas e controle de estoque",
                "lider_projeto_id": emp_id3,  # Referência ao Carlos Eduardo
                "data_inicio": datetime(2026, 1, 15),
                "atividades": [
                    {
                        "atividade_id": "act_301",
                        "titulo": "Otimização de Queries SQL",
                        "descricao": "Ajustar índices no SQLite/PostgreSQL para acelerar o PDV",
                        "responsavel_id": emp_id3,
                        "status": "Concluído",
                        "data_limite": datetime(2026, 3, 1)
                    }
                ]
            }
        ]

        # Inserção na coleção de projetos
        projetos_coll.insert_many(projetos_dados)
        print("3 Projetos e suas respectivas Atividades incorporadas inseridos com sucesso!")

    except Exception as e:
        print(f"Ocorreu um erro ao popular o banco de dados: {e}")
        
    finally:
        # Fecha a conexão de forma limpa
        client.close()
        print("Conexão com o banco de dados encerrada.")

if __name__ == "__main__":
    main()
