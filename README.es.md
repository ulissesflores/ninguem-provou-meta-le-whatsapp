<div align="center">

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/brand/banner-es-dark.svg">
  <img alt="ninguem-provou-meta-le-whatsapp: 25 citas, cada una con el sha256 de su fuente: 14 localizadas por el código en el texto incluido en cada ejecución, 11 solo por hash." src="assets/brand/banner-es-light.svg" width="100%">
</picture>

**El dosier de verificación de un reportaje sobre el cifrado de extremo a extremo en WhatsApp e Instagram: cada cita literal que registra lleva su fuente, el sha256 del archivo y un ancla literal, y el código vuelve a comprobar lo que el repositorio puede comprobar.**

[English](README.md) · [Português (Brasil)](README.pt-BR.md) · **Español** · [Italiano](README.it.md) · [עברית](README.he.md)

![licencias: Apache-2.0 y CC-BY-4.0](https://img.shields.io/badge/licenses-Apache--2.0%20%2B%20CC--BY--4.0-blue)
![python 3.11 | 3.12](https://img.shields.io/badge/python-3.11%20%7C%203.12-blue)
![pruebas: 13 pasan](https://img.shields.io/badge/tests-13_passing-brightgreen)
![reproducible: cadena SHA-256](https://img.shields.io/badge/reproducible-SHA--256_chain-brightgreen)
[![OpenSSF Best Practices](https://www.bestpractices.dev/projects/18557/badge)](https://www.bestpractices.dev/projects/18557)

</div>

> [!IMPORTANT]
> **Hallazgo.** El dosier registra **25** citas literales. Para **14** de ellas el código encuentra el ancla literalmente en un
> archivo de fuente incluido en este repositorio, tras una normalización declarada de comillas, rayas y espacios. Las otras 11 se
> apoyan solo en su sha256 declarado, así que su texto no se comprueba aquí. **4** citas diferían de su fuente en la primera
> redacción publicada; cada diferencia está declarada en `data/citacoes.json`.

Reportaje: [No encontré pruebas de que Meta lea tu WhatsApp. Lo que encontré me parece peor](https://ulissesflores.com/es/artigos/ninguem-provou-meta-le-whatsapp)
(edición en español, 2026-08-26, reescrita el 2026-12-23) · también en [English](https://ulissesflores.com/en/artigos/ninguem-provou-meta-le-whatsapp) ·
[Português (Brasil)](https://ulissesflores.com/artigos/ninguem-provou-meta-le-whatsapp) ·
[Italiano](https://ulissesflores.com/it/artigos/ninguem-provou-meta-le-whatsapp) ·
[עברית](https://ulissesflores.com/he/artigos/ninguem-provou-meta-le-whatsapp). El dosier no repite el argumento del
reportaje: permite que cualquiera compruebe sus citas. Idioma de referencia de los datos: portugués (Brasil); las anclas se
conservan en el idioma de la fuente.

**Correcciones.** Lo que estaba mal en el reportaje, y el manual técnico archivado hasta la edición 10: [CORRECTIONS.es.md](docs/community/CORRECTIONS.es.md). Las citas de `data/citacoes.json` son las del texto del 2026-09-02; el texto del 2026-12-23 es más corto y enlaza sus propias fuentes.

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/brand/cards-es-dark.svg">
  <img alt="14/25 citas cuya ancla el código encuentra en una fuente incluida; 43/549 archivos incluidos y re-hasheados cada vez, de 549 inventariados; 246/361 filas del manifest registran una captura en Internet Archive; 99 no la registran; 4 citas cuya redacción publicada por primera vez difería de la fuente" src="assets/brand/cards-es-light.svg" width="100%">
</picture>

## Qué aporta este repositorio

1. **En 14 de las 25 citas, el ancla es una aserción de prueba.** Cada frase de `data/citacoes.json` tiene su fuente, el `sha256` del archivo
   y el **ancla literal en el idioma original**, una vez, no una por traducción. Para las 14 citas cuyo archivo de fuente está
   incluido, la prueba falla si el ancla no está en el archivo o si el hash difiere. La redacción publicada y su traducción
   quedan junto al ancla y el código no las compara.
2. **Un manifest con testigo externo.** `data/manifest.jsonl` une el registro de investigación (`data/sources.jsonl`) con el
   inventario de custodia local y con la captura de Internet Archive hallada para cada fuente, cuando existe. El método
   documentado (`docs/metodo.md`) es tomar la captura más próxima a la fecha de recolección, no la más reciente; este
   repositorio no repite esa selección.
3. **Divergencia declarada, no escondida.** Donde el texto publicado se apartó de su fuente, el campo `divergencia` registra la
   diferencia. Cuatro citas llevan una (tabla más abajo).

## De un vistazo

| | |
|---|---|
| Citas | 25: 14 cuya ancla el código encuentra en el texto incluido (nivel `local`), 11 solo por el sha256 declarado (nivel `dossie`) |
| Archivos con sha256 | 549 en `data/custodia.jsonl`, 43 incluidos en `docs/fontes-oficiais/` (24 archivos de texto, 18 PDF, 1 página HTML de error) |
| Manifest | 361 filas, 342 ids distintos, 338 URL distintas; todas recolectadas el 2026-08-25 |
| Internet Archive | 246 filas registran una captura, 16 filas están clasificadas como ya archivadas (14 de ellas son URL de web.archive.org), 99 no registran ninguna (64 de ellas tampoco tienen registro de custodia en el manifest) |
| Divergencias declaradas | 4 (C01, C02, C10, C16) |
| Sello | un `chain_hash` SHA-256 sobre 55 archivos |
| Pruebas | 13, ejecutadas con `pytest` |

## Véalo funcionar

<p align="center">
<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/demo/verify-dark.gif">
  <img alt="Grabación de terminal: python3 -I code/make_provenance.py --verify recalcula el sello e imprime provenance verified, y luego python3 -I code/verificar.py vuelve a comprobar las 25 citas y la custodia de los 43 archivos incluidos" src="assets/demo/verify-light.gif" width="760">
</picture>
</p>

## Inicio rápido

```bash
git clone https://github.com/ulissesflores/ninguem-provou-meta-le-whatsapp.git
cd ninguem-provou-meta-le-whatsapp
pip install -r requirements.txt
python code/make_provenance.py --verify   # primero: ¿este árbol coincide con el sello confirmado?
python run_all.py                         # después: comprobar las citas, ejecutar las pruebas, rehacer el sello
```

`run_all.py` rehace `output/` (el sello incluido) antes de verificarlo, así que replica el pipeline pero no es una comprobación
de integridad: la comprobación de integridad es `--verify`, ejecutado primero sobre el árbol tal como se clonó, como hace la CI.
Salida esperada de `run_all.py`, al final:

```text
=== 1/3 verificacao (hashes + ancoras verbatim) ===
citacoes: 25  (tier local: 14, tier dossie: 11)
custodia: 549 declarados, 43 conferidos no repo
=== 2/3 testes ===
13 passed
=== 3/3 proveniencia ===
provenance verified: <chain_hash>

OK — dossie verificado e selado.
```

## Resultados

Lo que el dosier guarda y lo que el código vuelve a comprobar en cada ejecución. Las barras cuentan unidades distintas
(archivos, filas, citas) y cada una dice cuál.

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/brand/chart-es-dark.svg">
  <img alt="Lo que el dosier guarda y lo que el código recomprueba (recuentos, unidades distintas): Archivos inventariados con sha256 549; Filas del manifest (fuentes) 361; Filas del manifest con captura registrada 246; Archivos incluidos y re-hasheados 43; Citas cuya ancla el código encuentra 14; Citas solo por sha256 11" src="assets/brand/chart-es-light.svg" width="100%">
</picture>

| Nivel | Citas | Qué comprueba el repositorio |
|---|---|---|
| `local` | 14 | el sha256 del archivo incluido y el ancla literal dentro de su texto |
| `dossie` | 11 | que hay un sha256 declarado de 64 caracteres (`tests_readme/` comprueba además que es hexadecimal e igual a su registro de custodia); el archivo de la fuente no está incluido, así que su contenido no se lee aquí |

De las 11 del nivel `dossie`, 7 tienen una captura de Internet Archive registrada en el manifest: 6 para la misma URL o el mismo
archivo, y C02 para la captura en HTML del archivo de texto citado. 4 (C01, C03, C19a, C19b) no tienen ninguna en el manifest;
para C19a y C19b el propio registro de la cita nombra una captura de Wayback fechada el 2026-08-20, que el manifest no lista.
De las 246 filas del manifest con captura registrada, 24 están fechadas después del día de la recolección, 2026-08-25.

**Divergencias declaradas por el autor** (cada una se refiere a la primera redacción publicada y se corrigió el 2026-09-02; esa primera versión no está en este repositorio):

| Cita | Qué difería en la primera redacción publicada |
|---|---|
| C01 | pasó la cita a tercera persona y suprimió una palabra dentro de las comillas |
| C02 | suprimió una coma que está dentro de la frase de la fuente |
| C10 | atribuyó la frase a la edición pt-BR de una página de la que el dosier no registra captura; el texto ahora cita la edición en inglés |
| C16 | abrevió el texto legal dentro de las comillas, sin puntos suspensivos |

## Qué se afirma y qué no

| Afirmado (y probado) | No afirmado |
|---|---|
| Cada una de las 14 anclas `local` está presente literalmente, tras la única normalización declarada en `code/ancoras.py` (comillas, rayas, espacios), en el archivo incluido cuyo sha256 es igual al declarado | Que las 11 citas `dossie` coincidan con sus fuentes: el código solo comprueba que hay un sha256 declarado de 64 caracteres, y los archivos no están incluidos |
| El sha256 de cada uno de los 43 archivos incluidos es igual al valor de `data/custodia.jsonl`, y todo archivo que cita una cita está en el inventario de 549 | Que una captura muestre lo que decía una página cuando se leyó: 24 de las filas del manifest con captura están fechadas después del día de la recolección. Ni que la captura tenga el mismo contenido que el archivo |
| El sello se recalcula: un `chain_hash` sobre 55 archivos | Que exista una captura de Internet Archive en la fecha que registra el manifest, o que sea la más próxima: ambas están registradas, y este repositorio ni consulta el archivo ni repite la selección |
| El manifest tiene los campos de su contrato, ninguna fila queda pendiente, y las 64 filas sin captura y sin registro de custodia están marcadas con `orfa` | Que el dosier sea exhaustivo, o que todo pasaje citado del reportaje esté en `data/citacoes.json`: la comprobación de completitud se ejecuta fuera de este repositorio, contra el texto del reportaje, y no se repite aquí (última pasada registrada en `REPRODUCIBILITY.md`: 61 de 61 pasajes clasificados) |
| | Que la lectura que el reportaje hace de un documento sea correcta: la custodia certifica el archivo, no la interpretación. El ancla hace comprobable la cita; no juzga la conclusión que se extrae de ella |
| | Que el texto dentro de los archivos sellados sea tan exacto como esta tabla: `tests/test_citacoes.py`, `code/verificar.py` y el campo `principio` de `data/citacoes.json` dicen más de lo que el código prueba. Vale lo que dice esta tabla |

**Congelado.** Las páginas web son fotografías y no pueden capturarse de nuevo. La página del centro de ayuda de Instagram es un
caso que el dosier destaca: `REPRODUCIBILITY.md` registra que cambió entre las capturas del 2026-05-05 y del 2026-05-13. El
inventario guarda los hashes de las dos; el ancla C08 está declarada contra la captura del 2025-11-11 y el ancla C09 contra la
captura del 2026-05-13. Esas páginas no están incluidas, así que este repositorio no puede releerlas.

## Integridad

`chain_hash` = `661e1ca803addff3e8b765e6de47d4f4e17564a602fe5ec23a72ced0c15e8836` (55 archivos sellados)

```bash
python code/make_provenance.py --verify
```

El sello se recalcula sobre el código, las pruebas, los datos y las fuentes incluidas, y compara el resultado con el
`output/provenance.json` confirmado; la CI lo ejecuta antes de que nada rehaga `output/`. Figuras, lockfile, `run_all.py`, README y plataforma quedan fuera, para que el sello sobreviva al cambio
de máquina. El arte de `assets/`, las pruebas del README en `tests_readme/` y las grabaciones de `assets/demo/` también quedan
fuera del sello (las grabaciones lo imprimen).

## Estructura

```text
data/          citacoes.json · manifest.jsonl · custodia.jsonl · sources.jsonl
code/          ancoras.py (normalización) · verificar.py (dos niveles) · make_provenance.py
docs/          fontes-oficiais/ (43 archivos incluidos) · metodo.md · adr/ · community/ (guías y correcciones traducidas)
tests/         citacoes · custodia · manifest · determinismo
tests_readme/  números del README y paridad de los cinco idiomas
assets/        brand/ (banner, tarjetas, gráfico; dibujados por código) · demo/ (grabación de terminal)
output/        provenance.json · hash-chain.md
```

## Contribuir, seguridad, licencia

[CONTRIBUTING](docs/community/CONTRIBUTING.es.md) · [CODE_OF_CONDUCT](docs/community/CODE_OF_CONDUCT.es.md) · [SECURITY.md](SECURITY.md)
(reporte las vulnerabilidades en privado). Código bajo [Apache-2.0](LICENSES/Apache-2.0.txt); datos y documentación bajo
[CC-BY-4.0](LICENSES/CC-BY-4.0.txt). El contenido de `docs/fontes-oficiais/` **no** está cubierto por estas licencias, ni la
marca del laboratorio: lea el [`NOTICE`](NOTICE). El archivo de citación y los metadatos del depósito describen el dosier (datos y documentación) e indican CC-BY-4.0; `codemeta.json` lista las dos licencias; las respuestas de OpenSSF describen el código, Apache-2.0.

## Autor

**Carlos Ulisses Flores**, Codex Hash Research Laboratory

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/brand/lab-lockup-dark.png">
  <img src="assets/brand/lab-lockup-light.png" width="300" alt="Codex Hash Research Laboratory">
</picture>

[![ORCID](https://img.shields.io/badge/ORCID-0000--0002--6034--7765-a6ce39.svg)](https://orcid.org/0000-0002-6034-7765)
[![Website](https://img.shields.io/badge/web-ulissesflores.com-informational.svg)](https://ulissesflores.com)
[![Lattes](https://img.shields.io/badge/Lattes-6905246706890561-informational.svg)](https://lattes.cnpq.br/6905246706890561)

[Página del proyecto](https://ulissesflores.com/es/repositorios/ninguem-provou-meta-le-whatsapp)

## Cómo citar

```bibtex
@dataset{flores_2026_dossie_e2ee,
  author  = {Flores, Carlos Ulisses},
  title   = {Não achei prova de que a Meta lê o seu WhatsApp — dossiê de verificação},
  year    = {2026},
  version = {0.1.0},
  url     = {https://ulissesflores.com/artigos/ninguem-provou-meta-le-whatsapp}
}
```

Metadatos legibles por máquina en [`CITATION.cff`](CITATION.cff) y [`codemeta.json`](codemeta.json). **Este repositorio no tiene
DOI** y no está depositado en Zenodo: es el dosier de verificación de un reportaje, no un artículo científico.

## Referencias

- NIST (2015). *Secure Hash Standard (SHS)*, FIPS 180-4. <https://csrc.nist.gov/pubs/fips/180-4/upd1/final>
- Unicode Consortium. *Unicode Normalization Forms*, UAX #15 (la forma NFC aplicada antes de comparar texto).
  <https://www.unicode.org/reports/tr15/>
- Internet Archive. *Wayback Machine*, el testigo externo del manifest. <https://archive.org/web/>
