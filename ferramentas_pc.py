import os, shutil, subprocess, tempfile, psutil

def ativar_plano_alto_desempenho() -> str:
    try:
        subprocess.run(["powercfg", "/setactive", "8c5e7fda-e8bf-4a96-9a85-a6e23a8c635c"], check=True, capture_output=True)
        return "Plano de energia 'Alto Desempenho' ativado com sucesso."
    except Exception as e:
        return f"Não foi possível ativar o plano Alto Desempenho: {e}"

def limpar_arquivos_temporarios() -> str:
    pasta_temp = tempfile.gettempdir()
    removidos, bytes_liberados = 0, 0
    for item in os.listdir(pasta_temp):
        caminho = os.path.join(pasta_temp, item)
        try:
            if os.path.isfile(caminho) or os.path.islink(caminho):
                bytes_liberados += os.path.getsize(caminho)
                os.unlink(caminho)
                removidos += 1
            elif os.path.isdir(caminho):
                shutil.rmtree(caminho, ignore_errors=True)
                removidos += 1
        except Exception:
            continue
    return f"Limpeza concluída: {removidos} itens removidos ({round(bytes_liberados / (1024**2), 1)} MB liberados na pasta Temp)."

def encerrar_processo_por_nome(nome_executavel: str) -> str:
    bloqueados = {"explorer.exe", "svchost.exe", "csrss.exe", "wininit.exe", "system", "python.exe"}
    alvo = nome_executavel.strip().lower()
    if alvo in bloqueados:
        return f"Ação bloqueada por segurança: '{nome_executavel}' é um processo essencial."
    encerrados = 0
    for proc in psutil.process_iter(["name"]):
        try:
            if proc.info["name"] and proc.info["name"].lower() == alvo:
                proc.terminate()
                encerrados += 1
        except (psutil.NoSuchProcess, psutil.AccessDenied):
            continue
    return f"Encerradas {encerrados} instância(s) de '{nome_executavel}' com sucesso." if encerrados else f"Nenhum processo ativo encontrado com o nome '{nome_executavel}'."

def preparar_ambiente_live() -> str:
    return f"Ambiente de Live preparado:\n- {ativar_plano_alto_desempenho()}\n- {limpar_arquivos_temporarios()}"
