"""O hash de todo arquivo embarcado bate com o inventario de custodia."""

import verificar


def test_hashes_batem():
    """Recomputar o sha256 de cada arquivo embarcado reproduz o valor declarado."""
    rel = verificar.verificar_custodia()
    assert rel["falhas"] == [], rel["falhas"]


def test_custodia_declarada_nao_e_vazia():
    """O inventario cobre o dossie inteiro, nao so o que coube no repo."""
    rel = verificar.verificar_custodia()
    assert rel["declarados"] >= 500, "o inventario deveria cobrir todo o dossie"
    assert rel["conferidos"] > 0, "nenhum arquivo embarcado: nada foi conferido por hash"


def test_toda_fonte_de_citacao_esta_na_custodia():
    """Nenhuma citacao aponta para arquivo fora do inventario."""
    inventario = {c["arquivo"] for c in verificar.carregar_custodia()}
    for c in verificar.carregar_citacoes()["citacoes"]:
        assert c["arquivo"] in inventario, f"{c['id']}: {c['arquivo']} fora da custodia"
