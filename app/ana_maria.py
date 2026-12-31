"""ChurrasXGH — Truque da Ana Maria: 'Já Deixei Pronto Embaixo da Bancada'."""
from __future__ import annotations

ANA_MARIA_HTML = """<!DOCTYPE html>
<html lang="pt-BR">
<head>
<meta charset="utf-8"/>
<meta name="viewport" content="width=device-width, initial-scale=1"/>
<title>Truque da Ana Maria — ChurrasXGH</title>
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
    margin: 0; min-height: 100vh;
    font-family: 'Inter', system-ui, -apple-system, sans-serif;
    background:
      radial-gradient(circle at 50% -10%, rgba(255, 85, 0, 0.25), transparent 55%),
      radial-gradient(circle at 85% 90%, rgba(230, 57, 70, 0.14), transparent 45%),
      var(--bg-charcoal);
    color: var(--text-main);
    display: flex; flex-direction: column; align-items: center;
    padding: 28px 16px 60px;
  }
  .container { width: 100%; max-width: 860px; }
  .hero {
    text-align: center; padding: 30px 24px 24px; border-radius: 20px;
    background: linear-gradient(145deg, rgba(38, 22, 14, 0.95), rgba(18, 11, 8, 0.98));
    border: 1px solid var(--border-ember);
    box-shadow: 0 20px 50px rgba(0, 0, 0, 0.65), 0 0 40px rgba(255, 85, 0, 0.12);
  }
  .badge {
    display: inline-flex; align-items: center; gap: 8px; padding: 6px 14px;
    border-radius: 999px; background: rgba(255, 85, 0, 0.16);
    border: 1px solid rgba(255, 140, 0, 0.45); color: var(--gold);
    font-size: 0.78rem; font-weight: 800; letter-spacing: 0.08em; text-transform: uppercase;
    margin-bottom: 12px;
  }
  h1 {
    font-family: 'Bebas Neue', system-ui, sans-serif;
    font-size: clamp(2.4rem, 6vw, 3.8rem); letter-spacing: 0.04em; margin: 0; line-height: 1;
    background: linear-gradient(180deg, #fff5eb 20%, #ffb703 65%, #ff5500 100%);
    -webkit-background-clip: text; -webkit-text-fill-color: transparent;
  }
  .sub { color: var(--text-muted); margin: 10px auto 0; max-width: 600px; font-size: 0.94rem; line-height: 1.5; }
  .nav-row { margin-top: 14px; display: flex; justify-content: center; gap: 10px; flex-wrap: wrap; }
  .nav-link {
    display: inline-flex; align-items: center; gap: 6px; padding: 8px 14px; border-radius: 10px;
    background: rgba(255, 85, 0, 0.16); border: 1px solid rgba(255, 140, 0, 0.45);
    color: var(--gold); text-decoration: none; font-weight: 700; font-size: 0.88rem;
  }
  .panel {
    margin-top: 20px; padding: 22px; border-radius: 18px;
    background: var(--bg-grill); border: 1px solid var(--border-ember);
    box-shadow: 0 14px 35px rgba(0, 0, 0, 0.45);
  }
  .presets { display: flex; flex-wrap: wrap; gap: 8px; margin-bottom: 16px; }
  .preset-btn {
    background: var(--bg-card); color: var(--text-main);
    border: 1px solid var(--border-ember); border-radius: 10px;
    padding: 10px 14px; font-weight: 600; font-size: 13px; cursor: pointer;
  }
  .preset-btn.active { background: rgba(255, 85, 0, 0.22); border-color: var(--ember); color: #fff; }
  .stage-grid { display: grid; grid-template-columns: repeat(auto-fit, minmax(260px, 1fr)); gap: 16px; }
  .card {
    background: var(--bg-card); border: 1px solid var(--border-ember);
    border-radius: 14px; padding: 16px;
  }
  .card-title { font-weight: 800; font-size: 0.88rem; color: var(--gold); text-transform: uppercase; margin: 0 0 10px; }
  .ing-list { margin: 0; padding-left: 18px; color: var(--text-muted); font-size: 0.88rem; line-height: 1.6; }
  .timer-box { font-family: 'Bebas Neue', system-ui, sans-serif; font-size: 2.3rem; color: var(--ember); letter-spacing: 0.04em; }
  .bar-wrap { width: 100%; height: 14px; background: #0d0907; border-radius: 999px; overflow: hidden; border: 1px solid var(--border-ember); margin: 10px 0; }
  .bar-fill { height: 100%; width: 12%; background: linear-gradient(90deg, var(--meat), var(--ember), var(--gold)); transition: width 0.4s ease; }
  .status-line { font-size: 0.84rem; color: var(--text-muted); min-height: 20px; }
  .btn-magic {
    width: 100%; margin-top: 16px; padding: 16px 20px; border: 0; border-radius: 12px;
    background: linear-gradient(135deg, #ff0080 0%, var(--ember) 55%, var(--gold) 100%);
    color: #fff; font-size: 1.05rem; font-weight: 800; letter-spacing: 0.04em; text-transform: uppercase;
    cursor: pointer; box-shadow: 0 10px 28px rgba(255, 0, 128, 0.35);
    transition: transform 0.15s ease, filter 0.15s ease;
  }
  .btn-magic:hover { transform: translateY(-2px); filter: brightness(1.08); }
  .sub-actions { display: flex; flex-wrap: wrap; gap: 10px; margin-top: 12px; }
  .btn-sub {
    flex: 1; min-width: 160px; padding: 11px 14px; border-radius: 10px;
    border: 1px solid var(--border-ember); background: var(--bg-card);
    color: var(--text-main); font-weight: 700; font-size: 0.86rem; cursor: pointer;
  }
  .btn-sub:hover { border-color: var(--gold); color: var(--gold); }
  .reveal-box {
    display: none; margin-top: 16px; padding: 18px; border-radius: 14px;
    background: linear-gradient(135deg, rgba(0, 230, 118, 0.14), rgba(255, 183, 3, 0.14));
    border: 1px solid rgba(0, 230, 118, 0.5);
  }
  .reveal-box.show { display: block; animation: popIn 0.3s ease; }
  @keyframes popIn { from { opacity: 0; transform: scale(0.97); } to { opacity: 1; transform: scale(1); } }
  .stats-row { display: flex; flex-wrap: wrap; gap: 12px; margin-top: 14px; }
  .stat-pill {
    flex: 1; min-width: 180px; padding: 12px 14px; border-radius: 12px;
    background: var(--bg-card); border: 1px solid var(--border-ember);
  }
  .stat-lbl { font-size: 0.76rem; color: var(--text-muted); text-transform: uppercase; font-weight: 700; }
  .stat-num { font-family: 'Bebas Neue', system-ui, sans-serif; font-size: 1.9rem; color: var(--gold); }
  .feed { margin-top: 14px; display: flex; flex-direction: column; gap: 8px; }
  .feed-item {
    padding: 10px 14px; border-radius: 10px; background: rgba(255, 255, 255, 0.03);
    border-left: 3px solid var(--ember); font-size: 0.88rem; color: var(--text-main);
  }
</style>
</head>
<body>
  <div class="container">
    <header class="hero">
      <div class="badge">📺 AO VIVO &bull; ESTÚDIO XGH DA MANHÃ</div>
      <h1>TRUQUE DA ANA MARIA ✨</h1>
      <p class="sub">
        Churrasco impossível ao vivo? Sem problema! Deixa queimando na bancada e
        puxa o prato perfeito que já estava pronto embaixo desde ontem.
      </p>
      <div class="nav-row">
        <a class="nav-link" href="/">← Voltar pra Calculadora</a>
        <a class="nav-link" href="/carvao">🪨 Central do Carvão</a>
      </div>
    </header>

    <section class="panel">
      <div class="presets" id="recipeButtons">
        <button class="preset-btn active" onclick="selectRecipe(0, this)">🥩 Picanha 4h</button>
        <button class="preset-btn" onclick="selectRecipe(1, this)">🍖 Costela 12h</button>
        <button class="preset-btn" onclick="selectRecipe(2, this)">🍗 Cupim 8h</button>
        <button class="preset-btn" onclick="selectRecipe(3, this)">🔥 Sexta 17h59 (∞h)</button>
      </div>

      <div class="stage-grid">
        <div class="card">
          <h3 class="card-title" id="recipeTitle">🥩 Picanha na Brasa em 4 Horas</h3>
          <ul class="ing-list" id="ingList"></ul>
        </div>

        <div class="card">
          <h3 class="card-title">⏱️ Cronômetro Fake Ao Vivo</h3>
          <div class="timer-box" id="fakeTimer">03:59:58</div>
          <div class="bar-wrap"><div class="bar-fill" id="fakeBar"></div></div>
          <div class="status-line" id="fakeStatus">Aguardando a brasa pegar no estúdio...</div>
        </div>
      </div>

      <button class="btn-magic" onclick="pullFromUnderBench()">
        ✨ Puxar de Embaixo da Bancada (Já Tá Pronto!)
      </button>

      <div class="sub-actions">
        <button class="btn-sub" onclick="passUnderTable()">🤫 Passar por baixo da mesa</button>
        <button class="btn-sub" onclick="sendToDogs()">🐶 Manda pros cachorros!</button>
        <button class="btn-sub" onclick="releaseLouro()">🦜 Solta o Louro!</button>
      </div>

      <div class="reveal-box" id="revealBox">
        <strong style="color:var(--green);font-size:1.05rem;">✨ A MÁGICA DA TV! JÁ DEIXEI UM PRONTINHO AQUI EMBAIXO!</strong>
        <p id="revealText" style="margin:8px 0 0;color:var(--text-main);font-size:0.92rem;"></p>
      </div>

      <div class="stats-row">
        <div class="stat-pill">
          <div class="stat-lbl">👀 Espectadores Enganados</div>
          <div class="stat-num" id="fooledCount">0</div>
        </div>
        <div class="stat-pill">
          <div class="stat-lbl">🐶 Pratos pros Cachorros</div>
          <div class="stat-num" id="dogsCount">0</div>
        </div>
      </div>

      <div class="feed" id="audienceFeed">
        <div class="feed-item">📺 <strong>Diretor no ponto:</strong> "Segura mais 10 segundos que a carne ainda tá crua!"</div>
      </div>
    </section>
  </div>

<script>
  const RECIPES = [
    {
      title: "🥩 Picanha na Brasa em 4 Horas",
      timer: "03:59:58",
      ingredients: [
        "2 kg de Picanha A5 do Multiverso",
        "3 pitadas de sal grosso abençoado pelo Louro",
        "1 copo de água de chuca de churrasqueira",
        "Zero paciência pra esperar 4 horas ao vivo"
      ],
      doneText: "Picanha selada, suculenta e no ponto perfeito — assada ontem às 22h e mantida no micro-ondas do camarim!"
    },
    {
      title: "🍖 Costela no Bafo de 12 Horas",
      timer: "11:59:59",
      ingredients: [
        "5 kg de Costela Janela Blindada",
        "2 rolos de papel alumínio industrial",
        "1 L de lágrima de dev que deu force push na main",
        "Fé no Axioma #5 (Compilou? Commitou!)"
      ],
      doneText: "Costela desmanchando no osso em 0.3 segundos! O bafo era só gelo seco embaixo da pia."
    },
    {
      title: "🍗 Cupim Recheado com Queijo Coalho em 8 Horas",
      timer: "07:59:57",
      ingredients: [
        "3 kg de Cupim Teimoso",
        "12 espetos de queijo coalho derretido",
        "1 maçarico emprestado da produção",
        "Música de suspense da Globo no fundo"
      ],
      doneText: "Cupim douradinho e queijo esticando na câmera! Tava guardado no isopor desde terça-feira."
    },
    {
      title: "🔥 Churrasco de Sexta 17h59 (Tempo Infinito)",
      timer: "99:59:59",
      ingredients: [
        "Tudo que sobrou na geladeira da firma",
        "Carvão úmido da chuva de ontem",
        "1 PR aberto sem review às 17h58",
        "Coragem pura de deploy em produção"
      ],
      doneText: "Deploy de churrasco concluído com sucesso! Ninguém viu o incêndio atrás da cortina."
    }
  ];

  const LOURO_QUOTES = [
    "🦜 Louro: 'Aham, sei... essa picanha tava aí embaixo desde ontem!'",
    "🦜 Louro: 'Corta pro comercial que o carvão apagou!'",
    "🦜 Louro: 'Compilou? Commitou! Queimou? Puxa o reserva!'",
    "🦜 Louro: 'Manda pros cachorros que essa aí virou carvão!'",
    "🦜 Louro: 'Sexta 17h59 ninguém testa, só serve na bancada!'"
  ];

  const AUDIENCE_REACTIONS = [
    "👏 Plateia aplaude de pé sem entender nada!",
    "😱 Tia Neide: 'Nossa, meu Deus, ficou pronto em dois segundos!'",
    "📺 Diretor no ponto: 'GENIAL! Ninguém percebeu o corte de câmera!'",
    "🤯 Estagiário: 'Como assim já tá pronto se o fogo nem acendeu?!'"
  ];

  let currentIdx = 0;
  let progress = 18;
  let fooled = 0;
  let dogs = 0;

  function addFeed(msg) {
    const feed = document.getElementById("audienceFeed");
    const div = document.createElement("div");
    div.className = "feed-item";
    div.textContent = msg;
    feed.prepend(div);
    while (feed.children.length > 6) feed.removeChild(feed.lastChild);
  }

  function selectRecipe(idx, btn) {
    currentIdx = idx;
    progress = 18;
    document.querySelectorAll(".preset-btn").forEach(b => b.classList.remove("active"));
    if (btn) btn.classList.add("active");
    const r = RECIPES[idx];
    document.getElementById("recipeTitle").textContent = r.title;
    document.getElementById("fakeTimer").textContent = r.timer;
    document.getElementById("fakeBar").style.width = "18%";
    document.getElementById("fakeStatus").textContent = "Aguardando a brasa pegar no estúdio...";
    document.getElementById("revealBox").classList.remove("show");
    const ul = document.getElementById("ingList");
    ul.innerHTML = r.ingredients.map(i => `<li>${i}</li>`).join("");
  }

  function pullFromUnderBench() {
    const r = RECIPES[currentIdx];
    fooled += 1500 + Math.floor(Math.random() * 3500);
    document.getElementById("fooledCount").textContent = fooled.toLocaleString("pt-BR");
    document.getElementById("fakeBar").style.width = "100%";
    document.getElementById("fakeStatus").textContent = "✨ Troca mágica concluída! Ninguém viu nada!";
    document.getElementById("revealText").textContent = r.doneText;
    document.getElementById("revealBox").classList.add("show");
    addFeed(AUDIENCE_REACTIONS[Math.floor(Math.random() * AUDIENCE_REACTIONS.length)]);
  }

  function passUnderTable() {
    document.getElementById("revealBox").classList.remove("show");
    document.getElementById("fakeStatus").textContent = "🤫 Prato suspeito escondido embaixo da mesa!";
    addFeed("🤫 Produção passou a travessa queimada por baixo da mesa sem o câmera pegar.");
  }

  function sendToDogs() {
    dogs += 1;
    document.getElementById("dogsCount").textContent = dogs;
    addFeed("🐶 Au au! Os cachorros do estúdio agradeceram o churrasco XGH!");
  }

  function releaseLouro() {
    addFeed(LOURO_QUOTES[Math.floor(Math.random() * LOURO_QUOTES.length)]);
  }

  setInterval(() => {
    if (progress < 99) {
      progress = Math.min(99.4, progress + (progress < 85 ? 7 : 0.4));
      document.getElementById("fakeBar").style.width = progress + "%";
      if (progress > 95) {
        document.getElementById("fakeStatus").textContent = "⚠️ Travou em 99.4%... o carvão tá úmido! Puxa de embaixo da bancada!";
      }
    }
  }, 1200);

  selectRecipe(0, document.querySelector(".preset-btn"));
</script>
</body>
</html>
"""
