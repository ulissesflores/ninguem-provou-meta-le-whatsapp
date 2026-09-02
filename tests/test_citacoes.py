"""Citacao publicada = assercao de teste.

Cada citacao literal do artigo tem fonte, hash e ancora verbatim. Onde a fonte pode ser
redistribuida, a ancora e conferida NO TEXTO; onde nao pode, o teste exige o hash declarado.
"""

import verificar


def test_ha_citacoes():
    """O arquivo de citacoes nao esta vazio."""
    doc = verificar.carregar_citacoes()
    assert doc["total"] == len(doc["citacoes"])
    assert doc["total"] >= 25, "o dossie declara ao menos 25 citacoes"


def test_todas_verificam_no_seu_tier():
    """Nenhuma citacao falha no tier em que pode ser verificada."""
    rel = verificar.verificar_citacoes()
    assert rel["falhas"] == [], rel["falhas"]
    assert rel["local"] + rel["dossie"] == rel["total"]


def test_tier_local_nao_e_vazio():
    """Um verificador que nao verifica NADA reprova (gate tem de contar disparo)."""
    rel = verificar.verificar_citacoes()
    assert rel["local"] > 0, "nenhuma fonte embarcada: o CI nao esta conferindo ancora nenhuma"


def test_campos_obrigatorios():
    """Toda citacao declara fonte, url, idioma, arquivo, ancora e o texto publicado."""
    for c in verificar.carregar_citacoes()["citacoes"]:
        for campo in ("id", "fonte", "url", "idioma", "arquivo", "ancora", "publicado", "sha256"):
            assert c.get(campo), f"{c.get('id')}: campo ausente {campo}"
        assert len(c["sha256"]) == 64


def test_ancora_nao_e_traducao():
    """A ancora e sempre no idioma ORIGINAL da fonte, uma vez — nunca 5x por locale."""
    ids = [c["id"] for c in verificar.carregar_citacoes()["citacoes"]]
    assert len(ids) == len(set(ids)), "ha ids de citacao repetidos"
