# SPDX-License-Identifier: Apache-2.0
# Copyright 2026 Carlos Ulisses Flores (Codex Hash Ltda.)
"""Draw the README banner, finding cards and a bar chart from a spec, in five languages.

Purpose
-------
Draws every picture of the README from the dossier's own data files (``data/citacoes.json``,
``data/custodia.jsonl``, ``data/manifest.jsonl``, ``output/provenance.json``); no number is typed by
hand. Claim map ("no picture without a claim"): the banner and card 1, how many of the 25 quotations
the code matches verbatim to an embedded source and how many are held by sha256 only; card 2 and the
chart, what the dossier inventories against what it embeds and re-hashes; card 3, how many manifest
rows record an Internet Archive capture; card 4, how many quotations carry a recorded divergence from
their first published wording. The chart mixes units on purpose (files, rows, quotations): every bar
says which. The lockup of the Codex Hash Research Laboratory is a mark, not a figure.

Inputs
------
``SPEC`` (see ``KIT.md``): per-language texts, a ``facts()`` callable, four cards, one chart.

Outputs
-------
``banner-<lang>-<theme>.svg``, ``cards-<lang>-<theme>.svg``, ``chart-<lang>-<theme>.svg`` for the
languages en, pt-BR, es, it, he and the themes light, dark.

How to run
----------
``python3 assets/brand/make_brand.py`` from the repository root (standard library only).

Status
------
Presentation of results already registered; nothing here is an analysis.

Author
------
Carlos Ulisses Flores, ORCID 0000-0002-6034-7765. https://github.com/ulissesflores/ninguem-provou-meta-le-whatsapp
"""

# ruff: noqa: E501

from __future__ import annotations

from html import escape
from pathlib import Path

FONT = "-apple-system,BlinkMacSystemFont,'Segoe UI',Helvetica,Arial,sans-serif"
MONO = "ui-monospace,SFMono-Regular,Menlo,Consolas,monospace"
LANGS = ("en", "pt-BR", "es", "it", "he")
MARKS = {
    "en": dict(rtl=False, thousands=",", decimal="."),
    "pt-BR": dict(rtl=False, thousands=".", decimal=","),
    "es": dict(rtl=False, thousands=".", decimal=","),
    "it": dict(rtl=False, thousands=".", decimal=","),
    "he": dict(rtl=True, thousands=",", decimal="."),
}
THEMES = {
    "dark": dict(
        bg="#0f1115",
        panel="#171a21",
        line="#343b47",
        ink="#e6e8ec",
        mute="#a3acb9",
        acc="#fb923c",
        on_acc="#2a1203",
        neg="#60a5fa",
        flat="#7b8696",
    ),
    "light": dict(
        bg="#ffffff",
        panel="#f3f5f8",
        line="#c6ccd6",
        ink="#1b1f27",
        mute="#4d5766",
        acc="#c2410c",
        on_acc="#ffffff",
        neg="#1d4ed8",
        flat="#8b95a5",
    ),
}


def fmt(value: float, lang: str, decimals: int = 0, sign: bool = False) -> str:
    """Format a number with the separators of the language (true minus sign, LRM in Hebrew)."""
    t = MARKS[lang]
    s = (
        f"{abs(value):,.{decimals}f}".replace(",", "\0")
        .replace(".", t["decimal"])
        .replace("\0", t["thousands"])
    )
    mark = "\u200e" if t["rtl"] else ""
    if value < 0:
        return mark + "\u2212" + s
    return mark + (("+" + s) if sign and value > 0 else s)


def wrap(s: str, width: int) -> list[str]:
    """Split text into lines of at most ``width`` characters, breaking only between words."""
    lines, cur = [], ""
    for w in s.split():
        if cur and len(cur) + 1 + len(w) > width:
            lines.append(cur)
            cur = w
        else:
            cur = f"{cur} {w}".strip()
    return lines + [cur]


def text(x, y, s, fill, size, weight=400, anchor="start", rtl=False, mono=False) -> str:
    """Return an SVG text element; ``anchor`` is visual (``start`` = left edge, also in RTL)."""
    d = ' direction="rtl" unicode-bidi="plaintext"' if rtl else ""
    if rtl and anchor in ("start", "end"):
        anchor = "end" if anchor == "start" else "start"
    fam = MONO if mono else FONT
    return (
        f'<text x="{x}" y="{y}" text-anchor="{anchor}"{d} font-family="{fam}" font-size="{size}" '
        f'font-weight="{weight}" fill="{fill}">{escape(s)}</text>'
    )


