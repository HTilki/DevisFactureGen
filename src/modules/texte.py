"""Nettoyage des chaînes pour les polices coeur de fpdf 1.7.2 (latin-1 uniquement)."""

import unicodedata

# Caractères courants issus d'un copier-coller (Word, web) qui n'existent pas en latin-1.
_SUBSTITUTIONS = {
    "’": "'",  # apostrophe courbe
    "‘": "'",
    "“": '"',
    "”": '"',
    "–": "-",  # tiret demi-cadratin
    "—": "-",
    "…": "...",
    " ": " ",  # espace insécable
    " ": " ",  # espace fine insécable
    "€": "EUR",
    "−": "-",
}


def encoder_winansi(texte: str) -> str:
    """Convertit un texte pour les polices coeur, que le PDF déclare en WinAnsi (cp1252).

    fpdf écrit le document en latin-1 : les caractères propres à cp1252 (œ, Œ, €, ’, –...)
    sont donc remplacés par le caractère latin-1 de même octet. Ce qui n'existe pas en
    cp1252 devient "?". La fonction est idempotente, car fpdf normalise parfois deux fois.
    """
    texte = unicodedata.normalize("NFC", texte)
    texte = texte.replace("\u202f", "\xa0").replace("\u2212", "-")
    return "".join(
        c if ord(c) < 256 else c.encode("cp1252", "replace").decode("latin-1")
        for c in texte
    )


def assainir_latin1(valeur: object) -> str:
    """Rend une valeur imprimable par fpdf 1.7.2, sans jamais lever d'exception."""
    if valeur is None:
        return ""
    texte = str(valeur).strip()
    for source, cible in _SUBSTITUTIONS.items():
        texte = texte.replace(source, cible)
    return encoder_winansi(texte)
