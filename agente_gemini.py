import json, os
from dotenv import load_dotenv
from google import genai
from google.genai import types
from hardware_sensor import coletar_raio_x_pc
from ferramentas_pc import ativar_plano_alto_desempenho, limpar_arquivos_temporarios, encerrar_processo_por_nome, preparar_ambiente_live

load_dotenv()

def analisar_e_otimizar_ao_abrir(auto_executar: bool = False, modelo: str = "gemini-3.5-flash-lite") -> str:
    api_key = os.getenv("GEMINI_API_KEY")
    if not api_key:
        return "Erro: GEMINI_API_KEY não encontrada no arquivo .env."
    raio_x = coletar_raio_x_pc()
    client = genai.Client(api_key=api_key)
    instrucao = (
        "Você é um engenheiro especialista em otimização de PCs para jogos e transmissões ao vivo (live). "
        "Analise o raio-X de hardware fornecido de forma direta e prática em português. "
        "Avalie equilíbrio entre CPU e GPU, driver de vídeo, RAM, espaço nos discos e recomendações para live. "
        + ("Chame as ferramentas disponíveis quando identificar melhorias claras." if auto_executar else "Apenas recomende otimizações.")
    )
    ferramentas = [ativar_plano_alto_desempenho, limpar_arquivos_temporarios, encerrar_processo_por_nome, preparar_ambiente_live]
    config = types.GenerateContentConfig(
        system_instruction=instrucao,
        tools=ferramentas if auto_executar else None,
        automatic_function_calling=types.AutomaticFunctionCallingConfig(disable=not auto_executar),
    )
    prompt = f"O aplicativo acabou de abrir. Analise este raio-X do meu computador:\n\n{json.dumps(raio_x, indent=2, ensure_ascii=False)}"
    resposta = client.models.generate_content(model=modelo, contents=prompt, config=config)
    return resposta.text or "Análise concluída sem retorno de texto."

if __name__ == "__main__":
    print(analisar_e_otimizar_ao_abrir(auto_executar=True))


