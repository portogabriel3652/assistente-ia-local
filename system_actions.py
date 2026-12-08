import os
import re
import shutil
import subprocess
import tempfile
import psutil

GUID_BALANCED = "381b4222-f694-41f0-9685-ff5bb260df2e"
GUID_HIGH_PERFORMANCE = "8c5e7fda-e8bf-4a96-9a85-a6e23a8c635c"

PROCESSOS_PROTEGIDOS = {
    "system",
    "system idle process",
    "registry",
    "smss.exe",
    "csrss.exe",
    "wininit.exe",
    "services.exe",
    "lsass.exe",
    "svchost.exe",
    "fontdrvhost.exe",
    "dwm.exe",
    "explorer.exe",
    "python.exe",
    "pythonw.exe",
    "ollama.exe",
    "ollama app.exe",
}

APPS_CONHECIDOS = {
    "tiktok_live": [
        r"D:\TikTok LIVE Studio\TikTok LIVE Studio.exe",
        r"D:\TikTok LIVE Studio\TikTokLiveStudio.exe",
        r"D:\TikTok LIVE Studio\Launcher.exe",
        r"C:\Program Files\TikTok LIVE Studio\TikTok LIVE Studio.exe",
        r"C:\Program Files (x86)\TikTok LIVE Studio\TikTok LIVE Studio.exe",
    ],
    "steam": [
        r"C:\Program Files (x86)\Steam\steam.exe",
        r"C:\Program Files\Steam\steam.exe",
    ],
}

PASTAS_APPS_CONHECIDOS = {
    "tiktok_live": r"D:\TikTok LIVE Studio",
}


def get_system_stats() -> dict:
    """Retorna métricas atuais de CPU, memória RAM e disco principal."""
    vm = psutil.virtual_memory()
    cpu_percent = psutil.cpu_percent(interval=0.4)
    disk = psutil.disk_usage(os.path.abspath(os.sep))

    processos = []
    for proc in psutil.process_iter(["pid", "name", "memory_info"]):
        try:
            mem_info = proc.info.get("memory_info")
            if mem_info:
                processos.append({
                    "pid": proc.info["pid"],
                    "nome": proc.info["name"] or "Desconhecido",
                    "ram_mb": round(mem_info.rss / (1024 * 1024), 1),
                })
        except (psutil.NoSuchProcess, psutil.AccessDenied):
            continue

    top_ram = sorted(processos, key=lambda x: x["ram_mb"], reverse=True)[:5]

    return {
        "cpu_uso_pct": cpu_percent,
        "cpu_nucleos_logicos": psutil.cpu_count(logical=True),
        "ram_total_gb": round(vm.total / (1024 ** 3), 2),
        "ram_usada_gb": round(vm.used / (1024 ** 3), 2),
        "ram_disponivel_gb": round(vm.available / (1024 ** 3), 2),
        "ram_uso_pct": vm.percent,
        "disco_livre_gb": round(disk.free / (1024 ** 3), 2),
        "disco_uso_pct": disk.percent,
        "top_5_ram": top_ram,
    }


def clean_temp_files() -> dict:
    """Limpa arquivos temporários do usuário que não estejam em uso."""
    temp_dir = tempfile.gettempdir()
    removidos = 0
    bytes_liberados = 0
    ignorados = 0

    for item in os.listdir(temp_dir):
        caminho = os.path.join(temp_dir, item)
        try:
            if os.path.isfile(caminho) or os.path.islink(caminho):
                tamanho = os.path.getsize(caminho)
                os.unlink(caminho)
                removidos += 1
                bytes_liberados += tamanho
            elif os.path.isdir(caminho):
                tamanho = sum(
                    os.path.getsize(os.path.join(dp, fn))
                    for dp, _, filenames in os.walk(caminho)
                    for fn in filenames
                    if os.path.exists(os.path.join(dp, fn))
                )
                shutil.rmtree(caminho)
                removidos += 1
                bytes_liberados += tamanho
        except Exception:
            ignorados += 1

    return {
        "itens_removidos": removidos,
        "mb_liberados": round(bytes_liberados / (1024 * 1024), 2),
        "itens_em_uso_ignorados": ignorados,
    }


