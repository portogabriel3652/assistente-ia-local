import os

base = r"D:\pasta ia"
tpl_dir = os.path.join(base, "templates")
os.makedirs(tpl_dir, exist_ok=True)

html = """<!DOCTYPE html>
<html lang="pt">
<head>
  <meta charset="UTF-8" />
  <meta name="viewport" content="width=device-width, initial-scale=1.0" />
  <title>OPTIMA+ | Stream Command Center</title>
  <style>
    :root {
      --bg: #050913;
      --panel: rgba(12, 19, 35, 0.94);
      --card: rgba(18, 28, 49, 0.92);
      --border: rgba(56, 189, 248, 0.18);
      --cyan: #22d3ee;
      --green: #10b981;
      --red: #ef4444;
      --text: #f1f5f9;
      --muted: #94a3b8;
    }
    * { box-sizing: border-box; margin: 0; padding: 0; font-family: "Segoe UI", system-ui, sans-serif; }
    body {
      background: radial-gradient(circle at 80% 10%, rgba(34, 211, 238, 0.1), transparent 45%), var(--bg);
      color: var(--text);
      min-height: 100vh;
      padding: 12px;
    }
    .shell {
      max-width: 1480px;
      margin: 0 auto;
      background: var(--panel);
      border: 1px solid var(--border);
      border-radius: 14px;
      overflow: hidden;
      box-shadow: 0 0 45px rgba(0, 0, 0, 0.7);
    }
    .topbar {
      display: flex;
      justify-content: space-between;
      align-items: center;
      padding: 11px 18px;
      border-bottom: 1px solid var(--border);
      background: rgba(8, 13, 24, 0.96);
    }
    .brand { display: flex; align-items: center; gap: 10px; font-weight: 700; letter-spacing: 0.6px; }
    .brand span.tag { color: var(--cyan); font-weight: 500; font-size: 13px; }
    .badges { display: flex; gap: 8px; font-size: 12px; flex-wrap: wrap; }
    .badge {
      background: var(--card);
      border: 1px solid var(--border);
      padding: 5px 10px;
      border-radius: 8px;
      color: var(--cyan);
    }
    .layout {
      display: grid;
      grid-template-columns: 185px 1fr;
      min-height: 780px;
    }
    .sidebar {
      border-right: 1px solid var(--border);
      padding: 12px;
      display: flex;
      flex-direction: column;
      gap: 6px;
      background: rgba(9, 15, 28, 0.88);
    }
    .nav-btn {
      text-align: left;
      background: transparent;
      color: var(--muted);
      border: 1px solid transparent;
      padding: 9px 12px;
      border-radius: 8px;
      cursor: pointer;
      font-size: 13px;
      transition: 0.15s;
    }
    .nav-btn:hover, .nav-btn.active {
      background: rgba(34, 211, 238, 0.13);
      color: var(--text);
      border-color: rgba(34, 211, 238, 0.35);
    }
    .main-grid {
      padding: 12px;
      display: grid;
      grid-template-columns: repeat(4, 1fr);
      gap: 10px;
      align-content: start;
    }
    .card {
      background: var(--card);
      border: 1px solid var(--border);
      border-radius: 12px;
      padding: 12px;
    }
    .card-title {
      font-size: 11px;
      text-transform: uppercase;
      letter-spacing: 0.7px;
      color: var(--muted);
      margin-bottom: 8px;
      display: flex;
      justify-content: space-between;
      align-items: center;
    }
    .big-num { font-size: 21px; font-weight: 700; }
    .sub-muted { font-size: 11px; color: var(--muted); margin-top: 4px; }
    .bar-wrap {
      height: 7px;
      background: rgba(255,255,255,0.08);
      border-radius: 999px;
      overflow: hidden;
      margin-top: 8px;
    }
    .bar-fill { height: 100%; background: var(--cyan); width: 0%; transition: width 0.3s; }
    .sys-row { display: flex; align-items: center; gap: 10px; }
    .ring-wrap { position: relative; width: 64px; height: 64px; flex-shrink: 0; }
    .ring-label {
      position: absolute;
      inset: 0;
      display: flex;
      align-items: center;
      justify-content: center;
      font-size: 13px;
      font-weight: 700;
    }
    .spark-wrap { flex: 1; }
    svg.spark { width: 100%; height: 42px; display: block; margin-top: 4px; }
    .net-grid { display: grid; grid-template-columns: 1fr 1fr; gap: 8px; margin-top: 4px; }
    .net-box {
      background: rgba(5, 9, 19, 0.55);
      border: 1px solid rgba(255,255,255,0.06);
      border-radius: 8px;
      padding: 8px;
    }
    .net-val { font-size: 16px; font-weight: 700; color: var(--cyan); margin-top: 2px; }
    .span-2 { grid-column: span 2; }
    .btn-row { display: flex; gap: 6px; flex-wrap: wrap; margin-top: 8px; }
    .act-btn {
      background: rgba(34, 211, 238, 0.14);
      color: var(--text);
      border: 1px solid rgba(34, 211, 238, 0.35);
      padding: 6px 10px;
      border-radius: 8px;
      font-size: 12px;
      cursor: pointer;
    }
    .act-btn:hover { background: rgba(34, 211, 238, 0.25); }
    .act-btn.green { background: rgba(16, 185, 129, 0.18); border-color: rgba(16, 185, 129, 0.45); }
    .act-btn.danger { background: rgba(239, 68, 68, 0.16); border-color: rgba(239, 68, 68, 0.4); }
    .kv-line {
      display: flex;
      justify-content: space-between;
      font-size: 12px;
      padding: 4px 0;
      border-bottom: 1px solid rgba(255,255,255,0.05);
    }
    .slider-row { margin-top: 6px; }
    .slider-top { display: flex; justify-content: space-between; font-size: 12px; margin-bottom: 3px; }
    input[type="range"] { width: 100%; accent-color: var(--cyan); cursor: pointer; }
    .scene-grid { display: grid; grid-template-columns: 1fr 1fr; gap: 6px; margin-top: 6px; }
    .scene-btn {
      background: rgba(5, 9, 19, 0.65);
      border: 1px solid rgba(255,255,255,0.1);
      color: var(--text);
      padding: 7px 8px;
      border-radius: 8px;
      font-size: 12px;
      cursor: pointer;
      text-align: left;
    }
    .scene-btn.active {
      border-color: var(--cyan);
      background: rgba(34, 211, 238, 0.16);
      color: var(--cyan);
      font-weight: 600;
    }
    .proc-item, .svc-item {
      display: flex;
      justify-content: space-between;
      align-items: center;
      font-size: 12px;
      padding: 5px 0;
      border-bottom: 1px solid rgba(255,255,255,0.05);
      gap: 8px;
    }
    .svc-actions { display: flex; gap: 5px; flex-shrink: 0; }
    .chat-box {
      height: 175px;
      overflow-y: auto;
      background: rgba(5, 9, 19, 0.72);
      border: 1px solid rgba(255,255,255,0.06);
      border-radius: 8px;
      padding: 8px;
      font-size: 12px;
      line-height: 1.45;
      white-space: pre-wrap;
      margin-bottom: 8px;
    }
    .chat-form { display: flex; gap: 6px; }
    .chat-input {
      flex: 1;
      background: rgba(5, 9, 19, 0.85);
      border: 1px solid var(--border);
      color: var(--text);
      border-radius: 8px;
      padding: 7px 10px;
      font-size: 12px;
    }
  </style>
</head>
<body>
  <div class="shell">
    <div class="topbar">
      <div class="brand">
        <span>OPTIMA+</span>
        <span class="tag">| STREAM COMMAND CENTER</span>
      </div>
      <div class="badges">
        <div class="badge" id="badge-scene">Cena: In-Game</div>
        <div class="badge" id="badge-ollama">Ollama: a verificar...</div>
        <div class="badge" id="badge-power">Energia: a verificar...</div>
      </div>
    </div>

    <div class="layout">
      <aside class="sidebar">
        <button class="nav-btn active" onclick="refreshAll()">Dashboard</button>
        <button class="nav-btn" onclick="runProfile('game_live')">Game / Live Mode</button>
        <button class="nav-btn" onclick="runProfile('normal')">Normal Mode</button>
        <button class="nav-btn" onclick="cleanTemp()">Clean Temp</button>
        <button class="nav-btn" onclick="openApp('tiktok_live')">TikTok LIVE</button>
        <button class="nav-btn" onclick="openApp('steam')">Steam</button>
      </aside>

      <main class="main-grid">
        <div class="card">
          <div class="card-title"><span>System Stats</span><span id="cpu-threads">-- T</span></div>
          <div class="sys-row">
            <div class="ring-wrap">
              <svg width="64" height="64" viewBox="0 0 64 64">
                <circle cx="32" cy="32" r="25" fill="none" stroke="rgba(255,255,255,0.1)" stroke-width="6" />
                <circle id="cpu-ring" cx="32" cy="32" r="25" fill="none" stroke="#22d3ee" stroke-width="6"
                  stroke-dasharray="157.08" stroke-dashoffset="157.08" stroke-linecap="round"
                  transform="rotate(-90 32 32)" />
              </svg>
              <div class="ring-label" id="cpu-ring-pct">--%</div>
            </div>
            <div class="spark-wrap">
              <div class="sub-muted" style="margin-top:0">Histórico CPU</div>
              <svg class="spark" id="cpu-spark" viewBox="0 0 140 42">
                <polyline id="cpu-spark-line" fill="none" stroke="#22d3ee" stroke-width="2" points="" />
              </svg>
            </div>
          </div>
        </div>

        <div class="card">
          <div class="card-title"><span>RAM</span><span id="ram-pct-lbl">--%</span></div>
          <div class="big-num" id="ram-gb">-- / -- GB</div>
          <div class="bar-wrap"><div class="bar-fill" id="ram-bar" style="background: var(--green);"></div></div>
          <div class="sub-muted">Memória disponível para jogo e live</div>
        </div>

        <div class="card">
          <div class="card-title"><span>Disk</span><span id="disk-pct-lbl">--%</span></div>
          <div class="big-num" id="disk-free">-- GB</div>
          <div class="bar-wrap"><div class="bar-fill" id="disk-bar" style="background: #38bdf8;"></div></div>
          <div class="sub-muted">Espaço livre na unidade do sistema</div>
        </div>

        <div class="card">
          <div class="card-title"><span>Network</span><span>Tempo real</span></div>
          <div class="net-grid">
            <div class="net-box">
              <div class="sub-muted" style="margin-top:0">Upload</div>
              <div class="net-val" id="net-up">-- Mbps</div>
            </div>
            <div class="net-box">
              <div class="sub-muted" style="margin-top:0">Download</div>
              <div class="net-val" id="net-down">-- Mbps</div>
            </div>
          </div>
        </div>

        <div class="card">
          <div class="card-title"><span>Power &amp; Booster</span><span id="booster-state">Pronto</span></div>
          <div class="btn-row" style="margin-top:4px">
            <button class="act-btn green" onclick="setPower('high_performance')">High Perf</button>
            <button class="act-btn" onclick="setPower('balanced')">Balanced</button>
            <button class="act-btn" onclick="runProfile('game_live')">Live Boost</button>
          </div>
          <div class="sub-muted">Aplica plano de energia e limpeza rápida</div>
        </div>

        <div class="card">
          <div class="card-title"><span>Streaming Tools</span><span>LIVE</span></div>
          <div class="kv-line"><span>Estúdio</span><b>TikTok LIVE / OBS</b></div>
          <div class="kv-line"><span>Tempo de sessão</span><b id="session-timer">00:00:00</b></div>
          <div class="btn-row">
            <button class="act-btn" onclick="openApp('tiktok_live')">Abrir LIVE</button>
            <button class="act-btn" onclick="openApp('steam')">Abrir Steam</button>
          </div>
        </div>

        <div class="card">
          <div class="card-title"><span>Mixer Audio</span><span>Referência</span></div>
          <div class="slider-row">
            <div class="slider-top"><span>Mic</span><span id="val-mic">78%</span></div>
            <input type="range" min="0" max="100" value="78" oninput="document.getElementById('val-mic').textContent = this.value + '%'" />
          </div>
          <div class="slider-row">
            <div class="slider-top"><span>Game Audio</span><span id="val-game">85%</span></div>
            <input type="range" min="0" max="100" value="85" oninput="document.getElementById('val-game').textContent = this.value + '%'" />
          </div>
        </div>

        <div class="card">
          <div class="card-title"><span>Scene Switcher</span><span>Estado</span></div>
          <div class="scene-grid">
            <button class="scene-btn" onclick="selectScene(this, 'Just Chatting')">Just Chatting</button>
            <button class="scene-btn active" onclick="selectScene(this, 'In-Game')">In-Game</button>
            <button class="scene-btn" onclick="selectScene(this, 'BRB')">BRB</button>
            <button class="scene-btn" onclick="selectScene(this, 'Ending')">Ending</button>
          </div>
        </div>

        <div class="card span-2">
          <div class="card-title"><span>Active Processes (Top RAM)</span><span>Gestão segura</span></div>
          <div id="proc-list">A carregar processos...</div>
        </div>

        <div class="card span-2">
          <div class="card-title"><span>AI Assistant Chat ({{ model }})</span><span>Streaming em tempo real</span></div>
          <div class="chat-box" id="chat-box">A iniciar diagnóstico automático...</div>
          <form class="chat-form" onsubmit="sendChat(event)">
            <input class="chat-input" id="chat-input" placeholder="Pergunta sobre RAM, processos ou live..." />
            <button class="act-btn green" id="btn-send" type="submit">Enviar</button>
          </form>
        </div>

        <div class="card span-2">
          <div class="card-title"><span>Windows Background Services</span><span>Controlo rápido</span></div>
          <div class="svc-item">
            <span><b>SysMain</b> — Pré-carregamento em memória</span>
            <div class="svc-actions">
              <button class="act-btn danger" onclick="controlService('SysMain', true)">Parar</button>
              <button class="act-btn green" onclick="controlService('SysMain', false)">Iniciar</button>
            </div>
          </div>
          <div class="svc-item">
            <span><b>DiagTrack</b> — Telemetria em segundo plano</span>
            <div class="svc-actions">
              <button class="act-btn danger" onclick="controlService('DiagTrack', true)">Parar</button>
              <button class="act-btn green" onclick="controlService('DiagTrack', false)">Iniciar</button>
            </div>
          </div>
          <div class="svc-item">
            <span><b>WSearch</b> — Indexação de ficheiros</span>
            <div class="svc-actions">
              <button class="act-btn danger" onclick="controlService('WSearch', true)">Parar</button>
              <button class="act-btn green" onclick="controlService('WSearch', false)">Iniciar</button>
            </div>
          </div>
        </div>
      </main>
    </div>
  </div>

  <script>
    const chatBox = document.getElementById("chat-box");
    const cpuHistory = [];
    const startMs = Date.now();

    function appendLog(author, text) {
      chatBox.textContent += "\\n[" + author + "]\\n" + text + "\\n";
      chatBox.scrollTop = chatBox.scrollHeight;
    }

    function appendStreamChunk(chunk) {
      chatBox.textContent += chunk;
      chatBox.scrollTop = chatBox.scrollHeight;
    }

    function selectScene(el, name) {
      document.querySelectorAll(".scene-btn").forEach(b => b.classList.remove("active"));
      el.classList.add("active");
      document.getElementById("badge-scene").textContent = "Cena: " + name;
      appendLog("Live", "Cena alterada para '" + name + "'.");
    }

    function updateCpuVisuals(cpu) {
      const clamped = Math.max(0, Math.min(100, Number(cpu) || 0));
      const circ = 2 * Math.PI * 25;
      const offset = circ - (clamped / 100) * circ;
      document.getElementById("cpu-ring").style.strokeDashoffset = offset.toFixed(2);
      document.getElementById("cpu-ring-pct").textContent = Math.round(clamped) + "%";

      cpuHistory.push(clamped);
      if (cpuHistory.length > 24) cpuHistory.shift();
      const pts = cpuHistory.map((v, i) => {
        const x = cpuHistory.length === 1 ? 70 : (i / (cpuHistory.length - 1)) * 136 + 2;
        const y = 38 - (v / 100) * 32;
        return x.toFixed(1) + "," + y.toFixed(1);
      }).join(" ");
      document.getElementById("cpu-spark-line").setAttribute("points", pts);
    }

    setInterval(() => {
      const sec = Math.floor((Date.now() - startMs) / 1000);
      const h = String(Math.floor(sec / 3600)).padStart(2, "0");
      const m = String(Math.floor((sec % 3600) / 60)).padStart(2, "0");
      const s = String(sec % 60).padStart(2, "0");
      document.getElementById("session-timer").textContent = h + ":" + m + ":" + s;
    }, 1000);

    async function refreshAll() {
      const res = await fetch("/api/status");
      const data = await res.json();
      const s = data.stats || {};
      const net = data.network || {};

      document.getElementById("badge-ollama").textContent = "Ollama: " + data.ollama_status;
      document.getElementById("badge-power").textContent = "Energia: " + data.power_active;

      const cpu = s.cpu_uso_pct ?? 0;
      document.getElementById("cpu-threads").textContent = (s.cpu_nucleos_logicos ?? "--") + " T";
      updateCpuVisuals(cpu);

      const ramPct = s.ram_uso_pct ?? 0;
      document.getElementById("ram-gb").textContent = (s.ram_usada_gb ?? "--") + " / " + (s.ram_total_gb ?? "--") + " GB";
      document.getElementById("ram-pct-lbl").textContent = ramPct + "%";
      document.getElementById("ram-bar").style.width = Math.min(ramPct, 100) + "%";

      const diskPct = s.disco_uso_pct ?? 0;
      document.getElementById("disk-free").textContent = (s.disco_livre_gb ?? "--") + " GB livres";
      document.getElementById("disk-pct-lbl").textContent = diskPct + "% usado";
      document.getElementById("disk-bar").style.width = Math.min(diskPct, 100) + "%";

      document.getElementById("net-up").textContent = (net.upload_mbps ?? "--") + " Mbps";
      document.getElementById("net-down").textContent = (net.download_mbps ?? "--") + " Mbps";

      const procList = document.getElementById("proc-list");
      procList.innerHTML = "";
      (data.processes || []).forEach(p => {
        const row = document.createElement("div");
        row.className = "proc-item";
        row.innerHTML = "<span>" + p.nome + " — <b>" + p.ram_mb + " MB</b></span>";
        if (!p.protegido) {
          const btn = document.createElement("button");
          btn.className = "act-btn danger";
          btn.textContent = "Encerrar";
          btn.onclick = () => closeProc(p.nome);
          row.appendChild(btn);
        }
        procList.appendChild(row);
      });
    }

    async function setPower(mode) {
      const r = await fetch("/api/power", {
        method: "POST",
        headers: {"Content-Type": "application/json"},
        body: JSON.stringify({mode})
      });
      const d = await r.json();
      appendLog("Sistema", d.mensagem || "Plano alterado.");
      refreshAll();
    }

    async function cleanTemp() {
      const r = await fetch("/api/clean-temp", {method: "POST"});
      const d = await r.json();
      appendLog("Sistema", "Temp: " + d.itens_removidos + " itens removidos, " + d.mb_liberados + " MB livres.");
      refreshAll();
    }

    async function runProfile(profile) {
      document.getElementById("booster-state").textContent = "Ativo";
      const r = await fetch("/api/profile", {
        method: "POST",
        headers: {"Content-Type": "application/json"},
        body: JSON.stringify({profile})
      });
      const d = await r.json();
      appendLog("Sistema", d.resumo || "Perfil aplicado.");
      refreshAll();
    }

    async function openApp(appKey) {
      const r = await fetch("/api/launch", {
        method: "POST",
        headers: {"Content-Type": "application/json"},
        body: JSON.stringify({app_key: appKey})
      });
      const d = await r.json();
      appendLog("Sistema", d.mensagem || "Comando enviado.");
    }

    async function closeProc(name) {
      const r = await fetch("/api/close-process", {
        method: "POST",
        headers: {"Content-Type": "application/json"},
        body: JSON.stringify({name})
      });
      const d = await r.json();
      appendLog("Sistema", d.mensagem || "Processo " + name + " tratado.");
      refreshAll();
    }

    async function controlService(service, stop) {
      const r = await fetch("/api/service", {
        method: "POST",
        headers: {"Content-Type": "application/json"},
        body: JSON.stringify({service, stop})
      });
      const d = await r.json();
      appendLog("Windows", d.mensagem || "Comando enviado.");
    }

    async function sendChat(ev) {
      ev.preventDefault();
      const input = document.getElementById("chat-input");
      const btn = document.getElementById("btn-send");
      const msg = input.value.trim();
      if (!msg) return;

      input.value = "";
      btn.disabled = true;
      appendLog("Você", msg);
      chatBox.textContent += "\\n[Assistente]\\n";

      try {
        const r = await fetch("/api/chat/stream", {
          method: "POST",
          headers: {"Content-Type": "application/json"},
          body: JSON.stringify({message: msg})
        });

        const reader = r.body.getReader();
        const decoder = new TextDecoder();
        let buffer = "";

        while (true) {
          const { value, done } = await reader.read();
          if (done) break;
          buffer += decoder.decode(value, { stream: true });
          const lines = buffer.split("\\n\\n");
          buffer = lines.pop() || "";

          for (const block of lines) {
            if (block.startsWith("data: ")) {
              const payload = JSON.parse(block.slice(6));
              if (payload.chunk) {
                appendStreamChunk(payload.chunk);
              }
            }
          }
        }
        appendStreamChunk("\\n");
      } catch (err) {
        appendLog("Sistema", "Falha no streaming do chat: " + err);
      } finally {
        btn.disabled = false;
      }
    }

    async function runInitialGemini() {
      const r = await fetch("/api/init-gemini", {method: "POST"});
      const d = await r.json();
      appendLog("Gemini", d.diagnostico || "Diagnóstico concluído.");
      refreshAll();
    }

    refreshAll();
    runInitialGemini();
    setInterval(refreshAll, 5000);
  </script>
</body>
</html>
"""

web_app_code = """import json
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
            yield f"data: {json.dumps({'done': True})}\\n\\n"
            return
        for trecho in stream_assistant(msg, stats, DEFAULT_MODEL):
            yield f"data: {json.dumps({'chunk': trecho})}\\n\\n"
        yield f"data: {json.dumps({'done': True})}\\n\\n"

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
"""

with open(os.path.join(tpl_dir, "index.html"), "w", encoding="utf-8") as f:
    f.write(html)

with open(os.path.join(base, "web_app.py"), "w", encoding="utf-8") as f:
    f.write(web_app_code)

print("OK: index.html e web_app.py criados com sucesso.")
