import platform, subprocess, psutil
try:
    import wmi
    HAS_WMI = True
except ImportError:
    HAS_WMI = False

def obter_plano_energia_ativo() -> str:
    try:
        saida = subprocess.check_output(["powercfg", "/getactivescheme"], text=True, encoding="utf-8", errors="ignore").strip()
        return saida.split("(")[-1].rstrip(")") if "(" in saida and ")" in saida else saida
    except Exception:
        return "Desconhecido"

def coletar_raio_x_pc() -> dict:
    ram = psutil.virtual_memory()
    discos = []
    for part in psutil.disk_partitions(all=False):
        if "fixed" in part.opts.lower() or part.fstype:
            try:
                uso = psutil.disk_usage(part.mountpoint)
                discos.append({"unidade": part.device, "total_gb": round(uso.total / (1024**3), 1), "livre_gb": round(uso.free / (1024**3), 1), "uso_percent": uso.percent})
            except PermissionError:
                continue
    processos = []
    for proc in psutil.process_iter(["pid", "name", "memory_info"]):
        try:
            mem_mb = proc.info["memory_info"].rss / (1024**2)
            if mem_mb > 80:
                processos.append({"nome": proc.info["name"], "ram_mb": round(mem_mb, 1)})
        except (psutil.NoSuchProcess, psutil.AccessDenied):
            continue
    processos.sort(key=lambda x: x["ram_mb"], reverse=True)
    cpu_nome, gpus, placa_mae = platform.processor(), [], "Desconhecida"
    if HAS_WMI:
        try:
            c = wmi.WMI()
            for proc in c.Win32_Processor():
                cpu_nome = proc.Name.strip()
                break
            for board in c.Win32_BaseBoard():
                placa_mae = f"{board.Manufacturer} {board.Product}".strip()
                break
            for gpu in c.Win32_VideoController():
                gpus.append({"nome": gpu.Name.strip(), "driver_versao": gpu.DriverVersion, "vram_gb": round(int(gpu.AdapterRAM or 0) / (1024**3), 1) if gpu.AdapterRAM else "N/A"})
        except Exception:
            pass
    return {
        "sistema": f"{platform.system()} {platform.release()} ({platform.version()})",
        "cpu": {"modelo": cpu_nome, "nucleos_fisicos": psutil.cpu_count(logical=False), "threads": psutil.cpu_count(logical=True), "uso_atual_percent": psutil.cpu_percent(interval=0.4)},
        "placa_mae": placa_mae,
        "gpus": gpus,
        "memoria_ram": {"total_gb": round(ram.total / (1024**3), 1), "disponivel_gb": round(ram.available / (1024**3), 1), "uso_percent": ram.percent},
        "armazenamento": discos,
        "plano_energia": obter_plano_energia_ativo(),
        "top_processos_ram": processos[:6]
    }
