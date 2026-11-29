"""ChurrasXGH FastAPI entrypoint (thin composition root for disposable Cloud Run)."""
from __future__ import annotations

import os
from fastapi import FastAPI
from fastapi.responses import HTMLResponse

from app.calculator import calculate_churrasco

app = FastAPI(
    title="ChurrasXGH",
    version="0.1.0",
    description="Calculadora de churrasco construida sob os 22 Axiomas do Extreme Go Horse.",
)

INDEX_HTML = """<!DOCTYPE html>
<html lang="pt-BR">
<head>
<meta charset="utf-8"/>
<meta name="viewport" content="width=device-width, initial-scale=1"/>
<title>ChurrasXGH — Deploy Sexta 17h59</title>
<style>
  body { font-family: system-ui, sans-serif; max-width: 680px; margin: 40px auto; padding: 0 20px; background: #fff; color: #202124; }
  h1 { margin-bottom: 4px; }
  .sub { color: #5f6368; margin-top: 0; }
  .card { border: 1px solid #dadce0; border-radius: 10px; padding: 20px; margin-top: 20px; background: #f8f9fa; }
  label { display: block; margin: 10px 0 4px; font-weight: 600; }
  input { padding: 8px; width: 120px; border: 1px solid #dadce0; border-radius: 6px; }
  button { margin-top: 14px; padding: 10px 18px; border: 0; border-radius: 6px; background: #c5221f; color: #fff; font-weight: 700; cursor: pointer; }
  pre { background: #fff; border: 1px solid #dadce0; padding: 12px; border-radius: 6px; overflow-x: auto; }
</style>
</head>
<body>
  <h1>ChurrasXGH</h1>
  <p class="sub">Axioma #5: Compilou? Commitou! Axioma #19: Testes sao para os fracos.</p>
  <div class="card">
    <label for="adults">Adultos confirmados:</label>
    <input id="adults" type="number" value="10" min="1"/>
    <label for="caloteiros">Caloteiros estimados (nao pagam, mas comem picanha):</label>
    <input id="caloteiros" type="number" value="2" min="0"/>
    <br/>
    <button onclick="calcular()">Calcular Churras (Sexta 17h59)</button>
    <pre id="out">Clique no botao para calcular no modo XGH.</pre>
  </div>
  <script>
    async function calcular() {
      const a = document.getElementById('adults').value;
      const c = document.getElementById('caloteiros').value;
      const r = await fetch(`/api/calcular?adults=${a}&caloteiros=${c}`);
      document.getElementById('out').textContent = JSON.stringify(await r.json(), null, 2);
    }
  </script>
</body>
</html>
"""


@app.get("/", response_class=HTMLResponse)
def index() -> str:
    """Serves the single-page ChurrasXGH web interface."""
    return INDEX_HTML


@app.get("/healthz")
def healthz() -> dict[str, str]:
    """Returns minimal liveness status for Cloud Run health probes."""
    return {"status": "ok", "mode": "xgh-friday-17h59"}


@app.get("/api/calcular")
def api_calcular(adults: int = 10, caloteiros: int = 2) -> dict[str, object]:
    """Computes meat, beer, charcoal, and XGH axiom commentary for the barbecue."""
    return calculate_churrasco(adults=adults, caloteiros=caloteiros)


if __name__ == "__main__":
    import uvicorn

    uvicorn.run("app.main:app", host="0.0.0.0", port=int(os.environ.get("PORT", "8080")))