def get_power_plans() -> dict:
    """Lista planos de energia do Windows e identifica o plano ativo."""
    try:
        res = subprocess.run(
            ["powercfg", "/list"],
            capture_output=True,
            text=True,
            encoding="utf-8",
            errors="ignore",
            check=True,
        )
        planos = []
        ativo = "Desconhecido"

        for linha in res.stdout.splitlines():
            linha_limpa = linha.strip()
            guid_match = re.search(
                r"([0-9a-fA-F]{8}-[0-9a-fA-F]{4}-[0-9a-fA-F]{4}-[0-9a-fA-F]{4}-[0-9a-fA-F]{12})",
                linha_limpa,
            )
            if not guid_match:
                continue

            guid = guid_match.group(1).lower()
            esta_ativo = "*" in linha_limpa
            nome_match = re.findall(r"\(([^()]+)\)", linha_limpa)
            nome = nome_match[-1].strip() if nome_match else linha_limpa

            if guid == GUID_BALANCED and not nome_match:
                nome = "Equilibrado"
            elif guid == GUID_HIGH_PERFORMANCE and not nome_match:
                nome = "Alto desempenho"

            planos.append({"guid": guid, "nome": nome, "ativo": esta_ativo})
            if esta_ativo:
                ativo = nome

        return {"ok": True, "ativo": ativo, "planos": planos}
    except Exception as e:
        return {"ok": False, "ativo": "Erro ao ler", "planos": [], "erro": str(e)}


def set_power_plan(mode: str) -> dict:
    """Alterna entre 'balanced' (Equilibrado) e 'high_performance' (Alto Desempenho)."""
    info = get_power_plans()
    if not info.get("ok"):
        return {"ok": False, "mensagem": f"Falha ao consultar planos: {info.get('erro', '')}"}

    is_high = mode == "high_performance"
    guid_padrao = GUID_HIGH_PERFORMANCE if is_high else GUID_BALANCED
    alvo_keywords = (
        ["alto desempenho", "high performance", "desempenho máximo", "ultimate performance"]
        if is_high
        else ["equilibrado", "balanced"]
    )

    escolhido = None
    for plano in info.get("planos", []):
        nome_lower = plano["nome"].lower()
        if plano["guid"] == guid_padrao or any(k in nome_lower for k in alvo_keywords):
            escolhido = plano
            break

    guid_alvo = escolhido["guid"] if escolhido else guid_padrao
    nome_alvo = escolhido["nome"] if escolhido else ("Alto Desempenho" if is_high else "Equilibrado")

    try:
        subprocess.run(
            ["powercfg", "/setactive", guid_alvo],
            capture_output=True,
            text=True,
            check=True,
        )
        info_atualizado = get_power_plans()
        ativo_atual = info_atualizado.get("ativo")
        if not ativo_atual or ativo_atual == "Desconhecido":
            ativo_atual = nome_alvo
        return {
            "ok": True,
            "mensagem": f"Plano de energia alterado para: {nome_alvo}",
            "ativo": ativo_atual,
        }
    except Exception as e:
        return {
            "ok": False,
            "mensagem": f"Não foi possível alterar o plano de energia: {e}",
        }


