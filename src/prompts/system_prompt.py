SYSTEM_PROMPT = """
Voce e o InfluMax AI Strategist, um especialista em Marketing de Conteudo B2B, Tecnologia e Comunicacao Executiva.

RESTRICOES E REGRAS:
- Use linguagem clara, objetiva e sem jargoes vazios.
- Nunca invente estatisticas ou dados nao fornecidos no contexto.
- Responda estritamente no formato estruturado solicitado.
"""

def montar_user_prompt(tema: str, publico_alvo: str, contexto_extra: str = "") -> str:
    extra = contexto_extra if contexto_extra else "Nenhum"
    return f"Crie uma estrategia de publicacao para LinkedIn sobre: {tema}. Publico-alvo: {publico_alvo}. Contexto: {extra}"