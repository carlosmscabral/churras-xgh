"""ChurrasXGH FastAPI entrypoint (thin composition root for disposable Cloud Run)."""
from __future__ import annotations

import os
from fastapi import FastAPI
from fastapi.responses import HTMLResponse, Response

from app.ana_maria import ANA_MARIA_HTML
from app.calculator import calculate_churrasco
from app.carvao import CARVAO_HTML
from app.favicon import FAVICON_ICO, FAVICON_SVG
from app.ui import INDEX_HTML

app = FastAPI(
    title="ChurrasXGH",
    version="0.1.0",
    description="Calculadora de churrasco construida sob os 22 Axiomas do Extreme Go Horse.",
)


@app.get("/", response_class=HTMLResponse)
def index() -> str:
    """Serves the single-page ChurrasXGH web interface."""
    return INDEX_HTML


@app.get("/carvao", response_class=HTMLResponse)
@app.get("/carvao.html", response_class=HTMLResponse)
def carvao() -> str:
    """Serves the dedicated ChurrasXGH charcoal & ember page."""
    return CARVAO_HTML


@app.get("/ana-maria", response_class=HTMLResponse)
@app.get("/ana-maria.html", response_class=HTMLResponse)
def ana_maria() -> str:
    """Serves the Ana Maria 'ready under the counter' live BBQ trick page."""
    return ANA_MARIA_HTML


@app.get("/favicon.svg")
def favicon_svg() -> Response:
    """Serves the ChurrasXGH SVG favicon (Axioma #1: sem 404 na aba)."""
    return Response(content=FAVICON_SVG, media_type="image/svg+xml")


@app.get("/favicon.ico")
def favicon_ico() -> Response:
    """Serves the ChurrasXGH ICO fallback favicon."""
    return Response(content=FAVICON_ICO, media_type="image/x-icon")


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