def svg(w: int, h: int, alt: str, body: list[str]) -> str:
    """Wrap drawing elements in an accessible SVG document."""
    return (
        f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" width="{w}" height="{h}" '
        f'role="img" aria-label="{escape(alt)}"><title>{escape(alt)}</title>{"".join(body)}</svg>\n'
    )


def mark_bars(x: int, y: int, c: dict) -> str:
    """Default mark: a panel with three horizontal bars, the first one in the accent colour."""
    g = [
        f'<rect x="{x}" y="{y}" width="150" height="150" rx="26" fill="{c["panel"]}" '
        f'stroke="{c["line"]}" stroke-width="2"/>'
    ]
    for i in range(3):
        ry = y + 26 + i * 38
        fill = c["acc"] if i == 0 else c["flat"]
        g.append(f'<rect x="{x + 26}" y="{ry}" width="98" height="28" rx="7" fill="{fill}"/>')
        g.append(
            f'<rect x="{x + 40}" y="{ry + 11}" width="{54 if i == 0 else 38}" height="6" rx="3" '
            f'fill="{c["on_acc"] if i == 0 else c["bg"]}" opacity="0.85"/>'
        )
    return "".join(g)


def mark_wave(x: int, y: int, c: dict) -> str:
    """Mark for noise and signal: a flat line with one accent spike inside a panel."""
    g = [
        f'<rect x="{x}" y="{y}" width="150" height="150" rx="26" fill="{c["panel"]}" '
        f'stroke="{c["line"]}" stroke-width="2"/>'
    ]
    pts = [
        (24, 80),
        (44, 74),
        (58, 86),
        (72, 70),
        (82, 92),
        (94, 60),
        (104, 98),
        (114, 76),
        (126, 82),
    ]
    path = " ".join(f"{'M' if i == 0 else 'L'}{x + px} {y + py}" for i, (px, py) in enumerate(pts))
    g.append(
        f'<path d="{path}" fill="none" stroke="{c["flat"]}" stroke-width="5" stroke-linecap="round" '
        f'stroke-linejoin="round"/>'
    )
    g.append(f'<circle cx="{x + 94}" cy="{y + 60}" r="9" fill="{c["acc"]}"/>')
    g.append(
        f'<line x1="{x + 24}" y1="{y + 118}" x2="{x + 126}" y2="{y + 118}" stroke="{c["line"]}" stroke-width="3"/>'
    )
    return "".join(g)


def mark_gap(x: int, y: int, c: dict) -> str:
    """Mark for an estimate against a measurement: a tall outlined bar beside a short accent bar."""
    g = [
        f'<rect x="{x}" y="{y}" width="150" height="150" rx="26" fill="{c["panel"]}" '
        f'stroke="{c["line"]}" stroke-width="2"/>'
    ]
    g.append(
        f'<rect x="{x + 28}" y="{y + 26}" width="38" height="98" rx="8" fill="none" '
        f'stroke="{c["flat"]}" stroke-width="5" stroke-dasharray="9 7"/>'
    )
    g.append(f'<rect x="{x + 84}" y="{y + 100}" width="38" height="24" rx="8" fill="{c["acc"]}"/>')
    g.append(
        f'<line x1="{x + 24}" y1="{y + 126}" x2="{x + 126}" y2="{y + 126}" stroke="{c["line"]}" stroke-width="3"/>'
    )
    return "".join(g)


MARK_FUNCS = {"bars": mark_bars, "wave": mark_wave, "gap": mark_gap}


