from fastapi import APIRouter, HTTPException, Query, Response, status
from typing import List
from schemas import ProdutoCreate, ProdutoUpdate, ProdutoResponse
import service

router = APIRouter(prefix="/produtos", tags=["Produtos"])

# ==========================================
# 1. CRUD TRADICIONAL
# ==========================================

@router.post("", response_model=ProdutoResponse, status_code=status.HTTP_201_CREATED, summary="Cadastrar novo produto")
def criar_produto(produto: ProdutoCreate):
    existente = service.buscar_produto_por_codigo(produto.codigo)
    if existente:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail=f"Já existe um produto cadastrado com o código {produto.codigo}."
        )
    return service.criar_produto(produto.model_dump())

@router.get("", response_model=List[ProdutoResponse], status_code=status.HTTP_200_OK, summary="Listar todos os produtos")
def listar_produtos():
    return service.listar_produtos()

@router.get("/{codigo}", response_model=ProdutoResponse, status_code=status.HTTP_200_OK, summary="Consultar produto por código")
def buscar_produto(codigo: int):
    produto = service.buscar_produto_por_codigo(codigo)
    if not produto:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail=f"Produto com o código {codigo} não foi encontrado."
        )
    return produto

@router.put("/{codigo}", response_model=ProdutoResponse, status_code=status.HTTP_200_OK, summary="Atualizar produto existente")
def atualizar_produto(codigo: int, produto: ProdutoUpdate):
    existente = service.buscar_produto_por_codigo(codigo)
    if not existente:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail=f"Produto com o código {codigo} não foi encontrado para atualização."
        )
    dados_atualizados = produto.model_dump(exclude_unset=True)
    return service.atualizar_produto(codigo, dados_atualizados)

@router.delete("/{codigo}", status_code=status.HTTP_204_NO_CONTENT, summary="Excluir produto")
def excluir_produto(codigo: int):
    excluido = service.excluir_produto(codigo)
    if not excluido:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail=f"Produto com o código {codigo} não foi encontrado para exclusão."
        )
    return Response(status_code=status.HTTP_204_NO_CONTENT)

# ==========================================
# 2. BUSCAS AVANÇADAS COM OPERADORES MONGODB
# ==========================================

# 2.1 Comparação 1: Operador $gte
@router.get("/busca/comparacao/preco-minimo", response_model=List[ProdutoResponse], summary="Busca: Preço maior ou igual ($gte)")
def buscar_por_preco_minimo(
    min_preco: float = Query(..., description="Preço mínimo para filtro ($gte)", ge=0)
):
    return service.buscar_por_preco_minimo(min_preco)

# 2.2 Comparação 2: Operador $lte
@router.get("/busca/comparacao/estoque-maximo", response_model=List[ProdutoResponse], summary="Busca: Estoque menor ou igual ($lte)")
def buscar_por_estoque_maximo(
    max_quantidade: int = Query(..., description="Quantidade máxima em estoque ($lte)", ge=0)
):
    return service.buscar_por_estoque_maximo(max_quantidade)

# 2.3 Lógica 1: Operador $or
@router.get("/busca/logica/categoria-ou-status", response_model=List[ProdutoResponse], summary="Busca: Categoria OU Disponibilidade ($or)")
def buscar_por_categoria_ou_status(
    categoria: str = Query(..., description="Nome da categoria"),
    disponivel: bool = Query(..., description="Status de disponibilidade")
):
    return service.buscar_por_categoria_ou_status(categoria, disponivel)

# 2.4 Lógica 2: Operador $and
@router.get("/busca/logica/categoria-e-status", response_model=List[ProdutoResponse], summary="Busca: Categoria E Disponibilidade ($and)")
def buscar_por_categoria_e_status(
    categoria: str = Query(..., description="Nome da categoria"),
    disponivel: bool = Query(..., description="Status de disponibilidade")
):
    return service.buscar_por_categoria_e_status(categoria, disponivel)

# 2.5 Rota Combo: Operadores $and, $or, $lte e $gte
@router.get("/busca/combo/promocao-ou-estoque", response_model=List[ProdutoResponse], summary="Busca Combo: ($and + $or + $lte + $gte)")
def buscar_combo(
    categoria: str = Query(..., description="Categoria obrigatória do produto ($and)"),
    max_preco: float = Query(..., description="Preço promocional máximo ($lte dentro do $or)", ge=0),
    min_estoque: int = Query(..., description="Estoque mínimo ($gte dentro do $or)", ge=0)
):
    """
    Busca produtos da categoria informada ($and) que atendam a pelo menos uma das seguintes condições ($or):
    - Preço menor ou igual ao valor especificado ($lte)
    - Quantidade em estoque maior ou igual ao valor especificado ($gte)
    """
    return service.buscar_combo(categoria, max_preco, min_estoque)
