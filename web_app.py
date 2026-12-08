import json
import subprocess
import time
from flask import Flask, Response, jsonify, render_template, request, stream_with_context
import psutil

from agente_gemini import analisar_e_otimizar_ao_abrir
from ollama_client import DEFAULT_MODEL, check_ollama_status, stream_assistant
from system_actions import (
    clean_temp_files,
    close_process_by_name,
    get_power_plans,
    get_system_stats,
    launch_app_safe,
    list_heavy_processes,
    run_game_live_profile,
    run_normal_profile,
    set_power_plan,
)

app = Flask(__name__)

_last_net = psutil.net_io_counters()
_last_net_ts = time.monotonic()

SERVICOS_PERMITIDOS = {
    "SysMain": "SysMain (Superfetch)",
    "DiagTrack": "Telemetria (DiagTrack)",
    "WSearch": "Windows Search",
}


def get_network_rates():
    global _last_net, _last_net_ts
    now = time.monotonic()
    curr = psutil.net_io_counters()
    elapsed = max(now - _last_net_ts, 0.25)
    rx_mbps = ((curr.bytes_recv - _last_net.bytes_recv) * 8) / (elapsed * 1_000_000)
    tx_mbps = ((curr.bytes_sent - _last_net.bytes_sent) * 8) / (elapsed * 1_000_000)
    _last_net = curr
    _last_net_ts = now
    return {
        "download_mbps": round(max(rx_mbps, 0.0), 1),
        "upload_mbps": round(max(tx_mbps, 0.0), 1),
    }


def controlar_servico_windows(service_name: str, stop_service: bool):
    if service_name not in SERVICOS_PERMITIDOS:
        return {"ok": False, "mensagem": "Serviço não permitido."}

    titulo = SERVICOS_PERMITIDOS[service_name]
    cmdlet = "Stop-Service" if stop_service else "Start-Service"
    acao = "parar" if stop_service else "iniciar"
    cmd = f"{cmdlet} -Name '{service_name}' -Force -ErrorAction Stop"

    proc = subprocess.run(
        ["powershell", "-NoProfile", "-Command", cmd],
        capture_output=True,
        text=True,
    )
    if proc.returncode == 0:
        estado = "parado" if stop_service else "iniciado"
        return {"ok": True, "mensagem": f"Serviço '{titulo}' ({service_name}) {estado}."}

    erro = (proc.stderr or proc.stdout or f"Falha ao {acao} {service_name}.").strip()
    return {"ok": False, "mensagem": f"Erro ao {acao} '{titulo}': {erro}"}


@app.route("/")
def index():
    return render_template("index.html", model=DEFAULT_MODEL)


@app.route("/api/status")
def api_status():
    online, msg = check_ollama_status(DEFAULT_MODEL)
    stats = get_system_stats()
    power = get_power_plans()
    procs = list_heavy_processes(limit=6)
    network = get_network_rates()
    return jsonify({
        "ollama_online": online,
        "ollama_status": msg,
        "power_active": power.get("ativo", "Desconhecido"),
        "stats": stats,
        "processes": procs,
        "network": network,
    })


@app.route("/api/power", methods=["POST"])
def api_power():
    mode = (request.json or {}).get("mode", "balanced")
    return jsonify(set_power_plan(mode))


@app.route("/api/clean-temp", methods=["POST"])
def api_clean_temp():
    return jsonify(clean_temp_files())


@app.route("/api/profile", methods=["POST"])
def api_profile():
    profile = (request.json or {}).get("profile", "normal")
    if profile == "game_live":
        res = run_game_live_profile()
        resumo = f"{res['energia'].get('mensagem', '')} | Temp: {res['limpeza'].get('mb_liberados', 0)} MB livres."
    else:
        res = run_normal_profile()
        resumo = res["energia"].get("mensagem", "Perfil normal aplicado.")
    return jsonify({"resumo": resumo})


@app.route("/api/launch", methods=["POST"])
def api_launch():
    app_key = (request.json or {}).get("app_key", "")
    return jsonify(launch_app_safe(app_key))


@app.route("/api/close-process", methods=["POST"])
def api_close_process():
    name = (request.json or {}).get("name", "")
    return jsonify(close_process_by_name(name))


@app.route("/api/service", methods=["POST"])
def api_service():
    data = request.json or {}
    service = str(data.get("service", "")).strip()
    stop = bool(data.get("stop", True))
    return jsonify(controlar_servico_windows(service, stop))


@app.route("/api/chat/stream", methods=["POST"])
def api_chat_stream():
    msg = (request.json or {}).get("message", "").strip()
    stats = get_system_stats()

    @stream_with_context
    def generate():
        if not msg:
            yield f"data: {json.dumps({'done': True})}\n\n"
            return
        for trecho in stream_assistant(msg, stats, DEFAULT_MODEL):
            yield f"data: {json.dumps({'chunk': trecho})}\n\n"
        yield f"data: {json.dumps({'done': True})}\n\n"

    return Response(generate(), mimetype="text/event-stream")


@app.route("/api/init-gemini", methods=["POST"])
def api_init_gemini():
    try:
        diag = analisar_e_otimizar_ao_abrir(auto_executar=True)
    except Exception as exc:
        diag = f"Erro no diagnóstico inicial: {exc}"
    return jsonify({"diagnostico": diag})


if __name__ == "__main__":
    app.run(host="127.0.0.1", port=5000, debug=False, threaded=True)
