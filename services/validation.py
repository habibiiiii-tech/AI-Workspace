"""Regeln für gespeicherte Eingaben, unabhängig von Streamlit."""

PROJECT_CATEGORIES = (
    "Allgemein",
    "Investment",
    "Beruf & Business",
    "Lernen & Wissen",
    "Technologie",
    "Privat",
    "Sonstiges",
)
KNOWLEDGE_CATEGORIES = (
    "Allgemein",
    "Investment",
    "Beruf",
    "Technologie",
    "Lernen",
    "Sonstiges",
)
RESEARCH_TYPES = (
    "Allgemeine Recherche",
    "Unternehmensanalyse",
    "Marktanalyse",
    "Datenanalyse",
    "Dokumentenanalyse",
    "Vergleichsanalyse",
)
THEMES = ("Hell", "Dunkel")
STATUSES = ("Geplant", "In Bearbeitung", "Abgeschlossen")
LIMITS = {
    "Projektname": 150,
    "Projektbeschreibung": 5000,
    "Chattitel": 150,
    "Nachricht": 20000,
    "Titel": 150,
    "Inhalt": 100000,
    "Thema": 500,
    "Fragestellung und Ziel": 5000,
    "Benutzername": 80,
}


class ValidationError(ValueError):
    """Eine verständliche Meldung, die direkt angezeigt werden kann."""


def text(field, value, *, optional=False, trim=False):
    if not isinstance(value, str):
        raise ValidationError(f"{field} muss Text sein.")
    if optional and value == "":
        return value
    if not value.strip():
        raise ValidationError(f"Bitte fülle das Feld „{field}“ aus.")
    if trim:
        value = value.strip()
    limit = LIMITS[field]
    if len(value) > limit:
        raise ValidationError(
            f"{field} darf höchstens {limit} Zeichen enthalten (aktuell {len(value)})."
        )
    return value


def choice(field, value, options):
    if value not in options:
        raise ValidationError(
            f"Ungültige Auswahl für „{field}“. Bitte wähle einen Eintrag aus der Liste."
        )
    return value
