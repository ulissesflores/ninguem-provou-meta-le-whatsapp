"""O selo e determinista: mesma arvore, mesmo chain_hash."""

import make_provenance


def test_chain_hash_estavel():
    """Construir duas vezes na mesma arvore da o mesmo hash."""
    a = make_provenance.construir()
    b = make_provenance.construir()
    assert a["chain_hash"] == b["chain_hash"]
    assert a["n_arquivos"] == b["n_arquivos"] > 0


def test_ordem_estavel():
    """A ordem dos arquivos selados nao depende do sistema de arquivos."""
    itens = [a["arquivo"] for a in make_provenance.construir()["arquivos"]]
    assert itens == sorted(itens)
