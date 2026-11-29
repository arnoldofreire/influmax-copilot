# InfluMax Copilot — Estrategista de Conteúdo B2B com IA

Aplicação modular em Python desenvolvida para gerar estratégias estruturadas de conteúdo técnico (Gancho, Pilares, Chamada para Ação e Hashtags) utilizando **Engenharia de Prompt** e **Structured Outputs (Pydantic)** com o SDK oficial **Google GenAI**.

## Arquitetura do Projeto
- `src/models/schemas.py`: Validação e tipagem da saída estruturada em JSON via Pydantic.
- `src/prompts/system_prompt.py`: Definição de persona, restrições e injeção de contexto.
- `src/services/llm_service.py`: Integração resiliente com a API do Gemini e fallback automático de modelos.
- `main.py`: Interface CLI interativa.

## Autor
**Arnoldo dos Santos Freire**  
Analista Contábil e Fiscal (CRCAM-017436/O-0) | Desenvolvedor Java & Python