"""ChurrasXGH interactive BBQ UI (zero padaria, 100% brasa e XGH)."""
from __future__ import annotations

# XGH Axioma #10: so remenda por cima que sexta 18h ninguem ve
# XGH Axioma #1: pensou demais virou padaria, mete brasa no HTML direto!
INDEX_HTML = """<!DOCTYPE html>
<html lang="pt-BR">
<head>
<meta charset="utf-8"/>
<meta name="viewport" content="width=device-width, initial-scale=1"/>
<title>ChurrasXGH — Brasa, Picanha &amp; Deploy Sexta 17h59</title>
<style>
  :root {
    --bg: #120e0c;
    --panel: #1d1613;
    --panel-2: #261c18;
    --border: #3d2b24;
    --ember: #ff5722;
    --gold: #ffb300;
    --green: #00e676;
    --text: #f5ebe6;
    --muted: #b5a39b;
  }
  * { box-sizing: border-box; }
  body {
    margin: 0;
    font-family: system-ui, -apple-system, Segoe UI, Roboto, sans-serif;
    background: radial-gradient(circle at top right, #2e150c 0%, var(--bg) 55%);
    color: var(--text);
    min-height: 100vh;
    padding: 24px 16px 60px;
  }
  .wrap { max-width: 860px; margin: 0 auto; }
  .topbar {
    display: flex; flex-wrap: wrap; justify-content: space-between; align-items: center;
    gap: 12px; padding: 12px 16px; border: 1px solid var(--border);
    border-radius: 12px; background: rgba(29, 22, 19, 0.9); margin-bottom: 20px;
  }
  .badge {
    display: inline-flex; align-items: center; gap: 8px; font-size: 12px; font-weight: 700;
    letter-spacing: 0.04em; text-transform: uppercase; color: var(--green);
    background: rgba(0, 230, 118, 0.12); border: 1px solid rgba(0, 230, 118, 0.35);
    padding: 6px 10px; border-radius: 999px;
  }
  .dot { width: 8px; height: 8px; border-radius: 50%; background: var(--green); box-shadow: 0 0 8px var(--green); }
  h1 { margin: 0; font-size: clamp(28px, 4vw, 40px); letter-spacing: -0.02em; }
  h1 span { color: var(--ember); }
  .sub { color: var(--muted); margin: 6px 0 0; font-size: 14px; }
  .presets { display: flex; flex-wrap: wrap; gap: 8px; margin: 18px 0; }
  .preset-btn {
    background: var(--panel-2); color: var(--text); border: 1px solid var(--border);
    border-radius: 10px; padding: 10px 14px; font-weight: 600; font-size: 13px;
    cursor: pointer; transition: transform 0.12s, border-color 0.15s, background 0.15s;
  }
  .preset-btn:hover { border-color: var(--ember); transform: translateY(-1px); }
  .preset-btn.active { background: rgba(255, 87, 34, 0.2); border-color: var(--ember); color: #fff; }
  .grid { display: grid; grid-template-columns: repeat(auto-fit, minmax(260px, 1fr)); gap: 16px; }
  .card {
    background: var(--panel); border: 1px solid var(--border); border-radius: 14px;
    padding: 18px; box-shadow: 0 10px 30px rgba(0,0,0,0.35);
  }
  .ctrl-head { display: flex; justify-content: space-between; align-items: center; margin-bottom: 10px; }
  .ctrl-title { font-weight: 700; font-size: 15px; }
  .ctrl-val { font-size: 22px; font-weight: 800; color: var(--gold); }
  .stepper { display: flex; align-items: center; gap: 10px; }
  .step-btn {
    width: 36px; height: 36px; border-radius: 8px; border: 1px solid var(--border);
    background: var(--panel-2); color: var(--text); font-size: 18px; font-weight: 700;
    cursor: pointer;
  }
  .step-btn:hover { border-color: var(--gold); color: var(--gold); }
  input[type="range"] { flex: 1; accent-color: var(--ember); cursor: pointer; }
  .actions { display: flex; flex-wrap: wrap; gap: 10px; margin-top: 18px; }
  .btn-primary {
    flex: 1; min-width: 200px; padding: 13px 18px; border: 0; border-radius: 10px;
    background: linear-gradient(135deg, #ff5722, #d84315); color: #fff;
    font-weight: 800; font-size: 15px; cursor: pointer; box-shadow: 0 6px 20px rgba(255, 87, 34, 0.35);
  }
  .btn-secondary {
    padding: 13px 16px; border-radius: 10px; border: 1px solid var(--border);
    background: var(--panel-2); color: var(--text); font-weight: 700; cursor: pointer;
  }
  .btn-secondary:hover { border-color: var(--gold); }
  .metrics { display: grid; grid-template-columns: repeat(auto-fit, minmax(180px, 1fr)); gap: 14px; margin-top: 20px; }
  .metric {
    background: var(--panel); border: 1px solid var(--border); border-radius: 14px; padding: 16px;
  }
  .metric-label { font-size: 12px; color: var(--muted); text-transform: uppercase; letter-spacing: 0.05em; }
  .metric-value { font-size: 28px; font-weight: 800; margin: 6px 0 4px; color: #fff; }
  .metric-sub { font-size: 12px; color: var(--gold); }
  .meter { height: 7px; background: #2d211c; border-radius: 999px; overflow: hidden; margin-top: 10px; }
  .meter-fill { height: 100%; width: 0%; background: linear-gradient(90deg, var(--gold), var(--ember)); transition: width 0.35s ease; }
  .verdict {
    margin-top: 18px; padding: 14px 16px; border-radius: 12px;
    background: rgba(255, 179, 0, 0.08); border: 1px dashed rgba(255, 179, 0, 0.45);
    font-size: 14px; line-height: 1.45;
  }
  .toast {
    position: fixed; bottom: 20px; right: 20px; background: #1b2e22; color: var(--green);
    border: 1px solid var(--green); padding: 10px 16px; border-radius: 10px;
    font-weight: 700; font-size: 13px; opacity: 0; pointer-events: none; transition: opacity 0.2s;
  }
  .toast.show { opacity: 1; }
</style>
</head>
<body>
<div class="wrap">
  <div class="topbar">
    <div>
      <h1>Churras<span>XGH</span> 🔥</h1>
      <p class="sub">Zero Padaria • 100% Brasa &amp; Axioma #5 (Compilou? Subiu na sexta 17h59!)</p>
    </div>
    <div class="badge"><span class="dot"></span> Modo Sexta 17h59 ATIVO</div>
  </div>

  <div class="presets">
    <button class="preset-btn" onclick="applyPreset(6, 1, this)">🥩 Esquenta de Sexta (6+1)</button>
    <button class="preset-btn active" onclick="applyPreset(12, 3, this)">🔥 Churras da Firma (12+3)</button>
    <button class="preset-btn" onclick="applyPreset(25, 5, this)">👑 Open Picanha XGH (25+5)</button>
    <button class="preset-btn" onclick="applyPreset(40, 10, this)">💀 Sexta 17h59: Tudo Liberado (40+10)</button>
  </div>

  <div class="grid">
    <div class="card">
      <div class="ctrl-head">
        <span class="ctrl-title">🍻 Adultos Pagantes</span>
        <span class="ctrl-val" id="adultsVal">12</span>
      </div>
      <div class="stepper">
        <button class="step-btn" onclick="stepVal('adults', -1)">−</button>
        <input id="adults" type="range" min="1" max="80" value="12" oninput="syncAndCalc()"/>
        <button class="step-btn" onclick="stepVal('adults', 1)">+</button>
      </div>
      <p class="sub">Quem realmente faz o Pix do rateio.</p>
    </div>

    <div class="card">
      <div class="ctrl-head">
        <span class="ctrl-title">🥷 Caloteiros Estimados</span>
        <span class="ctrl-val" id="caloteirosVal">3</span>
      </div>
      <div class="stepper">
        <button class="step-btn" onclick="stepVal('caloteiros', -1)">−</button>
        <input id="caloteiros" type="range" min="0" max="40" value="3" oninput="syncAndCalc()"/>
        <button class="step-btn" onclick="stepVal('caloteiros', 1)">+</button>
      </div>
      <p class="sub">Chegam cedo, comem picanha e somem na hora de pagar.</p>
    </div>
  </div>

  <div class="actions">
    <button class="btn-primary" onclick="calcular()">🔥 Recalcular Churras XGH</button>
    <button class="btn-secondary" onclick="copiarLista()">📋 Copiar Lista pro WhatsApp</button>
    <button class="btn-secondary" onclick="novoAxioma()">🎲 Axioma XGH Aleatório</button>
  </div>

  <div class="metrics">
    <div class="metric">
      <div class="metric-label">🥩 Picanha &amp; Carnes</div>
      <div class="metric-value" id="mCarne">--</div>
      <div class="metric-sub" id="mCarneSub">450g por pessoa</div>
      <div class="meter"><div class="meter-fill" id="barCarne"></div></div>
    </div>
    <div class="metric">
      <div class="metric-label">🍺 Cerveja Gelada</div>
      <div class="metric-value" id="mCerveja">--</div>
      <div class="metric-sub" id="mCervejaSub">-- latas (350ml)</div>
      <div class="meter"><div class="meter-fill" id="barCerveja"></div></div>
    </div>
    <div class="metric">
      <div class="metric-label">🔥 Carvão</div>
      <div class="metric-value" id="mCarvao">--</div>
      <div class="metric-sub" id="mCarvaoSub">-- sacos de 5kg</div>
      <div class="meter"><div class="meter-fill" id="barCarvao"></div></div>
    </div>
    <div class="metric">
      <div class="metric-label">💸 Rateio / Pagante</div>
      <div class="metric-value" id="mRateio">--</div>
      <div class="metric-sub" id="mRateioSub">Inclui imposto do caloteiro</div>
      <div class="meter"><div class="meter-fill" id="barRateio"></div></div>
    </div>
  </div>

  <div class="verdict" id="verdictBox">
    <strong>Veredito XGH:</strong> <span id="verdictText">Carregando brasa...</span>
  </div>
</div>

<div class="toast" id="toast">Copiado! Manda no grupo do churras 🔥</div>

<script>
  // XGH Axioma #22: se der bug nao fui eu, foi o cache do navegador
  const AXIOMAS = [
    "Axioma #1: Pensou, nao e XGH. Bota a picanha na grelha e vai!",
    "Axioma #5: Compilou? Commitou! Subiu na main sexta 17h59!",
    "Axioma #8: Se faltar carne, a culpa e do estagiario.",
    "Axioma #10: So remenda por cima que sexta 18h ninguem ve.",
    "Axioma #19: Testes sao para os fracos. Testa direto na churrasqueira!"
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
  }

  function novoAxioma() {
    const pick = AXIOMAS[Math.floor(Math.random() * AXIOMAS.length)];
    document.getElementById('verdictText').textContent = pick;
    showToast('Axioma XGH sorteado!');
  }

  async function copiarLista() {
    if (!lastData) await calcular();
    const txt = `🔥 CHURRAS XGH 🔥\n👥 ${lastData.adults} pagantes + ${lastData.caloteiros} caloteiros\n🥩 Carnes: ${lastData.picanha_e_carnes_kg} kg\n🍺 Cerveja: ${lastData.cerveja_litros} L\n🔥 Carvao: ${lastData.carvao_kg} kg\n\n${lastData.xgh_verdict}`;
    try {
      await navigator.clipboard.writeText(txt);
      showToast('Lista copiada pro WhatsApp! 🔥');
    } catch {
      showToast('Copia manual: ' + lastData.picanha_e_carnes_kg + 'kg carne');
    }
  }

  syncAndCalc();
</script>
</body>
</html>
"""
