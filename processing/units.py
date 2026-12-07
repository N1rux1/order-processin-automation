FACTORS_TO_KG = {
    "kilogramo": 1,
    "kilogramos": 1,
    "libra": 0.4536,
    "libras": 0.4536,
    "quintal": 46,
    "quintales": 46,
    "tonelada": 1000,
    "toneladas": 1000
}

def convert_to_kg(quantity, unit):
    simplified_unit = unit.strip().lower()
    if simplified_unit not in FACTORS_TO_KG:
        raise ValueError(f"Unidad desconocida: {unit}")
    return quantity * FACTORS_TO_KG[simplified_unit]