def banner(spec: dict, lang: str, theme: str, facts: dict) -> str:
    """Return the README banner for one language and theme (``{name}`` fields of the tag are filled from ``spec["vars"]``)."""
    c, T = THEMES[theme], spec["text"][lang]
    tag = T["tag"].format(**spec["vars"](facts, lang)) if "vars" in spec else T["tag"]
    rtl = MARKS[lang]["rtl"]
    w, h = 1280, 300
    body = [f'<rect width="{w}" height="{h}" rx="18" fill="{c["bg"]}"/>']
    mark = MARK_FUNCS[spec.get("mark", "bars")]
    if rtl:
        body.append(mark(w - 70 - 150, 75, c))
        ax = w - 70 - 150 - 36
    else:
        body.append(mark(70, 75, c))
        ax = 70 + 150 + 36
    side = "end" if rtl else "start"
    body.append(text(ax, 110, spec["repo"], c["acc"], 20, 600, side, mono=True))
    body.append(
        text(
            ax,
            168,
            T["title"],
            c["ink"],
            min(56, int(930 / (len(T["title"]) * 0.52))),
            700,
            side,
            rtl,
        )
    )
    for k, line in enumerate(wrap(tag, 78 if not rtl else 66)):
        body.append(text(ax, 212 + k * 30, line, c["ink"], 22, 400, side, rtl))
    body.append(text(ax, 276, T["chips"], c["mute"], 16, 400, side, rtl))
    return svg(w, h, f"{spec['repo']}: {tag}", body)


def cards(spec: dict, lang: str, theme: str, facts: dict) -> str:
    """Return the four finding cards; ``spec["cards"]`` gives value callables and tones."""
    c, T = THEMES[theme], spec["text"][lang]
    rtl = MARKS[lang]["rtl"]
    shown = [card["value"](facts, lang) for card in spec["cards"]]
    w, h, cw, gap = 1280, 220, 292, 20
    body = [f'<rect width="{w}" height="{h}" rx="18" fill="{c["bg"]}"/>']
    order = list(range(4))
    if rtl:
        order.reverse()
    for pos, i in enumerate(order):
        x = 30 + pos * (cw + gap)
        body.append(
            f'<rect x="{x}" y="24" width="{cw}" height="172" rx="14" fill="{c["panel"]}" '
            f'stroke="{c["line"]}" stroke-width="1.5"/>'
        )
        cx = x + cw - 24 if rtl else x + 24
        anchor = "end" if rtl else "start"
        fill = c.get(spec["cards"][i].get("tone", "ink"), c["ink"])
        size = 50 if len(shown[i]) <= 8 else 38
        body.append(text(cx, 90, shown[i], fill, size, 700, anchor))
        label = (
            T["cards"][i].format(**spec["vars"](facts, lang)) if "vars" in spec else T["cards"][i]
        )
        for k, line in enumerate(wrap(label, 30 if not rtl else 26)[:4]):
            body.append(text(cx, 124 + k * 21, line, c["ink"], 15, 400, anchor, rtl))
    v = spec["vars"](facts, lang) if "vars" in spec else {}
    alt = "; ".join(f"{n} {lbl.format(**v)}" for n, lbl in zip(shown, T["cards"], strict=True))
    return svg(w, h, alt, body)


def chart(spec: dict, lang: str, theme: str, facts: dict) -> str:
    """Return a horizontal bar chart: one bar per row of ``spec["chart"]["rows"]``, common scale."""
    c, T = THEMES[theme], spec["text"][lang]
    ch = spec["chart"]
    rtl = MARKS[lang]["rtl"]
    rows = [(r["label"][lang], r["value"](facts), r.get("tone", "flat")) for r in ch["rows"]]
    dec = ch.get("decimals", 0)
    w = 1280
    top, rh = 96, 52
    h = top + rh * len(rows) + 70
    vmax = max(abs(v) for _, v, _ in rows)
    lab_w, val_w = 420, 150
    x0 = w - 40 - lab_w if rtl else 40 + lab_w
    span = w - 80 - lab_w - val_w
    body = [f'<rect width="{w}" height="{h}" rx="18" fill="{c["bg"]}"/>']
    body.append(
        text(
            w - 40 if rtl else 40,
            52,
            T["chart_title"],
            c["ink"],
            min(26, int(1160 / (len(T["chart_title"]) * 0.56))),
            700,
            "end" if rtl else "start",
            rtl,
        )
    )
    for i, (label, v, tone) in enumerate(rows):
        y = top + i * rh
        n = max(2, round(span * abs(v) / vmax)) if vmax else 2
        fill = c.get(tone, c["flat"])
        if rtl:
            bx = x0 - n
            body.append(f'<rect x="{bx}" y="{y}" width="{n}" height="30" rx="6" fill="{fill}"/>')
            body.append(text(w - 40, y + 21, label, c["ink"], 18, 500, "end", True))
            body.append(text(bx - 14, y + 22, fmt(v, lang, dec), c["ink"], 19, 700, "end"))
        else:
            body.append(f'<rect x="{x0}" y="{y}" width="{n}" height="30" rx="6" fill="{fill}"/>')
            body.append(text(40, y + 21, label, c["ink"], 18, 500, "start"))
            body.append(text(x0 + n + 14, y + 22, fmt(v, lang, dec), c["ink"], 19, 700, "start"))
    foot = ch.get("note", {}).get(lang, "")
    if foot:
        body.append(
            text(
                w - 40 if rtl else 40,
                h - 24,
                foot,
                c["mute"],
                15,
                400,
                "end" if rtl else "start",
                rtl,
            )
        )
    alt = f"{T['chart_title']}: " + "; ".join(f"{a} {fmt(v, lang, dec)}" for a, v, _ in rows)
    return svg(w, h, alt, body)


