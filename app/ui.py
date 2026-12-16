"""ChurrasXGH UI — Tema Brasa & Fogo + UX Interativo Raiz."""
from __future__ import annotations

from app.grill_3d import GRILL_3D_SCRIPT, GRILL_3D_SECTION, GRILL_3D_STYLE

# XGH Axioma #6 (Commit sempre antes de update): PR #1 subiu na main e atropelou o PR #2!
# Fundimos o Tema Brasa & Fogo com os presets/sliders/medidores na marra porque sexta 17h59 nao espera!
INDEX_HTML = """<!DOCTYPE html>
<html lang="pt-BR">
<head>
<script type="importmap">
  {
    "imports": {
      "three": "https://cdn.jsdelivr.net/npm/three@0.160.0/build/three.module.js",
      "three/addons/": "https://cdn.jsdelivr.net/npm/three@0.160.0/examples/jsm/"
    }
  }
</script>
<meta charset="utf-8"/>
<meta name="viewport" content="width=device-width, initial-scale=1"/>
<title>ChurrasXGH — Brasa, Fogo &amp; Sexta 17h59</title>
<link rel="icon" type="image/svg+xml" href="/favicon.svg"/>
<link rel="alternate icon" href="/favicon.ico"/>
<link rel="preconnect" href="https://fonts.googleapis.com"/>
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin/>
<link href="https://fonts.googleapis.com/css2?family=Bebas+Neue&family=Inter:wght@400;600;700;800&display=swap" rel="stylesheet"/>
<style>
  /* XGH Axioma #18: ta bonito, nao rela a mao */
  :root {
    --bg-charcoal: #0d0907;
    --bg-grill: #17100c;
    --bg-card: #211611;
    --border-ember: rgba(255, 94, 0, 0.28);
    --ember: #ff5500;
    --flame: #ff8c00;
    --gold: #ffb703;
    --meat: #e63946;
    --green: #00e676;
    --text-main: #f8f1eb;
    --text-muted: #b8a398;
  }

  * { box-sizing: border-box; }

  body {
    margin: 0;
    min-height: 100vh;
    font-family: 'Inter', system-ui, -apple-system, sans-serif;
    background:
      radial-gradient(circle at 50% -10%, rgba(255, 85, 0, 0.25), transparent 55%),
      radial-gradient(circle at 85% 90%, rgba(230, 57, 70, 0.14), transparent 45%),
      var(--bg-charcoal);
    color: var(--text-main);
    display: flex;
    flex-direction: column;
    align-items: center;
    padding: 28px 16px 60px;
    transition: background 0.35s ease, filter 0.35s ease;
  }

  /* Modo Caos Visual Reversivel: Sexta 17h59 */
  body.caos-sexta-1759 {
    background:
      radial-gradient(circle at 20% 20%, rgba(255, 0, 128, 0.38), transparent 50%),
      radial-gradient(circle at 80% 80%, rgba(0, 230, 118, 0.3), transparent 50%),
      linear-gradient(135deg, #1a002b, #2b0900 50%, #001f1f);
    animation: caosBgPulse 1.6s infinite alternate ease-in-out;
  }

  @keyframes caosBgPulse {
    0% { filter: hue-rotate(0deg) saturate(1.1); }
    100% { filter: hue-rotate(28deg) saturate(1.45); }
  }

  body.caos-sexta-1759 .hero {
    border-color: #ff0080;
    box-shadow: 0 0 36px rgba(255, 0, 128, 0.45), 0 0 60px rgba(255, 183, 3, 0.25);
  }

  body.caos-sexta-1759 .stat-card {
    animation: caosWiggle 0.45s infinite alternate ease-in-out;
    border-color: rgba(255, 183, 3, 0.65);
  }

  @keyframes caosWiggle {
    0% { transform: rotate(-0.8deg) scale(1); }
    100% { transform: rotate(0.8deg) scale(1.015); }
  }

  .btn-caos {
    background: linear-gradient(135deg, #ff0080, #ff5500);
    color: #fff;
    border: 1px solid rgba(255, 255, 255, 0.25);
    border-radius: 12px;
    padding: 12px 18px;
    font-weight: 800;
    cursor: pointer;
    transition: transform 0.15s ease, box-shadow 0.2s ease;
  }

  .btn-caos:hover {
    transform: translateY(-1px);
    box-shadow: 0 6px 20px rgba(255, 0, 128, 0.4);
  }

  .container { width: 100%; max-width: 860px; }

  /* Hero Header (Tema Brasa & Fogo) */
  .hero {
    position: relative;
    text-align: center;
    padding: 34px 24px 26px;
    border-radius: 20px;
    background: linear-gradient(145deg, rgba(38, 22, 14, 0.95), rgba(18, 11, 8, 0.98));
    border: 1px solid var(--border-ember);
    box-shadow: 0 20px 50px rgba(0, 0, 0, 0.65), 0 0 40px rgba(255, 85, 0, 0.12);
    overflow: hidden;
  }

  .hero::before {
    content: "";
    position: absolute;
    inset: -2px;
    background: linear-gradient(90deg, transparent, rgba(255, 140, 0, 0.2), transparent);
    animation: emberSweep 4s infinite linear;
    pointer-events: none;
  }

  @keyframes emberSweep {
    0% { transform: translateX(-100%); }
    100% { transform: translateX(100%); }
  }

  .badge-xgh {
    display: inline-flex;
    align-items: center;
    gap: 8px;
    padding: 6px 14px;
    border-radius: 999px;
    background: rgba(255, 85, 0, 0.16);
    border: 1px solid rgba(255, 140, 0, 0.45);
    color: var(--gold);
    font-size: 0.78rem;
    font-weight: 800;
    letter-spacing: 0.08em;
    text-transform: uppercase;
    margin-bottom: 14px;
  }

  .pulse-dot {
    width: 8px;
    height: 8px;
    border-radius: 50%;
    background: var(--ember);
    box-shadow: 0 0 10px var(--ember);
    animation: pulse 1.5s infinite ease-in-out;
  }

  @keyframes pulse {
    0%, 100% { transform: scale(1); opacity: 1; }
    50% { transform: scale(1.4); opacity: 0.6; }
  }

  h1 {
    font-family: 'Bebas Neue', system-ui, sans-serif;
    font-size: clamp(2.8rem, 7vw, 4.4rem);
    letter-spacing: 0.04em;
    margin: 0;
    line-height: 1;
    background: linear-gradient(180deg, #fff5eb 20%, #ffb703 65%, #ff5500 100%);
    -webkit-background-clip: text;
    -webkit-text-fill-color: transparent;
    text-shadow: 0 6px 24px rgba(255, 85, 0, 0.25);
  }

  .sub {
    color: var(--text-muted);
    margin: 10px auto 0;
    max-width: 560px;
    font-size: 0.94rem;
    line-height: 1.5;
  }

  /* Control Panel */
  .panel {
    margin-top: 22px;
    padding: 24px;
    border-radius: 18px;
    background: var(--bg-grill);
    border: 1px solid var(--border-ember);
    box-shadow: 0 14px 35px rgba(0, 0, 0, 0.45);
  }

  .presets { display: flex; flex-wrap: wrap; gap: 8px; margin-bottom: 18px; }
  .preset-btn {
    background: var(--bg-card);
    color: var(--text-main);
    border: 1px solid var(--border-ember);
    border-radius: 10px;
    padding: 10px 14px;
    font-weight: 600;
    font-size: 13px;
    cursor: pointer;
    transition: transform 0.12s, border-color 0.15s, background 0.15s;
  }
  .preset-btn:hover { border-color: var(--flame); transform: translateY(-1px); }
  .preset-btn.active { background: rgba(255, 85, 0, 0.22); border-color: var(--ember); color: #fff; }

  .inputs-grid {
    display: grid;
    grid-template-columns: repeat(auto-fit, minmax(250px, 1fr));
    gap: 16px;
  }

  .ctrl-card {
    background: var(--bg-card);
    border: 1px solid var(--border-ember);
    border-radius: 14px;
    padding: 16px;
  }
  .ctrl-head { display: flex; justify-content: space-between; align-items: center; margin-bottom: 10px; }
  .ctrl-title { font-weight: 700; font-size: 0.9rem; color: var(--gold); text-transform: uppercase; letter-spacing: 0.04em; }
  .ctrl-val { font-family: 'Bebas Neue', system-ui, sans-serif; font-size: 1.9rem; color: var(--text-main); line-height: 1; }
  .stepper { display: flex; align-items: center; gap: 10px; }
  .step-btn {
    width: 36px; height: 36px; border-radius: 8px; border: 1px solid var(--border-ember);
    background: var(--bg-charcoal); color: var(--text-main); font-size: 18px; font-weight: 700; cursor: pointer;
  }
  .step-btn:hover { border-color: var(--gold); color: var(--gold); }
  input[type="range"] { flex: 1; accent-color: var(--ember); cursor: pointer; }
  .field-hint { font-size: 0.78rem; color: var(--text-muted); margin: 8px 0 0; }

  .actions { display: flex; flex-wrap: wrap; gap: 10px; margin-top: 18px; }
  .btn-brasa {
    flex: 1; min-width: 220px; padding: 14px 20px; border: 0; border-radius: 12px;
    background: linear-gradient(135deg, var(--meat) 0%, var(--ember) 55%, var(--flame) 100%);
    color: #fff; font-size: 1rem; font-weight: 800; letter-spacing: 0.04em; text-transform: uppercase;
    cursor: pointer; box-shadow: 0 10px 28px rgba(255, 85, 0, 0.35);
    transition: transform 0.15s ease, box-shadow 0.15s ease, filter 0.15s ease;
  }
  .btn-brasa:hover { transform: translateY(-2px); box-shadow: 0 14px 34px rgba(255, 85, 0, 0.5); filter: brightness(1.06); }
  .btn-secondary {
    padding: 14px 16px; border-radius: 12px; border: 1px solid var(--border-ember);
    background: var(--bg-card); color: var(--text-main); font-weight: 700; cursor: pointer;
  }
  .btn-secondary:hover { border-color: var(--gold); color: var(--gold); }

  /* Results Grid + Meters */
  .results-grid {
    display: grid;
    grid-template-columns: repeat(auto-fit, minmax(175px, 1fr));
    gap: 14px;
    margin-top: 22px;
  }

  .stat-card {
    background: var(--bg-card);
    border: 1px solid var(--border-ember);
    border-radius: 14px;
    padding: 16px;
    transition: transform 0.2s ease, border-color 0.2s ease;
  }
  .stat-card:hover { transform: translateY(-3px); border-color: var(--flame); }
  .stat-label { font-size: 0.75rem; font-weight: 700; color: var(--text-muted); text-transform: uppercase; letter-spacing: 0.05em; }
  .stat-value { font-family: 'Bebas Neue', system-ui, sans-serif; font-size: 2.1rem; letter-spacing: 0.03em; color: var(--gold); margin: 4px 0 2px; line-height: 1.1; }
  .stat-sub { font-size: 0.78rem; color: var(--text-muted); }
  .meter { height: 7px; background: var(--bg-charcoal); border-radius: 999px; overflow: hidden; margin-top: 10px; }
  .meter-fill { height: 100%; width: 0%; background: linear-gradient(90deg, var(--gold), var(--ember)); transition: width 0.35s ease; }

  .axiom-box {
    margin-top: 18px;
    padding: 14px 18px;
    border-radius: 12px;
    background: rgba(255, 85, 0, 0.09);
    border-left: 4px solid var(--ember);
    color: #ffd6b8;
    font-size: 0.92rem;
    line-height: 1.45;
  }

  details { margin-top: 14px; color: var(--text-muted); font-size: 0.82rem; }
  summary { cursor: pointer; font-weight: 600; user-select: none; }
  pre {
    margin-top: 8px; background: var(--bg-charcoal); border: 1px solid rgba(255, 140, 0, 0.2);
    padding: 12px; border-radius: 10px; overflow-x: auto; color: #ffb703; font-size: 0.8rem;
  }

  footer { margin-top: 28px; text-align: center; font-size: 0.8rem; color: var(--text-muted); }

  .toast {
    position: fixed; bottom: 20px; right: 20px; background: #1b2e22; color: var(--green);
    border: 1px solid var(--green); padding: 10px 16px; border-radius: 10px;
    font-weight: 700; font-size: 13px; opacity: 0; pointer-events: none; transition: opacity 0.2s;
  }
  .toast.show { opacity: 1; }
""" + GRILL_3D_STYLE + """
  .emergency-banner {
    display: flex;
    align-items: center;
    justify-content: space-between;
    gap: 12px;
    padding: 12px 18px;
    margin-bottom: 16px;
    border-radius: 14px;
    background: linear-gradient(90deg, rgba(230, 57, 70, 0.25), rgba(255, 85, 0, 0.22));
    border: 1px solid rgba(230, 57, 70, 0.6);
    color: #ffe8e8;
    font-size: 0.9rem;
    font-weight: 700;
    box-shadow: 0 8px 24px rgba(230, 57, 70, 0.18);
  }
  .emergency-btn {
    background: rgba(230, 57, 70, 0.85);
    color: #fff;
    border: none;
    border-radius: 8px;
    padding: 6px 12px;
    font-size: 0.78rem;
    font-weight: 800;
    cursor: pointer;
    white-space: nowrap;
  }
  .emergency-btn:hover { background: #e63946; }
  .thermo-card {
    margin-top: 16px;
    padding: 16px 18px;
    border-radius: 14px;
    background: rgba(18, 11, 8, 0.85);
    border: 1px solid var(--border-ember);
  }
  .thermo-head {
    display: flex;
    justify-content: space-between;
    align-items: center;
    gap: 10px;
    flex-wrap: wrap;
    margin-bottom: 10px;
    font-weight: 700;
  }
  .thermo-temp {
    font-family: 'Bebas Neue', system-ui, sans-serif;
    font-size: 1.6rem;
    color: var(--gold);
    letter-spacing: 0.04em;
  }
  .thermo-bar {
    height: 12px;
    border-radius: 999px;
    background: rgba(255, 255, 255, 0.08);
    overflow: hidden;
    margin-bottom: 10px;
  }
  .thermo-fill {
    height: 100%;
    width: 65%;
    border-radius: 999px;
    background: linear-gradient(90deg, #ffb703, #ff5500, #e63946);
    transition: width 0.35s ease;
  }
  .thermo-foot {
    display: flex;
    justify-content: space-between;
    align-items: center;
    gap: 10px;
    flex-wrap: wrap;
    font-size: 0.84rem;
    color: var(--text-muted);
  }
</style>
</head>
<body>
  <main class="container">
    <div class="emergency-banner" id="emergencyBanner">
      <span id="emergencyText">🚨 EMERGÊNCIA DO CHURRASQUEIRO: Picanha entrando na grelha — proibido falar de deploy até virar!</span>
      <button class="emergency-btn" onclick="nextEmergency()">📢 Próximo Alerta</button>
    </div>
    <header class="hero">
      <div class="badge-xgh">
        <span class="pulse-dot"></span>
        Deploy Sexta 17h59 &bull; Modo Brasa Ativo
      </div>
      <h1>CHURRAS XGH 🔥</h1>
      <p class="sub">
        Chega de app de padaria! Calculadora de churrasco raiz forjada nos
        <strong>22 Axiomas do Extreme Go Horse</strong>. Compilou? Acendeu a brasa!
      </p>
      <div style="margin-top: 14px; display: flex; justify-content: center; gap: 10px; flex-wrap: wrap;">
        <a href="/carvao" style="display:inline-flex;align-items:center;gap:8px;padding:9px 16px;border-radius:12px;background:rgba(255,85,0,0.16);border:1px solid rgba(255,140,0,0.45);color:#ffb703;text-decoration:none;font-weight:700;font-size:0.9rem;">
          🪨 Central do Carvão &amp; Ponto da Brasa →
        </a>
        <a href="/ana-maria" style="display:inline-flex;align-items:center;gap:8px;padding:9px 16px;border-radius:12px;background:rgba(255,0,128,0.16);border:1px solid rgba(255,0,128,0.45);color:#ffb703;text-decoration:none;font-weight:700;font-size:0.9rem;">
          📺 Truque da Ana Maria →
        </a>
      </div>
    </header>

    <section class="panel">
      <div class="presets">
        <button class="preset-btn" onclick="applyPreset(6, 1, this)">🥩 Esquenta de Sexta (6+1)</button>
        <button class="preset-btn active" onclick="applyPreset(12, 3, this)">🔥 Churras da Firma (12+3)</button>
        <button class="preset-btn" onclick="applyPreset(25, 5, this)">👑 Open Picanha XGH (25+5)</button>
        <button class="preset-btn" onclick="applyPreset(40, 10, this)">💀 Sexta 17h59: Tudo Liberado (40+10)</button>
      </div>

      <div class="inputs-grid">
        <div class="ctrl-card">
          <div class="ctrl-head">
            <span class="ctrl-title">🍻 Adultos Pagantes</span>
            <span class="ctrl-val" id="adultsVal">12</span>
          </div>
          <div class="stepper">
            <button class="step-btn" onclick="stepVal('adults', -1)">−</button>
            <input id="adults" type="range" min="1" max="80" value="12" oninput="syncAndCalc()"/>
            <button class="step-btn" onclick="stepVal('adults', 1)">+</button>
          </div>
          <p class="field-hint">Quem realmente faz o Pix do rateio.</p>
        </div>

        <div class="ctrl-card">
          <div class="ctrl-head">
            <span class="ctrl-title">🥷 Caloteiros Estimados</span>
            <span class="ctrl-val" id="caloteirosVal">3</span>
          </div>
          <div class="stepper">
            <button class="step-btn" onclick="stepVal('caloteiros', -1)">−</button>
            <input id="caloteiros" type="range" min="0" max="40" value="3" oninput="syncAndCalc()"/>
            <button class="step-btn" onclick="stepVal('caloteiros', 1)">+</button>
          </div>
          <p class="field-hint">Chegam cedo, comem picanha e somem na hora de pagar.</p>
        </div>
      </div>

      <div class="actions">
        <button class="btn-brasa" onclick="calcular()">🔥 Acender a Brasa &amp; Calcular</button>
        <button class="btn-secondary" onclick="copiarLista()">📋 Copiar Lista pro WhatsApp</button>
        <button class="btn-secondary" onclick="novoAxioma()">🎲 Axioma + Desculpa Pronta</button>
        <button class="btn-caos" id="btnCaos" onclick="toggleCaosSexta1759()">🚨 Modo Caos Sexta 17h59</button>
      </div>

      <div class="results-grid">
        <div class="stat-card">
          <div class="stat-label">🥩 Picanha &amp; Carnes</div>
          <div class="stat-value" id="mCarne">--</div>
          <div class="stat-sub" id="mCarneSub">450g por pessoa</div>
          <div class="meter"><div class="meter-fill" id="barCarne"></div></div>
        </div>
        <div class="stat-card">
          <div class="stat-label">🍺 Cerveja Gelada</div>
          <div class="stat-value" id="mCerveja">--</div>
          <div class="stat-sub" id="mCervejaSub">-- latas (350ml)</div>
          <div class="meter"><div class="meter-fill" id="barCerveja"></div></div>
        </div>
        <div class="stat-card">
          <div class="stat-label">🔥 Carvão</div>
          <div class="stat-value" id="mCarvao">--</div>
          <div class="stat-sub" id="mCarvaoSub">-- sacos de 5kg</div>
          <div class="meter"><div class="meter-fill" id="barCarvao"></div></div>
        </div>
        <div class="stat-card">
          <div class="stat-label">💸 Rateio / Pagante</div>
          <div class="stat-value" id="mRateio">--</div>
          <div class="stat-sub" id="mRateioSub">Inclui imposto do caloteiro</div>
          <div class="meter"><div class="meter-fill" id="barRateio"></div></div>
        </div>
      </div>

      <div class="axiom-box" id="verdictBox">
        <div><strong>🔥 Veredito XGH:</strong> <span id="verdictText">Carregando brasa...</span></div>
        <div style="margin-top:8px;"><strong>🗣️ Desculpa Pronta:</strong> <span id="excuseText">Carregando desculpa...</span></div>
      </div>

      <div class="thermo-card">
        <div class="thermo-head">
          <span>🌡️ Termômetro Fictício do Carvão &amp; Picanha</span>
          <span class="thermo-temp" id="thermoTemp">340°C</span>
        </div>
        <div class="thermo-bar"><div class="thermo-fill" id="thermoFill"></div></div>
        <div class="thermo-foot">
          <span id="thermoStatus">Ponto ideal da picanha (brasa firme!)</span>
          <button class="step-btn" style="width:auto;padding:6px 12px;font-size:0.8rem;" onclick="abanarBrasa()">💨 Abanar Brasa</button>
        </div>
      </div>

      <details>
        <summary>Ver JSON raiz da API (/api/calcular)</summary>
        <pre id="out">Aguardando brasa...</pre>
      </details>

      <div class="axiom-box" id="caloteBox" style="margin-top: 18px;">
        <div style="display:flex; justify-content:space-between; align-items:center; flex-wrap:wrap; gap:8px; margin-bottom:10px;">
          <strong>🏆 Placar de Caloteiros Fictícios (Zoação Oficial)</strong>
          <button type="button" onclick="zoarCaloteiro()" style="padding:6px 12px; border-radius:8px; border:1px solid var(--border-ember); background:rgba(255,85,0,0.18); color:var(--gold); font-weight:700; cursor:pointer;">🔥 Zoar Caloteiro</button>
        </div>
        <ol id="caloteRanking" style="margin:0; padding-left:20px; line-height:1.65; color:var(--text-main);">
          <li><strong>Zé da Picanha Invisível</strong> — 99 pts de cara-de-pau <em>("Trouxe um pacote de guardanapo e comeu 2kg de contra-filé")</em></li>
          <li><strong>Tio do "Esqueci a Carteira"</strong> — 87 pts <em>("O Pix caiu? Aqui tá sem sinal na churrasqueira...")</em></li>
          <li><strong>Primo do "Só Vou Tomar Água"</strong> — 74 pts <em>("Secou 12 latas e ainda levou marmita")</em></li>
          <li><strong>Cunhado do "Traz o Gelo"</strong> — 62 pts <em>("Chegou às 21h quando a brasa já virou cinza")</em></li>
        </ol>
        <div id="zoacaoMsg" style="margin-top:10px; font-size:0.9rem; color:var(--gold);"></div>
      </div>
    </section>

    <section class="card" id="propinaCard" style="margin-top: 20px; padding: 22px; border-radius: 18px; background: var(--bg-card); border: 1px solid var(--border-ember);">
      <div style="display: flex; flex-wrap: wrap; justify-content: space-between; align-items: center; gap: 12px; margin-bottom: 12px;">
        <div>
          <h2 style="margin: 0; font-family: 'Bebas Neue', sans-serif; font-size: 1.7rem; letter-spacing: 0.04em; color: var(--gold);">
            🪙 Caixinha de Propina Ficticia do Churrasqueiro
          </h2>
          <p style="margin: 4px 0 0; font-size: 0.85rem; color: var(--text-muted);">
            Moeda de mentirinha (XGH$) &bull; Zero dinheiro real &bull; Fure a fila com dignidade XGH
          </p>
        </div>
        <div style="padding: 8px 14px; border-radius: 12px; background: rgba(255, 183, 3, 0.12); border: 1px solid rgba(255, 183, 3, 0.35); font-weight: 800; color: var(--gold);">
          Total na Caixinha: <span id="propinaTotal">0</span> XGH$
        </div>
      </div>

      <div style="display: flex; flex-wrap: wrap; gap: 10px; margin-bottom: 14px;">
        <button type="button" onclick="darPropina('picanha', 10)" style="flex: 1; min-width: 220px; padding: 12px 16px; border-radius: 12px; border: 1px solid rgba(230, 57, 70, 0.55); background: rgba(230, 57, 70, 0.18); color: var(--text-main); font-weight: 700; cursor: pointer;">
          🥩 Furar Fila da Picanha (-10 XGH$ ficticios)
        </button>
        <button type="button" onclick="darPropina('playlist', 5)" style="flex: 1; min-width: 220px; padding: 12px 16px; border-radius: 12px; border: 1px solid rgba(255, 140, 0, 0.55); background: rgba(255, 140, 0, 0.18); color: var(--text-main); font-weight: 700; cursor: pointer;">
          🎵 Furar Fila da Playlist (-5 XGH$ ficticios)
        </button>
      </div>

      <div class="axiom-box" id="propinaStatus" style="margin: 0;">
        <strong>🔥 Status da Fila:</strong> <span id="propinaMsg">Ninguem furou a fila ainda. O churrasqueiro esta de olho...</span>
      </div>
    </section>
""" + GRILL_3D_SECTION + """
    <footer>
      ChurrasXGH &bull; Axioma #19: Testes sao para os fracos &bull; Sexta 17h59 Edition
    </footer>
  </main>

  <div class="toast" id="toast">Copiado! Manda no grupo do churras 🔥</div>

  <script>
    // XGH Axioma #22: se der bug nao fui eu, foi o cache do navegador
    const AXIOMAS = [
      "Axioma #1: Pensou, nao e XGH. Bota a picanha na grelha e vai!",
      "Axioma #5: Compilou? Commitou! Subiu na main sexta 17h59!",
      "Axioma #6: Commit sempre antes de update — senao o merge pega fogo!",
      "Axioma #8: Se faltar carne, a culpa e do estagiario.",
      "Axioma #10: So remenda por cima que sexta 18h ninguem ve.",
      "Axioma #19: Testes sao para os fracos. Testa direto na churrasqueira!"
    ];

    const DESCULPAS = [
      "Meu Pix ta fora do ar, segunda-feira eu acerto sem falta!",
      "Fui buscar gelo no posto e peguei um transito absurdo.",
      "Trouxe 2 pacotes de pao de alho, ja conta como minha parte da picanha.",
      "To de dieta hoje, so vim beliscar uma linguicinha.",
      "O carvao tava umido, por isso a carne demorou 3 horas.",
      "Esqueci a carteira no outro carro, mas na proxima eu pago dobrado!"
    ];

    let lastData = null;

    function showToast(msg) {
      const t = document.getElementById('toast');
      t.textContent = msg;
      t.classList.add('show');
      setTimeout(() => t.classList.remove('show'), 2200);
    }

    function stepVal(id, delta) {
      const el = document.getElementById(id);
      const next = Math.min(Number(el.max), Math.max(Number(el.min), Number(el.value) + delta));
      el.value = next;
      syncAndCalc();
    }

    function applyPreset(a, c, btn) {
      document.querySelectorAll('.preset-btn').forEach(b => b.classList.remove('active'));
      if (btn) btn.classList.add('active');
      document.getElementById('adults').value = a;
      document.getElementById('caloteiros').value = c;
      syncAndCalc();
      showToast(`Preset aplicado: ${a} pagantes + ${c} caloteiros 🔥`);
    }

    function syncAndCalc() {
      document.getElementById('adultsVal').textContent = document.getElementById('adults').value;
      document.getElementById('caloteirosVal').textContent = document.getElementById('caloteiros').value;
      calcular();
    }

    async function calcular() {
      const a = Number(document.getElementById('adults').value);
      const c = Number(document.getElementById('caloteiros').value);
      const r = await fetch(`/api/calcular?adults=${a}&caloteiros=${c}`);
      const data = await r.json();
      lastData = data;

      document.getElementById('out').textContent = JSON.stringify(data, null, 2);

      const latas = Math.ceil((data.cerveja_litros * 1000) / 350);
      const sacos = Math.ceil(data.carvao_kg / 5);
      const custoTotal = (data.picanha_e_carnes_kg * 68) + (data.cerveja_litros * 9.5) + (sacos * 22);
      const rateio = Math.round(custoTotal / data.adults);

      document.getElementById('mCarne').textContent = `${data.picanha_e_carnes_kg} kg`;
      document.getElementById('mCarneSub').textContent = `${data.adults + data.caloteiros} bocas na brasa`;
      document.getElementById('barCarne').style.width = `${Math.min(100, (data.picanha_e_carnes_kg / 25) * 100)}%`;

      document.getElementById('mCerveja').textContent = `${data.cerveja_litros} L`;
      document.getElementById('mCervejaSub').textContent = `~${latas} latas de 350ml`;
      document.getElementById('barCerveja').style.width = `${Math.min(100, (data.cerveja_litros / 90) * 100)}%`;

      document.getElementById('mCarvao').textContent = `${data.carvao_kg} kg`;
      document.getElementById('mCarvaoSub').textContent = `${sacos} saco(s) de 5kg`;
      document.getElementById('barCarvao').style.width = `${Math.min(100, (data.carvao_kg / 25) * 100)}%`;

      document.getElementById('mRateio').textContent = `R$ ${rateio}`;
      document.getElementById('mRateioSub').textContent = data.caloteiros > 0
        ? `Pagando por ${data.caloteiros} caloteiro(s)`
        : 'Milagre: zero caloteiros!';
      document.getElementById('barRateio').style.width = `${Math.min(100, (rateio / 180) * 100)}%`;

      document.getElementById('verdictText').textContent = data.xgh_verdict;
      updateThermometer(data.adults + data.caloteiros);
      const excusePick = DESCULPAS[Math.floor(Math.random() * DESCULPAS.length)];
      document.getElementById('excuseText').textContent = excusePick;
      if (typeof window.updateGrillMeatCount === 'function') {
        window.updateGrillMeatCount(data.picanha_e_carnes_kg);
      }
    }

    function novoAxioma() {
      const pick = AXIOMAS[Math.floor(Math.random() * AXIOMAS.length)];
      const excusePick = DESCULPAS[Math.floor(Math.random() * DESCULPAS.length)];
      document.getElementById('verdictText').textContent = pick;
      document.getElementById('excuseText').textContent = excusePick;
      showToast('Axioma XGH + Desculpa sorteados!');
    }

    let propinaAcumulada = 0;
    const DESCUlPAS_PROPINA = {
      picanha: [
        "Picanha mal passada desviada direto pro seu prato! (Moeda de mentirinha)",
        "Churrasqueiro piscou e voce furou 4 pessoas na fila da tabua!",
        "Propina ficticia aceita! Primeiro corte da picanha garantido."
      ],
      playlist: [
        "Modo modao/pagode ativado na marra! Proxima musica e sua!",
        "DJ da churrasqueira subornado com sucesso (0 reais gastos)!",
        "Playlist furada! Toca aquele som proibido da sexta 17h59!"
      ]
    };

    function darPropina(tipo, valor) {
      propinaAcumulada += valor;
      document.getElementById('propinaTotal').textContent = propinaAcumulada;
      const lista = DESCUlPAS_PROPINA[tipo] || DESCUlPAS_PROPINA.picanha;
      const msg = lista[Math.floor(Math.random() * lista.length)];
      document.getElementById('propinaMsg').textContent = `${msg} (+${valor} XGH$ ficticios na caixinha)`;
      showToast(tipo === 'picanha' ? '🥩 Furou a fila da picanha! (XGH$)' : '🎵 Furou a fila da playlist! (XGH$)');
    }

    const ZOACOES = [
      "🚨 Alerta de churrasco: quem traz só refrigerante quente não opina no ponto da picanha!",
      "🥩 Regra da brasa: caloteiro fictício só pega a ponta queimada da linguiça.",
      "🧊 Chegou sem nada? Vai ficar responsável por abanar a churrasqueira até 22h!",
      "🍖 Picanha sumiu da tábua? Suspeito nº 1: Zé da Picanha Invisível."
    ];

    function zoarCaloteiro() {
      const pick = ZOACOES[Math.floor(Math.random() * ZOACOES.length)];
      document.getElementById('zoacaoMsg').textContent = pick;
      showToast('Zoação de churrasco disparada! 🔥');
    }

    function toggleCaosSexta1759() {
      const active = document.body.classList.toggle('caos-sexta-1759');
      const btn = document.getElementById('btnCaos');
      btn.textContent = active ? '🧘 Reverter Caos (Voltar ao Normal)' : '🚨 Modo Caos Sexta 17h59';
      showToast(active ? '🚨 MODO CAOS SEXTA 17h59 ATIVADO!' : '🧘 Caos revertido! Brasa sob controle.');
    }

    async function copiarLista() {
      if (!lastData) await calcular();
      const txt = `🔥 CHURRAS XGH 🔥\\n👥 ${lastData.adults} pagantes + ${lastData.caloteiros} caloteiros\\n🥩 Carnes: ${lastData.picanha_e_carnes_kg} kg\\n🍺 Cerveja: ${lastData.cerveja_litros} L\\n🔥 Carvao: ${lastData.carvao_kg} kg\\n\\n${lastData.xgh_verdict}`;
      try {
        await navigator.clipboard.writeText(txt);
        showToast('Lista copiada pro WhatsApp! 🔥');
      } catch {
        showToast('Copia manual: ' + lastData.picanha_e_carnes_kg + 'kg carne');
      }
    }

    const EMERGENCIES = [
      "🚨 EMERGÊNCIA DO CHURRASQUEIRO: Picanha entrando na grelha — proibido falar de deploy até virar!",
      "🚨 ALERTA DE CARVÃO: Estagiário trouxe saco molhado! Ativar modo secador de cabelo!",
      "🚨 CÓDIGO VERMELHO: Alguém trouxe linguiça de frango pro churrasco de sexta 17h59!",
      "🚨 AVISO DA CHURRASQUEIRA: Quem não ajudou a acender o fogo só come ponta queimada!"
    ];
    let emergencyIdx = 0;
    let brasaBoost = 0;

    function nextEmergency() {
      emergencyIdx = (emergencyIdx + 1) % EMERGENCIES.length;
      document.getElementById('emergencyText').textContent = EMERGENCIES[emergencyIdx];
    }

    function updateThermometer(totalPeople) {
      const temp = Math.min(480, Math.max(180, 240 + (totalPeople * 4) + brasaBoost));
      const pct = Math.min(100, Math.max(10, ((temp - 150) / 330) * 100));
      let status = "Brasa morna — precisa abanar!";
      if (temp >= 380) status = "🔥 Modo Vulcão Sexta 17h59! Cuidado pra não torrar a picanha!";
      else if (temp >= 300) status = "🥩 Ponto ideal da picanha (brasa firme!)";
      document.getElementById('thermoTemp').textContent = `${temp}°C`;
      document.getElementById('thermoFill').style.width = `${pct}%`;
      document.getElementById('thermoStatus').textContent = status;
    }

    function abanarBrasa() {
      brasaBoost = (brasaBoost + 35) % 140;
      const a = Number(document.getElementById('adults').value);
      const c = Number(document.getElementById('caloteiros').value);
      updateThermometer(a + c);
      showToast('💨 Brasa abanada! Temperatura subiu!');
    }

    window.addEventListener('DOMContentLoaded', syncAndCalc);
  </script>
""" + GRILL_3D_SCRIPT + """
</body>
</html>
"""
