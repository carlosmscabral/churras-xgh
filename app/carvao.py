"""ChurrasXGH — Página dedicada do Carvão & Brasa (Issue #20)."""
from __future__ import annotations

CARVAO_HTML = """<!DOCTYPE html>
<html lang="pt-BR">
<head>
<meta charset="utf-8"/>
<meta name="viewport" content="width=device-width, initial-scale=1"/>
<title>ChurrasXGH — Central do Carvão &amp; Brasa</title>
<link rel="icon" type="image/svg+xml" href="/favicon.svg"/>
<link rel="alternate icon" href="/favicon.ico"/>
<link rel="preconnect" href="https://fonts.googleapis.com"/>
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin/>
<link href="https://fonts.googleapis.com/css2?family=Bebas+Neue&family=Inter:wght@400;600;700;800&display=swap" rel="stylesheet"/>
<style>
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
  }

  .container { width: 100%; max-width: 860px; }

  .top-nav {
    display: flex;
    justify-content: space-between;
    align-items: center;
    margin-bottom: 16px;
    gap: 12px;
    flex-wrap: wrap;
  }

  .back-link {
    display: inline-flex;
    align-items: center;
    gap: 8px;
    padding: 10px 16px;
    border-radius: 12px;
    background: rgba(33, 22, 17, 0.9);
    border: 1px solid var(--border-ember);
    color: var(--gold);
    text-decoration: none;
    font-weight: 700;
    font-size: 0.92rem;
    transition: transform 0.15s ease, border-color 0.2s ease;
  }

  .back-link:hover {
    transform: translateY(-1px);
    border-color: var(--ember);
  }

  .hero {
    text-align: center;
    padding: 30px 24px 24px;
    border-radius: 20px;
    background: linear-gradient(145deg, rgba(38, 22, 14, 0.95), rgba(18, 11, 8, 0.98));
    border: 1px solid var(--border-ember);
    box-shadow: 0 20px 50px rgba(0, 0, 0, 0.65), 0 0 40px rgba(255, 85, 0, 0.12);
    margin-bottom: 22px;
  }

  .badge-xgh {
    display: inline-flex;
    align-items: center;
    gap: 8px;
    padding: 5px 14px;
    border-radius: 999px;
    background: rgba(255, 85, 0, 0.15);
    border: 1px solid rgba(255, 140, 0, 0.45);
    color: var(--gold);
    font-size: 0.78rem;
    font-weight: 700;
    letter-spacing: 0.08em;
    text-transform: uppercase;
    margin-bottom: 10px;
  }

  h1 {
    margin: 0;
    font-family: 'Bebas Neue', sans-serif;
    font-size: clamp(2.2rem, 5vw, 3.2rem);
    letter-spacing: 0.04em;
    color: var(--text-main);
  }

  .sub {
    margin: 8px auto 0;
    max-width: 620px;
    color: var(--text-muted);
    font-size: 0.98rem;
    line-height: 1.5;
  }

  .panel {
    background: var(--bg-grill);
    border: 1px solid var(--border-ember);
    border-radius: 18px;
    padding: 22px;
    margin-bottom: 20px;
    box-shadow: 0 12px 30px rgba(0, 0, 0, 0.45);
  }

  .panel h2 {
    margin: 0 0 14px;
    font-family: 'Bebas Neue', sans-serif;
    font-size: 1.65rem;
    letter-spacing: 0.04em;
    color: var(--flame);
  }

  .grid-2 {
    display: grid;
    grid-template-columns: repeat(auto-fit, minmax(230px, 1fr));
    gap: 14px;
    margin-bottom: 16px;
  }

  .ctrl-card {
    background: var(--bg-card);
    border: 1px solid rgba(255, 94, 0, 0.2);
    border-radius: 14px;
    padding: 14px 16px;
  }

  .ctrl-head {
    display: flex;
    justify-content: space-between;
    align-items: center;
    margin-bottom: 8px;
    font-weight: 700;
    font-size: 0.92rem;
  }

  .ctrl-val {
    color: var(--gold);
    font-size: 1.1rem;
    font-weight: 800;
  }

  input[type="range"] {
    width: 100%;
    accent-color: var(--ember);
    cursor: pointer;
  }

  select {
    width: 100%;
    padding: 9px 10px;
    border-radius: 10px;
    background: #140d0a;
    color: var(--text-main);
    border: 1px solid rgba(255, 94, 0, 0.35);
    font-family: inherit;
    font-weight: 600;
  }

  .result-box {
    display: grid;
    grid-template-columns: repeat(auto-fit, minmax(170px, 1fr));
    gap: 12px;
    margin-top: 12px;
  }

  .stat {
    background: rgba(255, 85, 0, 0.08);
    border: 1px solid rgba(255, 140, 0, 0.3);
    border-radius: 12px;
    padding: 14px;
    text-align: center;
  }

  .stat-num {
    font-family: 'Bebas Neue', sans-serif;
    font-size: 2rem;
    color: var(--gold);
    line-height: 1.1;
  }

  .stat-label {
    font-size: 0.8rem;
    color: var(--text-muted);
    margin-top: 4px;
  }

  .xgh-note {
    margin-top: 14px;
    padding: 12px 14px;
    border-radius: 12px;
    background: rgba(255, 183, 3, 0.1);
    border-left: 4px solid var(--gold);
    font-size: 0.9rem;
    color: var(--text-main);
  }

  .brasa-meter {
    height: 18px;
    border-radius: 999px;
    background: #140d0a;
    border: 1px solid rgba(255, 94, 0, 0.35);
    overflow: hidden;
    margin: 12px 0;
  }

  .brasa-fill {
    height: 100%;
    width: 50%;
    background: linear-gradient(90deg, #555, #ff8c00, #ff5500, #ff0044);
    transition: width 0.25s ease;
  }

  .guide-grid {
    display: grid;
    grid-template-columns: repeat(auto-fit, minmax(220px, 1fr));
    gap: 14px;
  }

  .guide-card {
    background: var(--bg-card);
    border: 1px solid rgba(255, 94, 0, 0.22);
    border-radius: 14px;
    padding: 15px;
  }

  .guide-card h3 {
    margin: 0 0 6px;
    font-size: 1rem;
    color: var(--gold);
  }

  .guide-card p {
    margin: 0;
    font-size: 0.88rem;
    color: var(--text-muted);
    line-height: 1.45;
  }

  .tag {
    display: inline-block;
    margin-top: 8px;
    padding: 3px 8px;
    border-radius: 6px;
    font-size: 0.72rem;
    font-weight: 700;
    background: rgba(255, 85, 0, 0.18);
    color: var(--flame);
  }

  footer {
    margin-top: 10px;
    text-align: center;
    color: var(--text-muted);
    font-size: 0.82rem;
  }
</style>
</head>
<body>
  <div class="container">
    <nav class="top-nav">
      <a class="back-link" href="/">← Voltar para o Churrasco Principal</a>
      <span class="badge-xgh" style="margin:0;">🪨 Issue #20 &bull; Módulo Carvão XGH</span>
    </nav>

    <header class="hero">
      <div class="badge-xgh">🔥 Sexta 17h59 &bull; Sem Brasa Não Tem Deploy</div>
      <h1>CENTRAL DO CARVÃO XGH</h1>
      <p class="sub">
        Porque calcular picanha sem calcular carvão é igual subir em produção sem rollback.
        Estime sacos, meça a brasa no olhômetro e domine a arte do abano raiz.
      </p>
    </header>

    <section class="panel">
      <h2>1. Calculadora de Sacos de Carvão</h2>
      <div class="grid-2">
        <div class="ctrl-card">
          <div class="ctrl-head">
            <span>👥 Galera no Churras</span>
            <span class="ctrl-val" id="pessoasVal">15</span>
          </div>
          <input id="pessoas" type="range" min="2" max="80" value="15" oninput="calcCarvao()"/>
        </div>

        <div class="ctrl-card">
          <div class="ctrl-head">
            <span>⏱️ Duração (horas)</span>
            <span class="ctrl-val" id="horasVal">5h</span>
          </div>
          <input id="horas" type="range" min="2" max="12" value="5" oninput="calcCarvao()"/>
        </div>

        <div class="ctrl-card">
          <div class="ctrl-head">
            <span>🧱 Tipo de Churrasqueira</span>
          </div>
          <select id="tipo" onchange="calcCarvao()">
            <option value="1.0">Alvenaria Raiz (padrão firma)</option>
            <option value="0.85">Bafo / Tambor (economiza brasa)</option>
            <option value="1.35">Fogo de Chão / Aberta (queima tudo)</option>
            <option value="0.0">Elétrica de Apartamento (alerta XGH)</option>
          </select>
        </div>
      </div>

      <div class="result-box">
        <div class="stat">
          <div class="stat-num" id="sacosOut">3</div>
          <div class="stat-label">Sacos de 5kg (com margem XGH)</div>
        </div>
        <div class="stat">
          <div class="stat-num" id="kgOut">15 kg</div>
          <div class="stat-label">Carvão Total Estimado</div>
        </div>
        <div class="stat">
          <div class="stat-num" id="acendedorOut">1</div>
          <div class="stat-label">Caixa de Acendedor / Papelão</div>
        </div>
      </div>
      <div class="xgh-note" id="carvaoNote">
        Axioma XGH do Carvão: sempre compre 1 saco extra porque sexta 17h59 sempre brota gente.
      </div>
    </section>

    <section class="panel">
      <h2>2. Medidor Fictício de Ponto da Brasa</h2>
      <div class="ctrl-card">
        <div class="ctrl-head">
          <span>🌡️ Nível da Brasa no Olhômetro</span>
          <span class="ctrl-val" id="brasaPct">55% — 320°C</span>
        </div>
        <input id="brasaRange" type="range" min="0" max="100" value="55" oninput="updateBrasa()"/>
        <div class="brasa-meter"><div class="brasa-fill" id="brasaFill"></div></div>
        <div class="xgh-note" id="brasaStatus">
          Brasa cinzenta no ponto! Manda a picanha e abre a primeira gelada.
        </div>
      </div>
    </section>

    <section class="panel">
      <h2>3. Guia Zoeiro de Acendimento</h2>
      <div class="guide-grid">
        <div class="guide-card">
          <h3>📦 Abano de Papelão</h3>
          <p>Pegue a tampa da caixa de cerveja vazia. Movimento firme de pulso. Cansa o braço, mas gera respeito imediato na roda.</p>
          <span class="tag">Clássico Raiz</span>
        </div>
        <div class="guide-card">
          <h3>💨 Secador de Cabelo</h3>
          <p>Modo turbo no máximo apontado pra entrada de ar. Transforma qualquer churrasqueira tímida em fornalha industrial em 90 segundos.</p>
          <span class="tag">Engenharia XGH</span>
        </div>
        <div class="guide-card">
          <h3>🌀 Ventilador na Cara da Visita</h3>
          <p>Colocar o ventilador de coluna na frente da brasa voa cinza no copo de todo mundo. Use apenas se quiser encerrar o churras cedo.</p>
          <span class="tag">Risco Crítico</span>
        </div>
      </div>
    </section>

    <footer>
      ChurrasXGH &bull; Humor fictício de churrasco &bull; <a href="/" style="color: var(--gold);">Voltar ao início</a>
    </footer>
  </div>

<script>
  function calcCarvao() {
    const pessoas = Number(document.getElementById('pessoas').value);
    const horas = Number(document.getElementById('horas').value);
    const fator = Number(document.getElementById('tipo').value);

    document.getElementById('pessoasVal').textContent = pessoas;
    document.getElementById('horasVal').textContent = horas + 'h';

    if (fator === 0) {
      document.getElementById('sacosOut').textContent = '0';
      document.getElementById('kgOut').textContent = '0 kg';
      document.getElementById('acendedorOut').textContent = '0';
      document.getElementById('carvaoNote').textContent =
        'Churrasqueira elétrica detectada! Zero carvão necessário, mas o conselho XGH recomenda uma extensão de 20A.';
      return;
    }

    const kgBase = (pessoas * 0.45 + horas * 1.1) * fator;
    const sacos = Math.max(1, Math.ceil(kgBase / 5) + 1);
    const kgTotal = sacos * 5;

    document.getElementById('sacosOut').textContent = sacos;
    document.getElementById('kgOut').textContent = kgTotal + ' kg';
    document.getElementById('acendedorOut').textContent = sacos >= 4 ? '2' : '1';
    document.getElementById('carvaoNote').textContent =
      `Inclui +1 saco de margem XGH (${kgTotal}kg no total) pra garantir que a última linguiça não fique crua.`;
  }

  function updateBrasa() {
    const val = Number(document.getElementById('brasaRange').value);
    const temp = Math.round(60 + val * 4.8);
    document.getElementById('brasaPct').textContent = `${val}% — ${temp}°C`;
    document.getElementById('brasaFill').style.width = val + '%';

    let msg = '';
    if (val < 20) {
      msg = 'Só fumaça no olho do vizinho. Cadê o papelão pra abanar isso aí?';
    } else if (val < 45) {
      msg = 'Esquentando ainda... dá pra assar pão de alho se tiver paciência.';
    } else if (val < 75) {
      msg = 'Brasa cinzenta no ponto! Manda a picanha e abre a primeira gelada.';
    } else if (val < 90) {
      msg = 'Chama de dragão! Sobe a grelha ou vai virar carvão gourmet.';
    } else {
      msg = 'VULCÃO XGH SEXTA 17H59! Até o espeto tá pedindo arrego.';
    }
    document.getElementById('brasaStatus').textContent = msg;
  }

  calcCarvao();
  updateBrasa();
</script>
</body>
</html>
"""
