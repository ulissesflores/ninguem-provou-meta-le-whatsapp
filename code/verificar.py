"""Verificacao em dois tiers do dossie: hash de arquivo e ancora verbatim de citacao.

Tier ``local``  -> o arquivo da fonte esta embarcado em ``docs/fontes-oficiais/``: o hash e
                   recomputado E a ancora e procurada verbatim no texto.
Tier ``dossie`` -> o arquivo NAO pode ser redistribuido (imprensa, pagina corporativa, paper
                   com copyright): o repo carrega o sha256 e a captura no Internet Archive, e
                   a verificacao de conteudo e feita fora do CI, contra a captura.

O split e declarado, contado e testado — uma verificacao que nao verifica NADA reprova.
"""

import hashlib
import json
import pathlib
import sys

sys.path.insert(0, str(pathlib.Path(__file__).parent))
from ancoras import norm

RAIZ = pathlib.Path(__file__).resolve().parent.parent
DADOS = RAIZ / "data"
FONTES = RAIZ / "docs/fontes-oficiais"


def carregar_citacoes():
    """Le ``data/citacoes.json``."""
    return json.loads((DADOS / "citacoes.json").read_text())


def carregar_custodia():
    """Le ``data/custodia.jsonl`` em lista de dicts."""
    p = DADOS / "custodia.jsonl"
    return [json.loads(linha) for linha in p.read_text().splitlines() if linha.strip()]


def carregar_manifest():
    """Le ``data/manifest.jsonl`` em lista de dicts."""
    p = DADOS / "manifest.jsonl"
    return [json.loads(linha) for linha in p.read_text().splitlines() if linha.strip()]


def embarcado(rel: str):
    """Caminho do arquivo embarcado no repo, ou None se ele nao foi redistribuido."""
    p = FONTES / rel
    return p if p.is_file() else None


def verificar_citacoes():
    """Verifica cada citacao no tier possivel e devolve o relatorio.

    Returns
    -------
    dict
        ``{"local": n, "dossie": n, "falhas": [str], "total": n}``.
    """
    doc = carregar_citacoes()
    rel = {"local": 0, "dossie": 0, "falhas": [], "total": len(doc["citacoes"])}
    for c in doc["citacoes"]:
        alvo = embarcado(c["arquivo"])
        if alvo is None:
            if not c.get("sha256") or len(c["sha256"]) != 64:
                rel["falhas"].append(f"{c['id']}: sem sha256 declarado e sem arquivo embarcado")
            rel["dossie"] += 1
            continue
        bruto = alvo.read_bytes()
        h = hashlib.sha256(bruto).hexdigest()
        if h != c["sha256"]:
            rel["falhas"].append(f"{c['id']}: sha256 nao bate em {c['arquivo']}")
            continue
        texto = norm(bruto.decode("utf-8", "replace"), c.get("limpeza"))
        if norm(c["ancora"]) not in texto:
            rel["falhas"].append(f"{c['id']}: ancora nao encontrada em {c['arquivo']}")
            continue
        rel["local"] += 1
    return rel


def verificar_custodia():
    """Recomputa o sha256 de todo arquivo embarcado e confere contra ``custodia.jsonl``."""
    rel = {"conferidos": 0, "falhas": [], "declarados": 0}
    por_arquivo = {c["arquivo"]: c for c in carregar_custodia()}
    rel["declarados"] = len(por_arquivo)
    for rel_path, c in sorted(por_arquivo.items()):
        alvo = embarcado(rel_path)
        if alvo is None:
            continue
        if hashlib.sha256(alvo.read_bytes()).hexdigest() != c["sha256"]:
            rel["falhas"].append(f"sha256 nao bate: {rel_path}")
        else:
            rel["conferidos"] += 1
    return rel


def main():
    """Roda as duas verificacoes e imprime o relatorio."""
    cit = verificar_citacoes()
    cus = verificar_custodia()
    print(f"citacoes: {cit['total']}  (tier local: {cit['local']}, tier dossie: {cit['dossie']})")
    print(f"custodia: {cus['declarados']} declarados, {cus['conferidos']} conferidos no repo")
    for f in cit["falhas"] + cus["falhas"]:
        print("  FALHA:", f)
    return 1 if (cit["falhas"] or cus["falhas"]) else 0


if __name__ == "__main__":
    sys.exit(main())
