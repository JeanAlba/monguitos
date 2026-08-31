from banco import produtos

def criar_produto(produto_data: dict):
    produtos.insert_one(produto_data)
    return produtos.find_one({"codigo": produto_data["codigo"]}, {"_id": 0})

def listar_produtos():
    return list(produtos.find({}, {"_id": 0}))

def buscar_produto_por_codigo(codigo: int):
    return produtos.find_one({"codigo": codigo}, {"_id": 0})

def atualizar_produto(codigo: int, dados_atualizacao: dict):
    if not dados_atualizacao:
        return buscar_produto_por_codigo(codigo)
    produtos.update_one({"codigo": codigo}, {"$set": dados_atualizacao})
    return buscar_produto_por_codigo(codigo)

def excluir_produto(codigo: int) -> bool:
    resultado = produtos.delete_one({"codigo": codigo})
    return resultado.deleted_count > 0

# --- Buscas Avançadas ---

# 1. Comparação 1 ($gte - maior ou igual)
def buscar_por_preco_minimo(min_preco: float):
    return list(produtos.find({"preco": {"$gte": min_preco}}, {"_id": 0}))

# 2. Comparação 2 ($lte - menor ou igual)
def buscar_por_estoque_maximo(max_quantidade: int):
    return list(produtos.find({"quantidade": {"$lte": max_quantidade}}, {"_id": 0}))

# 3. Lógica 1 ($or - disjunção lógica)
def buscar_por_categoria_ou_status(categoria: str, disponivel: bool):
    query = {
        "$or": [
            {"categoria": categoria},
            {"disponivel": disponivel}
        ]
    }
    return list(produtos.find(query, {"_id": 0}))

# 4. Lógica 2 ($and - conjunção lógica)
def buscar_por_categoria_e_status(categoria: str, disponivel: bool):
    query = {
        "$and": [
            {"categoria": categoria},
            {"disponivel": disponivel}
        ]
    }
    return list(produtos.find(query, {"_id": 0}))

# 5. Combo (Combinação de $and, $or, $lte e $gte)
def buscar_combo(categoria: str, max_preco: float, min_estoque: int):
    query = {
        "$and": [
            {"categoria": categoria},
            {
                "$or": [
                    {"preco": {"$lte": max_preco}},
                    {"quantidade": {"$gte": min_estoque}}
                ]
            }
        ]
    }
    return list(produtos.find(query, {"_id": 0}))