def write_all(spec: dict, out: Path, facts: dict) -> list[str]:
    """Write every SVG and return the file names."""
    names = []
    for lang in LANGS:
        for theme in THEMES:
            drawn = {
                "banner": banner(spec, lang, theme, facts),
                "cards": cards(spec, lang, theme, facts),
                "chart": chart(spec, lang, theme, facts),
            }
            for kind, source in drawn.items():
                name = f"{kind}-{lang}-{theme}.svg"
                (out / name).write_text(source, encoding="utf-8")
                names.append(name)
    return names


# --------------------------------------------------------------------------------------------
# Repository-specific part: where each number comes from, and the five-language texts.
# --------------------------------------------------------------------------------------------

import json  # noqa: E402
import re  # noqa: E402
import struct  # noqa: E402
import zlib  # noqa: E402

ROOT = Path(__file__).resolve().parents[2]
OUT = Path(__file__).resolve().parent
EMBEDDED = ROOT / "docs" / "fontes-oficiais"
CAPTURED = ("ok", "fonte-ja-e-wayback")  # manifest statuses that carry an archive capture


def _jsonl(rel: str) -> list[dict]:
    """Read one JSON-lines file of the dossier."""
    lines = (ROOT / rel).read_text(encoding="utf-8").splitlines()
    return [json.loads(line) for line in lines if line.strip()]


def _stem(name: str) -> str:
    """Return a file name without its extension, so ``x.txt`` and ``x.html`` compare equal."""
    return Path(name).with_suffix("").as_posix()


def measure() -> dict:
    """Read every number the pictures show from the dossier's data files.

    Returns
    -------
    dict
        Quotation counts by verification tier, inventory and embedded file counts, manifest rows
        by archive status (and captures dated after the collection day), quotations with a recorded
        divergence, the test count and the seal;
        also written to ``facts.json`` and locked by ``tests_readme/test_brand_numbers.py``.
    """
    cites = json.loads((ROOT / "data" / "citacoes.json").read_text(encoding="utf-8"))["citacoes"]
    custody = _jsonl("data/custodia.jsonl")
    manifest = _jsonl("data/manifest.jsonl")
    seal = json.loads((ROOT / "output" / "provenance.json").read_text(encoding="utf-8"))
    local = [c for c in cites if (EMBEDDED / c["arquivo"]).is_file()]
    hash_only = [c for c in cites if not (EMBEDDED / c["arquivo"]).is_file()]
    captured = [r for r in manifest if r["wayback_status"] in CAPTURED]
    capture_urls = {r["url"] for r in captured}
    capture_stems = {_stem(r["custodia"]["arquivo"]) for r in captured if r["custodia"]}
    capture_files = {r["custodia"]["arquivo"] for r in captured if r["custodia"]}
    exact = [c for c in hash_only if c["url"] in capture_urls or c["arquivo"] in capture_files]
    linked = [
        c for c in hash_only if c["url"] in capture_urls or _stem(c["arquivo"]) in capture_stems
    ]
    n_tests = sum(
        len(re.findall(r"^def test_", p.read_text(encoding="utf-8"), re.M))
        for p in (ROOT / "tests").glob("test_*.py")
    )
    status = [r["wayback_status"] for r in manifest]
    return {
        "citations": len(cites),
        "local": len(local),
        "hash_only": len(hash_only),
        "hash_only_with_capture": len(linked),
        "hash_only_with_exact_capture": len(exact),
        "hash_only_without_capture": len(hash_only) - len(linked),
        "inventory": len({c["arquivo"] for c in custody}),
        "embedded": sum(1 for p in EMBEDDED.rglob("*") if p.is_file()),
        "embedded_text": sum(1 for p in EMBEDDED.rglob("*.txt") if p.is_file()),
        "embedded_pdf": sum(1 for p in EMBEDDED.rglob("*.pdf") if p.is_file()),
        "rows": len(manifest),
        "row_ids": len({r["id"] for r in manifest}),
        "row_urls": len({r["url"] for r in manifest}),
        "rows_with_capture": status.count("ok"),
        "rows_archive_source": status.count("fonte-ja-e-wayback"),
        "rows_archive_url": sum(
            1 for r in manifest if r["url"].startswith("https://web.archive.org/")
        ),
        "captures_after_collection": sum(
            1
            for r in manifest
            if r["wayback_status"] == "ok"
            and r["wayback"]["timestamp"][:8] > r["coletado_em"][:10].replace("-", "")
        ),
        "rows_without_capture": status.count("sem-captura"),
        "rows_orphan": sum(1 for r in manifest if r["orfa"]),
        "divergences": sum(1 for c in cites if c.get("divergencia")),
        "tests": n_tests,
        "sealed_files": seal["n_arquivos"],
        "chain_hash": seal["chain_hash"],
    }