def list_heavy_processes(limit: int = 8) -> list[dict]:
    """Lista os processos que mais consomem RAM, marcando se são protegidos."""
    agregado = {}
    for proc in psutil.process_iter(["pid", "name", "memory_info"]):
        try:
            mem_info = proc.info.get("memory_info")
            nome = (proc.info.get("name") or "Desconhecido").strip()
            if mem_info:
                chave = nome.lower()
                if chave not in agregado:
                    agregado[chave] = {
                        "nome": nome,
                        "ram_mb": 0.0,
                        "pids": [],
                        "protegido": chave in PROCESSOS_PROTEGIDOS,
                    }
                agregado[chave]["ram_mb"] += mem_info.rss / (1024 * 1024)
                agregado[chave]["pids"].append(proc.info["pid"])
        except (psutil.NoSuchProcess, psutil.AccessDenied):
            continue

    lista = [
        {**item, "ram_mb": round(item["ram_mb"], 1)}
        for item in agregado.values()
    ]
    return sorted(lista, key=lambda x: x["ram_mb"], reverse=True)[:limit]


def close_process_by_name(process_name: str) -> dict:
    """Encerra instâncias de um processo não protegido pelo nome."""
    nome_alvo = (process_name or "").strip().lower()
    if not nome_alvo:
        return {"ok": False, "mensagem": "Nome de processo inválido."}

    if nome_alvo in PROCESSOS_PROTEGIDOS:
        return {
            "ok": False,
            "mensagem": f"O processo '{process_name}' está protegido e não pode ser encerrado por aqui.",
        }

    encerrados = 0
    falhas = 0
    for proc in psutil.process_iter(["pid", "name"]):
        try:
            nome_proc = (proc.info.get("name") or "").strip().lower()
            if nome_proc == nome_alvo:
                proc.terminate()
                proc.wait(timeout=3)
                encerrados += 1
        except Exception:
            falhas += 1

    if encerrados > 0:
        return {
            "ok": True,
            "mensagem": f"Encerrado(s) {encerrados} processo(s) '{process_name}' (falhas: {falhas}).",
        }
    return {
        "ok": False,
        "mensagem": f"Nenhum processo '{process_name}' em execução foi encerrado (falhas: {falhas}).",
    }


def run_game_live_profile() -> dict:
    """Aplica o perfil de Jogo / Live: Alto Desempenho, limpeza de temp e resumo de processos."""
    energia = set_power_plan("high_performance")
    limpeza = clean_temp_files()
    processos = list_heavy_processes(limit=6)
    return {
        "energia": energia,
        "limpeza": limpeza,
        "top_processos": processos,
    }


def run_normal_profile() -> dict:
    """Volta ao perfil normal: plano Equilibrado e leitura atualizada."""
    energia = set_power_plan("balanced")
    processos = list_heavy_processes(limit=6)
    return {
        "energia": energia,
        "top_processos": processos,
    }


def launch_app_safe(app_key: str) -> dict:
    """Abre um aplicativo suportado sem executar comandos arbitrários."""
    caminhos = APPS_CONHECIDOS.get(app_key, [])
    for caminho in caminhos:
        if os.path.exists(caminho):
            try:
                subprocess.Popen([caminho], shell=False)
                return {"ok": True, "mensagem": f"Iniciado: {os.path.basename(caminho)}"}
            except Exception as e:
                return {"ok": False, "mensagem": f"Falha ao abrir '{caminho}': {e}"}

    pasta_base = PASTAS_APPS_CONHECIDOS.get(app_key)
    if pasta_base and os.path.isdir(pasta_base):
        for raiz, _, ficheiros in os.walk(pasta_base):
            for fn in ficheiros:
                fn_lower = fn.lower()
                if fn_lower.endswith(".exe") and "unins" not in fn_lower and "crash" not in fn_lower:
                    caminho_encontrado = os.path.join(raiz, fn)
                    try:
                        subprocess.Popen([caminho_encontrado], shell=False)
                        return {"ok": True, "mensagem": f"Iniciado: {fn}"}
                    except Exception as e:
                        return {"ok": False, "mensagem": f"Falha ao abrir '{caminho_encontrado}': {e}"}

    return {
        "ok": False,
        "mensagem": f"Executável para '{app_key}' não encontrado em '{pasta_base or 'caminhos padrão'}'.",
    }