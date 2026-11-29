"""ChurrasXGH Favicon — Brasa, Fogo & Espeto direto na aba do navegador."""
from __future__ import annotations

import struct
import zlib

# XGH Axioma #1: favicon na brasa gerado em 30s antes da picanha esfriar.
FAVICON_SVG = """<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 64 64">
  <defs>
    <linearGradient id="ember" x1="0%" y1="100%" x2="100%" y2="0%">
      <stop offset="0%" stop-color="#ff5500"/>
      <stop offset="55%" stop-color="#ff8c00"/>
      <stop offset="100%" stop-color="#ffb703"/>
    </linearGradient>
    <linearGradient id="meat" x1="0%" y1="0%" x2="100%" y2="100%">
      <stop offset="0%" stop-color="#e63946"/>
      <stop offset="100%" stop-color="#9e1b24"/>
    </linearGradient>
  </defs>
  <rect width="64" height="64" rx="14" fill="#0d0907" stroke="#ff5500" stroke-width="3"/>
  <!-- Brasa no fundo -->
  <ellipse cx="32" cy="52" rx="20" ry="5" fill="#ff5500" opacity="0.45"/>
  <!-- Chama XGH -->
  <path d="M32 10 C38 18 46 24 44 35 C43 43 38 48 32 48 C26 48 21 43 20 35 C18 25 26 20 28 14 C30 18 31 19 32 10 Z" fill="url(#ember)"/>
  <path d="M32 22 C35 27 39 31 38 38 C37 43 35 45 32 45 C29 45 27 43 26 38 C25 32 29 28 32 22 Z" fill="#ffb703"/>
  <!-- Espeto com picanha na diagonal -->
  <line x1="12" y1="50" x2="52" y2="14" stroke="#f8f1eb" stroke-width="3" stroke-linecap="round"/>
  <rect x="24" y="27" width="16" height="10" rx="4" transform="rotate(-42 32 32)" fill="url(#meat)" stroke="#f8f1eb" stroke-width="1.5"/>
</svg>
"""


def _build_ember_ico() -> bytes:
    """Gera um ICO 16x16 valido em memoria sem depender de Pillow (XGH Axioma #19)."""
    w, h = 16, 16
    rows = []
    for y in range(h):
        row = bytearray([0])  # filter type 0
        for x in range(w):
            # Fundo carvao #0d0907, borda #ff5500, centro brasa #ffb703
            if x in (0, w - 1) or y in (0, h - 1):
                row.extend((255, 85, 0, 255))
            elif 5 <= x <= 10 and 4 <= y <= 11:
                row.extend((255, 183, 3, 255))
            elif 4 <= x <= 11 and 3 <= y <= 12:
                row.extend((255, 85, 0, 255))
            else:
                row.extend((13, 9, 7, 255))
        rows.append(bytes(row))

    raw = b"".join(rows)

    def _chunk(tag: bytes, data: bytes) -> bytes:
        return struct.pack(">I", len(data)) + tag + data + struct.pack(">I", zlib.crc32(tag + data) & 0xFFFFFFFF)

    ihdr = struct.pack(">IIBBBBB", w, h, 8, 6, 0, 0, 0)
    png = b"\x89PNG\r\n\x1a\n" + _chunk(b"IHDR", ihdr) + _chunk(b"IDAT", zlib.compress(raw)) + _chunk(b"IEND", b"")
    # ICO header (6 bytes) + 1 directory entry (16 bytes) + PNG payload
    header = struct.pack("<HHH", 0, 1, 1)
    entry = struct.pack("<BBBBHHII", w, h, 0, 0, 1, 32, len(png), 22)
    return header + entry + png


FAVICON_ICO: bytes = _build_ember_ico()
