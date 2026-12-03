#!/usr/bin/env python3
"""Integra las cadenas nuevas de PTU 5.0.203.36261."""

from __future__ import annotations

from pathlib import Path
import sys


BP_PREFIX = "BP_MISSIONRWARD_NYX_Missionboard_"
ENGLISH_NAME_KEYS = {
    "NameBombRackLeft",
    "NameBombRackRight",
    "item_NameBMBRCK_S10_CRUS_30_S03_Left",
    "item_NameBMBRCK_S10_CRUS_30_S03_Right",
    "item_NameBMBRCK_S10_CRUS_Dual_S10_Left",
    "item_NameBMBRCK_S10_CRUS_Dual_S10_Right",
    "item_Name_cds_combat_light_helmet_01_06_03",
    "item_Name_cds_combat_light_helmet_01_06_04",
}

TRANSLATIONS = {
    "item_DescBMBRCK_S10_CRUS_30_S03_Left": (
        r"Tipo de objeto: Soporte de bombas \nFabricante: Crusader Industries\nTamaño: S3"
        r"\n\nDiseñado para el lado izquierdo de la Starlifter, este soporte puede alojar treinta bombas S5."
    ),
    "item_DescBMBRCK_S10_CRUS_30_S03_Right": (
        r"Tipo de objeto: Soporte de bombas \nFabricante: Crusader Industries\nTamaño: S3"
        r"\n\nDiseñado para el lado derecho de la Starlifter, este soporte puede alojar treinta bombas S5."
    ),
    "item_DescBMBRCK_S10_CRUS_Dual_S10_Left": (
        r"Tipo de objeto: Soporte de bombas \nFabricante: Crusader Industries\nTamaño: S10"
        r"\n\nDiseñado para el lado izquierdo de la Starlifter, este soporte puede alojar dos bombas S10."
    ),
    "item_DescBMBRCK_S10_CRUS_Dual_S10_Right": (
        r"Tipo de objeto: Soporte de bombas \nFabricante: Crusader Industries\nTamaño: S10"
        r"\n\nDiseñado para el lado derecho de la Starlifter, este soporte puede alojar dos bombas S10."
    ),
    "item_Desc_cds_combat_light_helmet_01_06_03": (
        r"Tipo de objeto: Armadura ligera\nReducción de daño: 20%\nRango térmico: -35 / 65 °C"
        r"\nProtección radiactiva: 26000 REM\nEliminación de radiación: 145.8 REM/s"
        r"\n\nEl casco Field Recon de CDS es la solución perfecta para el operador de combate que quiere algo más de protección sin comprometer su agilidad. La visera es compatible con la mira de RA."
        r"\n\nLa edición Covalex Spec. es negra y rojo carmesí con detalles gris metalizado."
    ),
    "item_Desc_cds_combat_light_helmet_01_06_04": (
        r"Tipo de objeto: Armadura ligera\nReducción de daño: 20%\nRango térmico: -35 / 65 °C"
        r"\nProtección radiactiva: 26000 REM\nEliminación de radiación: 145.8 REM/s"
        r"\n\nEl casco Field Recon de CDS es la solución perfecta para el operador de combate que quiere algo más de protección sin comprometer su agilidad. La visera es compatible con la mira de RA."
        r"\n\nEsta edición es gris oscuro con piezas decorativas de metal pulido."
    ),
}

GOLD_HORIZON_BASES = {
    "item_Desc_rrs_specialist_heavy_arms_04_02_01": "item_Desc_rrs_specialist_heavy_arms_04_01_01",
    "item_Desc_rrs_specialist_heavy_core_04_02_01": "item_Desc_rrs_specialist_heavy_core_04_01_01",
    "item_Desc_rrs_specialist_heavy_helmet_04_02_01": "item_Desc_rrs_specialist_heavy_helmet_04_01_01",
    "item_Desc_rrs_specialist_heavy_legs_04_02_01": "item_Desc_rrs_specialist_heavy_legs_04_01_01",
}

OLD_EDITION = (
    "La Edición Pyrotechnic Amalgamated fue creada específicamente para las labores "
    "mineras de la empresa en Pyro durante el siglo XXVI."
)
NEW_EDITION = (
    "La edición Gold Horizon fue creada específicamente para las operaciones de la "
    "empresa en Pyro durante el siglo XXVI."
)


def load(path: Path) -> tuple[list[str], dict[str, str], dict[str, int]]:
    lines = path.read_text(encoding="utf-8-sig").splitlines()
    values: dict[str, str] = {}
    indices: dict[str, int] = {}
    for index, line in enumerate(lines):
        if "=" not in line:
            continue
        raw_key, value = line.split("=", 1)
        key = raw_key.removesuffix(",P")
        values[key] = value
        indices[key] = index
    return lines, values, indices


def main() -> int:
    if len(sys.argv) != 3:
        raise SystemExit(
            "Uso: python herramientas/aplicar_ptu_5_0_203_36261.py GLOBAL_ES GLOBAL_EN"
        )
    spanish_path = Path(sys.argv[1])
    english_path = Path(sys.argv[2])
    lines, spanish, indices = load(spanish_path)
    _, english, _ = load(english_path)

    additions: dict[str, str] = {}
    for key, value in english.items():
        if key.startswith(BP_PREFIX) or key in ENGLISH_NAME_KEYS:
            if key not in spanish:
                additions[key] = value
    for key, value in TRANSLATIONS.items():
        if key not in spanish:
            additions[key] = value
    for key, base_key in GOLD_HORIZON_BASES.items():
        if key not in spanish:
            base = spanish[base_key]
            if OLD_EDITION not in base:
                raise SystemExit(f"No se encontró la edición base esperada en {base_key}")
            additions[key] = base.replace(OLD_EDITION, NEW_EDITION)

    expected_new = {
        key for key in english if key.startswith(BP_PREFIX) or key in ENGLISH_NAME_KEYS
    } | set(TRANSLATIONS) | set(GOLD_HORIZON_BASES)
    missing = sorted(key for key in expected_new if key not in spanish and key not in additions)
    if missing:
        raise SystemExit(f"Claves nuevas sin integrar: {missing}")

    for key in sorted(additions):
        lines.append(f"{key}={additions[key]}")

    delivery_key = "delivery_dropoff_short"
    delivery_value = r"Entregar ~mission(item) a ~mission(Destination|Target|Address)"
    if delivery_key not in indices:
        raise SystemExit(f"No existe {delivery_key}")
    raw_key = lines[indices[delivery_key]].split("=", 1)[0]
    lines[indices[delivery_key]] = f"{raw_key}={delivery_value}"

    raw = spanish_path.read_bytes()
    has_bom = raw.startswith(b"\xef\xbb\xbf")
    newline = "\r\n" if b"\r\n" in raw else "\n"
    payload = (newline.join(lines) + newline).encode("utf-8")
    spanish_path.write_bytes((b"\xef\xbb\xbf" if has_bom else b"") + payload)
    print(f"Añadidas {len(additions)} claves de PTU 5.0.203.36261 y actualizada {delivery_key}.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
