"""Pistas de fuentes: el guionista de humor recibe frases reales de la página para copiar los datos tal cual (no necesita el motor)."""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "bots"))
def test_pistas_de_fuentes_dan_frases_reales_para_copiar(monkeypatch):
    import guionista_humor as gh
    pagina = ("Shoplifting (also known as retail theft) is the theft of goods from a retail establishment during business hours. "
              "Self-checkouts are machines that provide a mechanism for customers to process their own purchases from a retailer.")
    monkeypatch.setattr(gh, "_pagina", lambda url: pagina if "ok" in url else "")
    ep = {"sources": [{"id": "a", "url": "https://ok"}, {"id": "b", "url": "https://roto"}],
          "claims": [{"id": "c1", "text": "Shoplifting is the theft of goods from a retail establishment.", "source_ids": ["a"]},
                     {"id": "c2", "text": "x", "source_ids": ["b"]},
                     {"id": "c3", "text": "Self-checkouts are machines", "source_ids": ["a"]}]}
    p = gh.pistas_fuentes(ep)
    assert len(p) == 2
    assert "c1" in p[0] and "retail theft" in p[0]
    assert "c2" in p[1] and "NO ABRE" in p[1]
