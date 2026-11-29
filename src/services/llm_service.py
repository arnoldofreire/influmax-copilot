import os
from dotenv import load_dotenv
from google import genai
from google.genai import types
from src.models.schemas import EstrategiaConteudo
from src.prompts.system_prompt import SYSTEM_PROMPT, montar_user_prompt

load_dotenv()

class LLMService:
    def __init__(self):
        api_key = os.getenv("GEMINI_API_KEY")
        if not api_key:
            raise ValueError("Configure GEMINI_API_KEY no arquivo .env antes de executar.")
        self.client = genai.Client(api_key=api_key)

    def _obter_modelos_disponiveis(self) -> list[str]:
        candidatos = ["gemini-3.8-flash", "gemini-3.0-flash", "gemini-2.0-flash"]
        try:
            ativos = [
                m.name.replace("models/", "")
                for m in self.client.models.list()
                if "generateContent" in (m.supported_actions or []) and "flash" in m.name
            ]
            if ativos:
                return ativos
        except Exception:
            pass
        return candidatos

    def gerar_estrategia(self, tema: str, publico: str, contexto: str = "") -> EstrategiaConteudo:
        ultimo_erro = None
        for modelo in self._obter_modelos_disponiveis():
            try:
                response = self.client.models.generate_content(
                    model=modelo,
                    contents=montar_user_prompt(tema, publico, contexto),
                    config=types.GenerateContentConfig(
                        system_instruction=SYSTEM_PROMPT,
                        response_mime_type="application/json",
                        response_schema=EstrategiaConteudo,
                        temperature=0.7,
                    ),
                )
                return response.parsed
            except Exception as e:
                print(f"[Aviso] Modelo {modelo} indisponivel no momento. Tentando proximo...")
                ultimo_erro = e
        raise ultimo_erro