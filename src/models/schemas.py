from pydantic import BaseModel, Field

class EstrategiaConteudo(BaseModel):
    gancho_inicial: str = Field(description="Frase de abertura de alto impacto")
    pilares_principais: list[str] = Field(description="Lista com 3 a 4 pontos centrais")
    chamada_acao: str = Field(description="Pergunta final para estimular comentarios")
    hashtags: list[str] = Field(description="Lista com 5 hashtags estrategicas")