def _vars(f: dict, lang: str) -> dict:
    return {
        "total": fmt(f["citations"], lang),
        "local": fmt(f["local"], lang),
        "dossie": fmt(f["hash_only"], lang),
        "inv": fmt(f["inventory"], lang),
        "none": fmt(f["rows_without_capture"], lang),
    }


def _row(en, pt, es, it, he):
    return {"en": en, "pt-BR": pt, "es": es, "it": it, "he": he}


NOTE = {
    "en": "Counts read from data/custodia.jsonl, data/manifest.jsonl and data/citacoes.json; nothing here is an estimate.",
    "pt-BR": "Contagens lidas de data/custodia.jsonl, data/manifest.jsonl e data/citacoes.json; nada aqui é estimativa.",
    "es": "Recuentos leídos de data/custodia.jsonl, data/manifest.jsonl y data/citacoes.json; nada aquí es una estimación.",
    "it": "Conteggi letti da data/custodia.jsonl, data/manifest.jsonl e data/citacoes.json; nulla qui è una stima.",
    "he": "ספירות שנקראו מ-data/custodia.jsonl, data/manifest.jsonl ו-data/citacoes.json; שום דבר כאן אינו הערכה.",
}

SPEC = {
    "repo": "ninguem-provou-meta-le-whatsapp",
    "mark": "bars",
    "vars": _vars,
    "text": {
        "en": dict(
            title="A dossier you can check, quote by quote",
            tag="{total} quotations, each with the sha256 of its source: {local} located by the code in the embedded text on every run, {dossie} by hash alone.",
            chips="runs offline  ·  standard library + pytest  ·  sealed SHA-256 chain",
            cards=[
                "quotations whose anchor the code finds in an embedded source; {dossie} more are held by sha256 only",
                "files embedded and re-hashed on every run, of {inv} inventoried with a sha256",
                "manifest rows record an Internet Archive capture; {none} record none",
                "quotations whose first published wording differed from the source; each is recorded",
            ],
            chart_title="What the dossier holds and what the code re-checks (counts, different units)",
        ),
        "pt-BR": dict(
            title="Um dossiê que se confere, citação por citação",
            tag="{total} citações, cada uma com o sha256 da fonte: {local} localizadas pelo código no texto embarcado a cada execução, {dossie} só por hash.",
            chips="roda offline  ·  biblioteca padrão + pytest  ·  cadeia SHA-256 selada",
            cards=[
                "citações cuja âncora o código encontra em uma fonte embarcada; outras {dossie} só por sha256",
                "arquivos embarcados e re-hasheados a cada execução, dos {inv} inventariados com sha256",
                "linhas do manifest registram uma captura no Internet Archive; {none} não registram",
                "citações cuja redação publicada pela primeira vez diferia da fonte; cada diferença está registrada",
            ],
            chart_title="O que o dossiê guarda e o que o código reconfere (contagens, unidades diferentes)",
        ),
        "es": dict(
            title="Un dosier que se verifica, cita por cita",
            tag="{total} citas, cada una con el sha256 de su fuente: {local} localizadas por el código en el texto incluido en cada ejecución, {dossie} solo por hash.",
            chips="funciona sin conexión  ·  biblioteca estándar + pytest  ·  cadena SHA-256 sellada",
            cards=[
                "citas cuya ancla el código encuentra en una fuente incluida; otras {dossie} solo por sha256",
                "archivos incluidos y re-hasheados en cada ejecución, de {inv} inventariados con sha256",
                "filas del manifest registran una captura en Internet Archive; {none} no registran ninguna",
                "citas cuya redacción publicada por primera vez difería de la fuente; cada diferencia está registrada",
            ],
            chart_title="Lo que el dosier guarda y lo que el código recomprueba (recuentos, unidades distintas)",
        ),
        "it": dict(
            title="Un dossier che si verifica, citazione per citazione",
            tag="{total} citazioni, ciascuna con lo sha256 della fonte: {local} individuate dal codice nel testo incluso a ogni esecuzione, {dossie} solo per hash.",
            chips="funziona offline  ·  libreria standard + pytest  ·  catena SHA-256 sigillata",
            cards=[
                "citazioni la cui ancora il codice trova in una fonte inclusa; altre {dossie} solo per sha256",
                "file inclusi, con hash ricalcolato a ogni esecuzione, su {inv} inventariati con sha256",
                "righe del manifest registrano una cattura su Internet Archive; {none} non ne registrano",
                "citazioni la cui prima formulazione pubblicata differiva dalla fonte; ogni differenza è registrata",
            ],
            chart_title="Cosa conserva il dossier e cosa il codice ricontrolla (conteggi, unità diverse)",
        ),
        "he": dict(
            title="תיק שאפשר לבדוק, ציטוט אחר ציטוט",
            tag="{total} ציטוטים, לכל אחד sha256 של המקור: {local} מאותרים בידי הקוד בטקסט המצורף בכל הרצה, {dossie} בגיבוב בלבד.",
            chips="רץ ללא רשת  ·  ספרייה סטנדרטית + pytest  ·  שרשרת גיבוב SHA-256",
            cards=[
                "ציטוטים שהקוד מאתר את העוגן שלהם במקור מצורף; ‏{dossie} נוספים רק בגיבוב sha256",
                "קבצים מצורפים שערכי הגיבוב שלהם מחושבים מחדש בכל הרצה, מתוך {inv} שנרשמו עם sha256",
                "שורות במניפסט רושמות לכידה ב-Internet Archive; ב-{none} אין לכידה",
                "ציטוטים שהנוסח שפורסם בראשונה שלהם סטה מהמקור; כל הפרש רשום",
            ],
            chart_title="מה התיק שומר ומה הקוד בודק מחדש (ספירות, יחידות שונות)",
        ),
    },
    "cards": [
        {
            "value": lambda f, lang: f"{fmt(f['local'], lang)}/{fmt(f['citations'], lang)}",
            "tone": "acc",
        },
        {
            "value": lambda f, lang: f"{fmt(f['embedded'], lang)}/{fmt(f['inventory'], lang)}",
            "tone": "ink",
        },
        {
            "value": lambda f, lang: f"{fmt(f['rows_with_capture'], lang)}/{fmt(f['rows'], lang)}",
            "tone": "neg",
        },
        {"value": lambda f, lang: fmt(f["divergences"], lang), "tone": "ink"},
    ],
    "chart": {
        "decimals": 0,
        "rows": [
            {
                "label": _row(
                    "Files inventoried with a sha256",
                    "Arquivos inventariados com sha256",
                    "Archivos inventariados con sha256",
                    "File inventariati con sha256",
                    "קבצים שנרשמו עם sha256",
                ),
                "value": lambda f: f["inventory"],
                "tone": "flat",
            },
            {
                "label": _row(
                    "Manifest rows (sources)",
                    "Linhas do manifest (fontes)",
                    "Filas del manifest (fuentes)",
                    "Righe del manifest (fonti)",
                    "שורות במניפסט (מקורות)",
                ),
                "value": lambda f: f["rows"],
                "tone": "flat",
            },
            {
                "label": _row(
                    "Manifest rows with a capture recorded",
                    "Linhas do manifest com captura registrada",
                    "Filas del manifest con captura registrada",
                    "Righe del manifest con cattura registrata",
                    "שורות במניפסט עם לכידה רשומה",
                ),
                "value": lambda f: f["rows_with_capture"],
                "tone": "neg",
            },
            {
                "label": _row(
                    "Files embedded and re-hashed",
                    "Arquivos embarcados e re-hasheados",
                    "Archivos incluidos y re-hasheados",
                    "File inclusi, hash ricalcolato",
                    "קבצים מצורפים, גיבוב מחושב מחדש",
                ),
                "value": lambda f: f["embedded"],
                "tone": "acc",
            },
            {
                "label": _row(
                    "Quotations whose anchor the code finds",
                    "Citações cuja âncora o código encontra",
                    "Citas cuya ancla el código encuentra",
                    "Citazioni la cui ancora il codice trova",
                    "ציטוטים שהקוד מאתר את העוגן שלהם",
                ),
                "value": lambda f: f["local"],
                "tone": "acc",
            },
            {
                "label": _row(
                    "Quotations held by sha256 only",
                    "Citações só por sha256",
                    "Citas solo por sha256",
                    "Citazioni solo per sha256",
                    "ציטוטים בגיבוב sha256 בלבד",
                ),
                "value": lambda f: f["hash_only"],
                "tone": "flat",
            },
        ],
        "note": NOTE,
    },
}


