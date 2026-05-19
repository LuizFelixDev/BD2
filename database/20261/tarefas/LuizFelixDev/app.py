from datetime import datetime
from bson.objectid import ObjectId
from pymongo import MongoClient

CONNECTION_STRING = "mongodb://app_user:user_atividades_2026@localhost:27017/AtividadesProj?authSource=AtividadesProj"

def obter_conexao():
    client = MongoClient(CONNECTION_STRING)
    return client, client["AtividadesProj"]

# =====================================================================
# CREATE: Inserir uma nova atividade em algum projeto existente
# =====================================================================
def criar_atividade(nome_projeto, nova_atividade):
    client, db = obter_conexao()
    try:
        projetos_coll = db["projetos"]
        
        resultado = projetos_coll.update_one(
            {"nome": nome_projeto},
            {"$push": {"atividades": nova_atividade}}
        )
        
        if resultado.modified_count > 0:
            print(f"✔️ CREATE: Atividade '{nova_atividade['titulo']}' inserida com sucesso no projeto '{nome_projeto}'.")
        else:
            print(f"❌ CREATE Erro: Projeto '{nome_projeto}' não encontrado.")
    finally:
        client.close()

# =====================================================================
# READ: Listar todos os projetos e, para cada projeto, listar suas atividades
# =====================================================================
def listar_projetos_e_atividades():
    client, db = obter_conexao()
    try:
        projetos_coll = db["projetos"]
        projetos = projetos_coll.find()
        
        print("\n=================== LENDO DADOS (READ) ===================")
        for proj in projetos:
            print(f"\n📁 Projeto: {proj['nome']}")
            print(f"   Descrição: {proj['descricao']}")
            print("   📋 Atividades Vinculadas:")
            
            if "atividades" in proj and len(proj["atividades"]) > 0:
                for act in proj["atividades"]:
                    prazo_formatado = act['data_limite'].strftime('%d/%m/%Y')
                    print(f"      - [{act['atividade_id']}] {act['titulo']} | Status: {act['status']} (Prazo: {prazo_formatado})")
            else:
                print("      (Nenhuma atividade registrada para este projeto)")
        print("\n==========================================================\n")
    finally:
        client.close()

# =====================================================================
# UPDATE: Atualizar o líder de um projeto específico
# =====================================================================
def atualizar_lider_projeto(nome_projeto, novo_lider_id):
    client, db = obter_conexao()
    try:
        projetos_coll = db["projetos"]
        
        resultado = projetos_coll.update_one(
            {"nome": nome_projeto},
            {"$set": {"lider_projeto_id": ObjectId(novo_lider_id)}}
        )
        
        if resultado.modified_count > 0:
            print(f"✔️ UPDATE: Líder do projeto '{nome_projeto}' atualizado para o ID: {novo_lider_id}.")
        else:
            print(f"⚠️ UPDATE Aviso: O líder do projeto '{nome_projeto}' não foi alterado (id idêntico ou projeto não achado).")
    finally:
        client.close()

# =====================================================================
# DELETE: Remover uma atividade de um projeto
# =====================================================================
def remover_atividade(nome_projeto, id_atividade):
    client, db = obter_conexao()
    try:
        projetos_coll = db["projetos"]

        resultado = projetos_coll.update_one(
            {"nome": nome_projeto},
            {"$pull": {"atividades": {"atividade_id": id_atividade}}}
        )
        
        if resultado.modified_count > 0:
            print(f"✔️ DELETE: Atividade '{id_atividade}' removida do projeto '{nome_projeto}'.")
        else:
            print(f"❌ DELETE Erro: Atividade '{id_atividade}' não encontrada no projeto '{nome_projeto}'.")
    finally:
        client.close()


if __name__ == "__main__":
    print("Iniciando o programa de testes CRUD no MongoDB...\n")
    
    print("--- 1. Exibindo estado atual do banco ---")
    listar_projetos_e_atividades()
    
    print("--- 2. Executando Operação CREATE ---")
    nova_task = {
        "atividade_id": "act_103",
        "titulo": "Integração com API de Mapas",
        "descricao": "Conectar front-end mobile com o serviço de renderização do mapa",
        "responsavel_id": None, 
        "status": "Pendente",
        "data_limite": datetime(2026, 7, 20)
    }
    criar_atividade("Sistema iService Mobile", nova_task)

    print("\n--- 3. Executando Operação UPDATE ---")
    id_novo_lider = "65f1a1b2c3d4e5f6a7b8c901"
    atualizar_lider_projeto("Evolução do Mago Imports Core", id_novo_lider)
    
    print("\n--- 4. Executando Operação DELETE ---")
    remover_atividade("Migração de Infraestrutura AgroecoSys", "act_201")
    
    print("\n--- 5. Exibindo estado final do banco após o CRUD ---")
    listar_projetos_e_atividades()