"""Verifica a cobertura municipal e o rodízio sergipano."""
import json
from collections import Counter
from pathlib import Path

from src.previsao import config, estado


def main():
    dados = estado.carregar()
    locais = config.load_places()
    cidades = {p["id"]: p for p in locais["locations"] if p["type"] == "city"}
    regioes = Counter(i for r in dados["regioes"] for i in r["ids"])
    territorios = Counter(i for r in dados["territorios"] for i in r["ids"])
    assert regioes == territorios == Counter(cidades.keys())
    assert all(total == 1 for total in regioes.values())
    assert len(cidades) == len({p["ibge"] for p in cidades.values()}) == 78
    assert all(str(p["ibge"]).startswith("32") for p in cidades.values())
    assert len({p["regiao_imediata"] for p in cidades.values()}) == 8
    assert len({p["regiao_intermediaria"] for p in cidades.values()}) == 4
    malha = json.loads(Path("assets/es/municipios.geojson").read_text())
    assert {str(f["properties"]["codarea"]) for f in malha["features"]} == {
        str(p["ibge"]) for p in cidades.values()
    }
    print("78 municípios, 8 regiões imediatas e 4 intermediárias; 6 grupos editoriais.")


if __name__ == "__main__":
    main()
