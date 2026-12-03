#!/usr/bin/env python3
"""Unifica las órdenes directas al jugador con el tuteo usado en la traducción.

Uso:
    python herramientas/corregir_imperativos.py GLOBAL_ES [GLOBAL_ES...]

No modifica construcciones subjuntivas correctas como «necesito que alguien
vaya». Solo corrige imperativos directos formales o plurales.
"""

from __future__ import annotations

from pathlib import Path
import re
import sys


REPLACEMENTS = {
    "Sólo vaya a tu base": "Ve a su base",
    "Una vez que esté listo, vaya a ": "Cuando estés listo, ve a ",
    "Si es así, enfríe y vaya a ": "Si es así, equípate y ve a ",
    "Ahorre un poco de problemas y vaya a conseguir que asento con seguridad tan pronto como pueda.": (
        "Ahórrate problemas y ve a resolverlo con seguridad en cuanto puedas."
    ),
    "BlacJac está buscando que tú vaya al sitio y ayude a protegerlo": (
        "Ve al lugar y ayuda a protegerlo"
    ),
    "Si es tú, vaya a ": "Si eres tú, ve a ",
    "Por favor, vaya al ": "Por favor, ve al ",
    "Ve al armario de almacenamiento y encuentre": "Ve al armario de almacenamiento y encuentra",
    "Vayan al ": "Ve al ",
    "Vayan a ": "Ve a ",
    "Vayan y ": "Ve y ",
    "Vaya al ": "Ve al ",
    "Vaya a ": "Ve a ",
}

CLEAN_LINE_KEYS = {
    "Headhunters_RetrieveCargo_Multi_CrimBase_H_desc_001",
    "VendingMachine_Puzzle_Restock_LongDescription",
    "mg_ruto_planetcollect_body_obj_long_01",
}


def update(path: Path) -> int:
    raw = path.read_bytes()
    has_bom = raw.startswith(b"\xef\xbb\xbf")
    text = raw.decode("utf-8-sig")
    total = 0
    for source, target in REPLACEMENTS.items():
        count = text.count(source)
        text = text.replace(source, target)
        total += count
    for key in CLEAN_LINE_KEYS:
        text = re.sub(
            rf"(?m)^({re.escape(key)}(?:,P)?=.*?)[ \t]+(?=\r?$)",
            r"\1",
            text,
        )
    path.write_bytes((b"\xef\xbb\xbf" if has_bom else b"") + text.encode("utf-8"))
    print(f"{path}: {total} imperativos corregidos.")
    return total


def main() -> int:
    if len(sys.argv) < 2:
        raise SystemExit("Uso: python herramientas/corregir_imperativos.py GLOBAL_ES [GLOBAL_ES...]")
    for argument in sys.argv[1:]:
        update(Path(argument))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
