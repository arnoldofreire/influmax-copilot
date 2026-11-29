from src.services.llm_service import LLMService

def main():
    print('=== InfluMax Copilot — Estrategista de Conteudo (Gemini) ===\n')
    tema = input('Digite o tema do post: ').strip()
    publico = input('Digite o publico-alvo: ').strip()
    contexto = input('Conteudo de suporte opcional (Enter para pular): ').strip()

    service = LLMService()
    print('\nGerando estrategia estruturada...\n')
    res = service.gerar_estrategia(tema, publico, contexto)

    print('GANCHO:', res.gancho_inicial)
    print('\nPILARES:')
    for i, p in enumerate(res.pilares_principais, 1):
        print(f'  {i}. {p}')
    print('\nCTA:', res.chamada_acao)
    print('\nHASHTAGS:', ' '.join(res.hashtags))

if __name__ == '__main__':
    main()
