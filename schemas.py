from pydantic import BaseModel, Field
from typing import Optional

class ProdutoBase(BaseModel):
    codigo: int = Field(..., description="Código identificador numérico único do produto", example=101)
    nome: str = Field(..., description="Nome do produto", example="Teclado Mecânico RGB")
    categoria: str = Field(..., description="Categoria do produto", example="Periféricos")
    preco: float = Field(..., gt=0, description="Preço unitário do produto (deve ser maior que zero)", example=299.90)
    quantidade: int = Field(..., ge=0, description="Quantidade disponível em estoque", example=15)
    disponivel: bool = Field(default=True, description="Indica se o produto está ativo e disponível para venda", example=True)

class ProdutoCreate(ProdutoBase):
    pass

class ProdutoUpdate(BaseModel):
    nome: Optional[str] = Field(None, description="Nome do produto", example="Teclado Mecânico RGB Pro")
    categoria: Optional[str] = Field(None, description="Categoria do produto", example="Periféricos")
    preco: Optional[float] = Field(None, gt=0, description="Preço unitário do produto", example=279.90)
    quantidade: Optional[int] = Field(None, ge=0, description="Quantidade disponível em estoque", example=20)
    disponivel: Optional[bool] = Field(None, description="Disponibilidade para venda", example=True)

class ProdutoResponse(ProdutoBase):
    pass
