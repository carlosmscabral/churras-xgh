"""ChurrasXGH UI — Tema Brasa & Fogo (Chega de App de Padaria!)."""
# XGH Axioma #12: segunda a gente refatora esse CSS na brasa

INDEX_HTML = """<!DOCTYPE html>
<html lang="pt-BR">
<head>
<meta charset="utf-8"/>
<meta name="viewport" content="width=device-width, initial-scale=1"/>
<title>ChurrasXGH — Brasa, Fogo &amp; Sexta 17h59</title>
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
    padding: 28px 16px 48px;
  }

  .container {
    width: 100%;
    max-width: 820px;
  }

  /* Hero Header */
  .hero {
    position: relative;
    text-align: center;
    padding: 36px 24px 28px;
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
    max-width: 540px;
    font-size: 0.96rem;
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

  .inputs-grid {
    display: grid;
    grid-template-columns: repeat(auto-fit, minmax(220px, 1fr));
    gap: 18px;
  }

  .field {
    display: flex;
    flex-direction: column;
    gap: 8px;
  }

  label {
    font-size: 0.85rem;
    font-weight: 700;
    color: var(--gold);
    text-transform: uppercase;
    letter-spacing: 0.04em;
  }

  .field-hint {
    font-size: 0.78rem;
    color: var(--text-muted);
    margin-top: -4px;
  }

  input[type="number"] {
    width: 100%;
    padding: 13px 16px;
    border-radius: 12px;
    border: 1px solid rgba(255, 140, 0, 0.3);
    background: var(--bg-charcoal);
    color: var(--text-main);
    font-size: 1.15rem;
    font-weight: 700;
    outline: none;
    transition: border-color 0.2s, box-shadow 0.2s;
  }

  input[type="number"]:focus {
    border-color: var(--ember);
    box-shadow: 0 0 0 3px rgba(255, 85, 0, 0.22);
  }

  .btn-brasa {
    margin-top: 20px;
    width: 100%;
    padding: 16px 24px;
    border: 0;
    border-radius: 12px;
    background: linear-gradient(135deg, var(--meat) 0%, var(--ember) 55%, var(--flame) 100%);
    color: #fff;
    font-size: 1.05rem;
    font-weight: 800;
    letter-spacing: 0.05em;
    text-transform: uppercase;
    cursor: pointer;
    box-shadow: 0 10px 28px rgba(255, 85, 0, 0.35);
    transition: transform 0.15s ease, box-shadow 0.15s ease, filter 0.15s ease;
  }

  .btn-brasa:hover {
    transform: translateY(-2px);
    box-shadow: 0 14px 34px rgba(255, 85, 0, 0.5);
    filter: brightness(1.06);
  }

  .btn-brasa:active {
    transform: translateY(1px);
  }

  /* Results Grid */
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
    padding: 18px 16px;
    text-align: center;
    transition: transform 0.2s ease, border-color 0.2s ease;
  }

  .stat-card:hover {
    transform: translateY(-3px);
    border-color: var(--flame);
  }

  .stat-icon {
    font-size: 1.8rem;
    margin-bottom: 6px;
  }

  .stat-value {
    font-family: 'Bebas Neue', system-ui, sans-serif;
    font-size: 2.2rem;
    letter-spacing: 0.03em;
    color: var(--gold);
    line-height: 1.1;
  }

  .stat-label {
    font-size: 0.8rem;
    font-weight: 600;
    color: var(--text-muted);
    text-transform: uppercase;
    letter-spacing: 0.04em;
    margin-top: 4px;
  }

  .axiom-box {
    margin-top: 16px;
    padding: 14px 18px;
    border-radius: 12px;
    background: rgba(255, 85, 0, 0.09);
    border-left: 4px solid var(--ember);
    color: #ffd6b8;
    font-size: 0.92rem;
    line-height: 1.45;
  }

  details {
    margin-top: 14px;
    color: var(--text-muted);
    font-size: 0.82rem;
  }

  summary {
    cursor: pointer;
    font-weight: 600;
    user-select: none;
  }

  pre {
    margin-top: 8px;
    background: var(--bg-charcoal);
    border: 1px solid rgba(255, 140, 0, 0.2);
    padding: 12px;
    border-radius: 10px;
    overflow-x: auto;
    color: #ffb703;
    font-size: 0.8rem;
  }

  footer {
    margin-top: 28px;
    text-align: center;
    font-size: 0.8rem;
    color: var(--text-muted);
  }
</style>
</head>
<body>
  <main class="container">
    <header class="hero">
      <div class="badge-xgh">
        <span class="pulse-dot"></span>
        Deploy Sexta 17h59 &bull; Modo Brasa Ativo
      </div>
      <h1>CHURRAS XGH</h1>
      <p class="sub">
        Chega de app de padaria! Calculadora de churrasco raiz forjada nos
        <strong>22 Axiomas do Extreme Go Horse</strong>. Compilou? Acendeu a brasa!
      </p>
    </header>

    <section class="panel">
      <div class="inputs-grid">
        <div class="field">
          <label for="adults">🥩 Adultos Confirmados</label>
          <span class="field-hint">Galera que confirmou no grupo e vai pagar o rateio.</span>
          <input id="adults" type="number" value="10" min="1"/>
        </div>
        <div class="field">
          <label for="caloteiros">🥷 Caloteiros Estimados</label>
          <span class="field-hint">Nao pagam, chegam atrasados, mas comem picanha.</span>
          <input id="caloteiros" type="number" value="2" min="0"/>
        </div>
      </div>

      <button class="btn-brasa" onclick="calcular()">🔥 Acender a Brasa &amp; Calcular</button>

      <div class="results-grid" id="cards">
        <div class="stat-card">
          <div class="stat-icon">🥩</div>
          <div class="stat-value" id="v-meat">--</div>
          <div class="stat-label">Carne Total</div>
        </div>
        <div class="stat-card">
          <div class="stat-icon">🍺</div>
          <div class="stat-value" id="v-beer">--</div>
          <div class="stat-label">Breja Gelada</div>
        </div>
        <div class="stat-card">
          <div class="stat-icon">🔥</div>
          <div class="stat-value" id="v-charcoal">--</div>
          <div class="stat-label">Carvao na Brasa</div>
        </div>
        <div class="stat-card">
          <div class="stat-icon">👥</div>
          <div class="stat-value" id="v-people">--</div>
          <div class="stat-label">Bocas na Grelha</div>
        </div>
      </div>

      <div class="axiom-box" id="axiom-box">
        <strong>Axioma #5:</strong> Compilou? Commitou! Clique no botao acima para calcular o estrago de sexta 17h59.
      </div>

      <details>
        <summary>Ver JSON raiz da API (/api/calcular)</summary>
        <pre id="out">Aguardando brasa...</pre>
      </details>
    </section>

    <footer>
      ChurrasXGH &bull; Axioma #19: Testes sao para os fracos &bull; Sexta 17h59 Edition
    </footer>
  </main>

  <script>
    // XGH Axioma #1: pensou, nao e XGH. Fetch direto e render na brasa.
    async function calcular() {
      const a = document.getElementById('adults').value || 1;
      const c = document.getElementById('caloteiros').value || 0;
      const r = await fetch(`/api/calcular?adults=${a}&caloteiros=${c}`);
      const data = await r.json();

      document.getElementById('out').textContent = JSON.stringify(data, null, 2);
      document.getElementById('v-meat').textContent = data.meat_kg !== undefined ? `${data.meat_kg} kg` : '--';
      document.getElementById('v-beer').textContent = data.beer_liters !== undefined ? `${data.beer_liters} L` : '--';
      document.getElementById('v-charcoal').textContent = data.charcoal_kg !== undefined ? `${data.charcoal_kg} kg` : '--';
      document.getElementById('v-people').textContent = data.total_people !== undefined ? data.total_people : (Number(a) + Number(c));

      if (data.axiom || data.xgh_note || data.message) {
        document.getElementById('axiom-box').innerHTML = `<strong>🔥 Veredito XGH:</strong> ${data.axiom || data.xgh_note || data.message}`;
      }
    }
    window.addEventListener('DOMContentLoaded', calcular);
  </script>
</body>
</html>
"""
