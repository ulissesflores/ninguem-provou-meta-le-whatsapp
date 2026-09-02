"""Sela o dossie num unico ``chain_hash`` SHA-256 e verifica o selo commitado.

Entram na cadeia, em ordem estavel: o codigo, os testes, os dados declarados
(``data/*.json*``) e todo arquivo de fonte embarcado em ``docs/fontes-oficiais/``. NAO entram
figuras, lockfile nem plataforma — o selo tem de sobreviver a troca de maquina.

Uso: ``python code/make_provenance.py`` para construir; ``--verify`` para recomputar e comparar.
"""

import hashlib
import json
import pathlib
import sys

RAIZ = pathlib.Path(__file__).resolve().parent.parent
SAIDA = RAIZ / "output/provenance.json"
CADEIA = RAIZ / "output/hash-chain.md"

SELADOS = ["code/*.py", "tests/*.py", "data/*.json", "data/*.jsonl", "docs/fontes-oficiais/**/*"]
INFORMATIVO = ["output/figures/*", "requirements.lock", "README.md"]


def arquivos():
    """Arquivos selados, em ordem estavel de caminho relativo."""
    vistos = {}
    for padrao in SELADOS:
        for p in sorted(RAIZ.glob(padrao)):
            if p.is_file():
                vistos[p.relative_to(RAIZ).as_posix()] = p
    return sorted(vistos.items())


def construir():
    """Calcula o chain_hash e a lista de hashes por arquivo."""
    itens, cadeia = [], hashlib.sha256()
    for rel, p in arquivos():
        h = hashlib.sha256(p.read_bytes()).hexdigest()
        itens.append({"arquivo": rel, "sha256": h, "bytes": p.stat().st_size})
        cadeia.update(f"{rel}:{h}\n".encode())
    return {"chain_hash": cadeia.hexdigest(), "n_arquivos": len(itens), "arquivos": itens}


def main():
    """Constroi ou verifica o selo."""
    novo = construir()
    if "--verify" in sys.argv:
        if not SAIDA.exists():
            print("FALHA: output/provenance.json nao existe")
            return 1
        antigo = json.loads(SAIDA.read_text())
        if antigo["chain_hash"] != novo["chain_hash"]:
            print(
                f"FALHA: chain_hash divergente\n  commitado: {antigo['chain_hash']}"
                f"\n  recomputado: {novo['chain_hash']}"
            )
            antes = {a["arquivo"]: a["sha256"] for a in antigo["arquivos"]}
            agora = {a["arquivo"]: a["sha256"] for a in novo["arquivos"]}
            for k in sorted(set(antes) | set(agora)):
                if antes.get(k) != agora.get(k):
                    print(f"    difere: {k}")
            return 1
        print(f"provenance verified: {novo['chain_hash']} ({novo['n_arquivos']} arquivos)")
        return 0
    SAIDA.parent.mkdir(parents=True, exist_ok=True)
    SAIDA.write_text(json.dumps(novo, ensure_ascii=False, indent=2) + "\n")
    linhas = [
        "# Hash chain",
        "",
        f"`chain_hash` = `{novo['chain_hash']}`",
        f"({novo['n_arquivos']} arquivos selados)",
        "",
        "| Arquivo | sha256 | bytes |",
        "|---|---|---|",
    ]
    linhas += [f"| `{a['arquivo']}` | `{a['sha256']}` | {a['bytes']} |" for a in novo["arquivos"]]
    linhas += ["", "## Informational (NOT hashed)", ""]
    linhas += [f"- `{p}`" for p in INFORMATIVO]
    CADEIA.write_text("\n".join(linhas) + "\n")
    print(f"chain_hash: {novo['chain_hash']} ({novo['n_arquivos']} arquivos)")
    return 0


if __name__ == "__main__":
    sys.exit(main())
