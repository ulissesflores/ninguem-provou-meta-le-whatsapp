"""O manifest junta fonte, custodia e captura no Internet Archive sem buraco silencioso."""

import verificar


def test_schema():
    """Toda linha do manifest tem os campos do contrato."""
    linhas = verificar.carregar_manifest()
    assert len(linhas) >= 300
    for x in linhas:
        for campo in ("url", "canal", "wayback_status", "orfa"):
            assert campo in x, f"campo ausente: {campo}"


def test_sem_cdx_pendente():
    """Nenhuma fonte foi publicada com o probe do Wayback por terminar."""
    pendentes = [
        x["url"] for x in verificar.carregar_manifest() if x["wayback_status"] == "cdx-pendente"
    ]
    assert pendentes == [], f"{len(pendentes)} fontes sem probe do Wayback"


def test_orfas_sao_declaradas():
    """Fonte sem captura E sem arquivo local existe, mas nunca em silencio."""
    linhas = verificar.carregar_manifest()
    orfas = [x for x in linhas if x["orfa"]]
    for x in orfas:
        assert x["wayback_status"] in ("sem-captura", "fonte-ja-e-wayback") or x[
            "wayback_status"
        ].startswith("erro"), x
    assert len(orfas) < len(linhas), "todas as fontes orfas seria um erro de build"