def _decode_png(data: bytes) -> tuple[int, int, bytearray]:
    """Decode an 8-bit RGBA, non-interlaced PNG into ``(width, height, rgba bytes)``."""
    pos, idat = 8, b""
    while pos < len(data):
        size, kind = struct.unpack(">I4s", data[pos : pos + 8])
        body = data[pos + 8 : pos + 8 + size]
        pos += 12 + size
        if kind == b"IHDR":
            width, height, depth, colour, _, _, interlace = struct.unpack(">IIBBBBB", body)
            assert (depth, colour, interlace) == (8, 6, 0), "expected 8-bit RGBA, not interlaced"
        elif kind == b"IDAT":
            idat += body
    raw, stride = zlib.decompress(idat), width * 4
    out = bytearray()
    for row in range(height):
        ftype, line = (
            raw[row * (stride + 1)],
            bytearray(raw[row * (stride + 1) + 1 : (row + 1) * (stride + 1)]),
        )
        prev = out[-stride:] if row else bytearray(stride)
        for i in range(stride):
            a = line[i - 4] if i >= 4 else 0
            b, c = prev[i], (prev[i - 4] if i >= 4 else 0)
            if ftype == 1:
                line[i] = (line[i] + a) & 255
            elif ftype == 2:
                line[i] = (line[i] + b) & 255
            elif ftype == 3:
                line[i] = (line[i] + (a + b) // 2) & 255
            elif ftype == 4:
                p = a + b - c
                pa, pb, pc = abs(p - a), abs(p - b), abs(p - c)
                line[i] = (line[i] + (a if pa <= pb and pa <= pc else b if pb <= pc else c)) & 255
        out += line
    return width, height, out


def _chunk(kind: bytes, body: bytes) -> bytes:
    """Return one PNG chunk with its length and CRC."""
    return struct.pack(">I", len(body)) + kind + body + struct.pack(">I", zlib.crc32(kind + body))


def derive_dark_lockup(light: bytes) -> bytes:
    """Return the laboratory lockup for dark backgrounds: stroke in the dark ink, alpha kept."""
    width, height, px = _decode_png(light)
    ink = bytes.fromhex(THEMES["dark"]["ink"].lstrip("#"))
    for i in range(0, len(px), 4):
        px[i : i + 3] = ink
    rows = b"".join(b"\x00" + bytes(px[r * width * 4 : (r + 1) * width * 4]) for r in range(height))
    head = struct.pack(">IIBBBBB", width, height, 8, 6, 0, 0, 0)
    return (
        b"\x89PNG\r\n\x1a\n"
        + _chunk(b"IHDR", head)
        + _chunk(b"IDAT", zlib.compress(rows, 9))
        + _chunk(b"IEND", b"")
    )


def main() -> None:
    """Write ``facts.json``, every SVG and the dark laboratory lockup next to this file."""
    facts = measure()
    (OUT / "facts.json").write_text(json.dumps(facts, indent=2) + "\n", encoding="utf-8")
    names = write_all(SPEC, OUT, facts)
    light = (OUT / "lab-lockup-light.png").read_bytes()
    (OUT / "lab-lockup-dark.png").write_bytes(derive_dark_lockup(light))
    print(f"{len(names)} images + facts.json + lab-lockup-dark.png")


if __name__ == "__main__":
    main()
