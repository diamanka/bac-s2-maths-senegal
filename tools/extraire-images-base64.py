#!/usr/bin/env python3
"""Sort les images PNG/JPEG/WebP/GIF encodées en base64 des pages HTML.

Les pages de sujets et de corrigés embarquent parfois des documents scannés
directement en base64 (jusqu'à plus de 1 Mo de HTML pour un seul sujet).
Chaque data URI est décodé dans un fichier image voisin, puis remplacé par
son nom de fichier ; la balise <img> reçoit loading="lazy" et
decoding="async" si elle n'a pas déjà un attribut loading.

Le script est idempotent : relancé, il ne trouve plus de data URI.

Il ignore les pages dont le corps html est vérifié par empreinte sha256
(entrées « sujet » + « empreinte_corps » des JSON de tools/, contrôlées par
tools/synchroniser-annales.py pendant le déploiement Pages) : les modifier
fait échouer le déploiement.
"""
from __future__ import annotations

import base64
import binascii
import json
import re
import sys
from pathlib import Path

RACINE = Path(__file__).resolve().parent.parent
DATA_URI = re.compile(r'src="data:image/(png|jpeg|jpg|webp|gif);base64,([^"]+)"')

EXTENSIONS = {"png": "png", "jpeg": "jpg", "jpg": "jpg", "webp": "webp", "gif": "gif"}
MAGIES = {
    "png": b"\x89PNG\r\n\x1a\n",
    "jpg": b"\xff\xd8\xff",
    "gif": b"GIF8",
    "webp": b"RIFF",
}


def pages() -> list[Path]:
    return sorted(
        chemin
        for chemin in RACINE.rglob("*.html")
        if ".git" not in chemin.parts and chemin.is_file()
    )


def pages_protegees() -> set[str]:
    """Chemins (au format posix) des pages dont le corps est verrouille par empreinte."""
    protegees: set[str] = set()

    def parcourir(objet: object) -> None:
        if isinstance(objet, dict):
            verrouille = any(
                isinstance(cle, str) and ("sha256" in cle or "empreinte" in cle)
                for cle in objet
            )
            if verrouille:
                for cle, valeur in objet.items():
                    for candidat in (cle, valeur):
                        if isinstance(candidat, str) and candidat.endswith(".html"):
                            protegees.add(candidat.replace("\\", "/"))
            for valeur in objet.values():
                parcourir(valeur)
        elif isinstance(objet, list):
            for valeur in objet:
                parcourir(valeur)

    for fichier in sorted((RACINE / "tools").glob("*.json")):
        try:
            parcourir(json.loads(fichier.read_text(encoding="utf-8")))
        except (ValueError, OSError):
            continue
    return protegees


def traiter(chemin: Path) -> tuple[int, int]:
    texte = chemin.read_bytes().decode("utf-8")
    correspondances = list(DATA_URI.finditer(texte))
    if not correspondances:
        return 0, 0

    morceaux: list[str] = []
    debut = 0
    nombre = 0
    for indice, m in enumerate(correspondances, 1):
        format_source, donnees = m.group(1), m.group(2)
        extension = EXTENSIONS[format_source]
        try:
            octets = base64.b64decode(donnees, validate=True)
        except (binascii.Error, ValueError) as erreur:
            sys.exit(f"{chemin.relative_to(RACINE)} : image n°{indice} illisible ({erreur})")
        if not octets.startswith(MAGIES[extension]):
            sys.exit(f"{chemin.relative_to(RACINE)} : image n°{indice} n'est pas un {extension} valide")

        nom = f"{chemin.stem}-img{indice}.{extension}"
        (chemin.parent / nom).write_bytes(octets)
        nombre += 1

        morceaux.append(texte[debut:m.start()])
        avant = texte[max(0, m.start() - 300):m.start()]
        balise = avant.rsplit("<img", 1)[-1] if "<img" in avant else ""
        attributs = "" if "loading=" in balise else 'loading="lazy" decoding="async" '
        morceaux.append(f'{attributs}src="{nom}"')
        debut = m.end()
    morceaux.append(texte[debut:])
    chemin.write_bytes("".join(morceaux).encode("utf-8"))
    return nombre, nombre


def main() -> None:
    total = 0
    pages_touchees = 0
    protegees = pages_protegees()
    ignorees = 0
    for chemin in pages():
        if chemin.relative_to(RACINE).as_posix() in protegees:
            if DATA_URI.search(chemin.read_bytes().decode("utf-8", errors="ignore")):
                ignorees += 1
            continue
        avant = chemin.stat().st_size
        nombre, _ = traiter(chemin)
        if nombre:
            total += nombre
            pages_touchees += 1
            apres = chemin.stat().st_size
            print(f"{chemin.relative_to(RACINE)}: {nombre} image(s), {avant} -> {apres} octets")
    if ignorees:
        print(f"{ignorees} page(s) verrouillée(s) par empreinte ignorée(s) (vérifiées au déploiement).")
    if total == 0:
        print("Aucune image base64 à extraire.")
    else:
        print(f"Terminé : {total} image(s) extraite(s) dans {pages_touchees} page(s).")


if __name__ == "__main__":
    main()
