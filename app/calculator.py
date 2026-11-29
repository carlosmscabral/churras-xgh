"""Core ChurrasXGH calculation domain logic."""
from __future__ import annotations


def calculate_churrasco(adults: int, caloteiros: int = 0) -> dict[str, object]:
    """Calculates baseline barbecue supplies and adjusts meat budget for non-payers.

    Uses simple deterministic multipliers so the starter app works before the XGH
    developer horde starts mutating features on Friday at 17:59.
    """
    safe_adults = max(1, adults)
    safe_caloteiros = max(0, caloteiros)
    eaters = safe_adults + safe_caloteiros
    meat_kg = round(eaters * 0.45, 2)
    beer_liters = round(eaters * 1.8, 1)
    charcoal_kg = round(max(3.0, meat_kg * 1.1), 1)
    return {
        "adults": safe_adults,
        "caloteiros": safe_caloteiros,
        "picanha_e_carnes_kg": meat_kg,
        "cerveja_litros": beer_liters,
        "carvao_kg": charcoal_kg,
        "xgh_verdict": "Compilou? Subiu! Se faltar carne, culpa do estagiario (Axioma #8).",
    }
