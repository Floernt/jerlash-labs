"""Garde-fou de chemin des PR de curation (ADR-042).

Une PR de curation n'est fusionnée automatiquement que si elle ne fait qu'ajouter de nouveaux paquets
d'articles dans la collection Veille : site/content/revue/veille/<slug>/, avec index.md et seulement les
fichiers attendus (linkedin.yaml, index.en.md, traduction anglaise : ADR-047), en fichiers ordinaires
(mode 100644). Aucune image (ADR-044). L'empreinte de la traduction est contrôlée par verifier_curation.py.
Toute modification, suppression, tout renommage, lien symbolique, autre nom ou autre chemin est refusé,
de même qu'un ajout dans un paquet déjà présent sur la base.

Usage : python scripts/curation/garde_chemins.py --base origin/main   (exit 1 si refus)
Bibliothèque standard seule : le script est aussi publié sur GitHub (fusion-publication.yml).
"""

from __future__ import annotations

import argparse
import re
import subprocess
import sys

COLLECTION = "site/content/revue/veille/"
MOTIF = re.compile(r"site/content/revue/veille/([a-z0-9]+(?:-[a-z0-9]+)*)/([a-z.]+)")
NOMS = {"index.md", "linkedin.yaml", "index.en.md"}  # aucune image (ADR-044) ; traduction anglaise (ADR-047)


def verifier_changements(lignes: list[str], existants: set[str]) -> list[str]:
    """Lignes de `git diff --raw --no-renames base...HEAD` ; `existants` : slugs déjà présents sur la base.

    Renvoie la liste des refus (vide si tout est admis)."""
    refus = []
    paquets: dict[str, set[str]] = {}
    for ligne in lignes:
        if not ligne.strip():
            continue
        meta, _, chemin = ligne.rstrip("\n").partition("\t")
        champs = meta.split()
        statut = champs[-1] if champs else "?"
        mode = champs[1] if len(champs) >= 2 else "?"
        if statut != "A":
            refus.append(f"{statut} refusé (seuls les ajouts sont admis) : {chemin}")
            continue
        if mode != "100644":
            refus.append(f"mode {mode} refusé (fichier ordinaire seulement) : {chemin}")
            continue
        m = MOTIF.fullmatch(chemin)
        if not m or m.group(2) not in NOMS:
            refus.append(f"chemin hors des fichiers admis d'un paquet de revue/veille : {chemin}")
            continue
        paquets.setdefault(m.group(1), set()).add(m.group(2))
    for slug, noms in sorted(paquets.items()):
        if slug in existants:
            refus.append(f"paquet déjà présent sur la base (ajout refusé) : {slug}")
        if "index.md" not in noms:
            refus.append(f"paquet sans index.md : {slug}")
    if not paquets and not refus:
        refus.append(f"aucun ajout dans {COLLECTION}")
    return refus


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    parser.add_argument("--base", default="origin/main")
    args = parser.parse_args()

    def git(*a: str) -> str:
        return subprocess.run(["git", *a], capture_output=True, text=True, encoding="utf-8", check=True).stdout

    base = git("merge-base", args.base, "HEAD").strip()
    sortie = git("diff", "--raw", "--no-renames", "--no-abbrev", f"{base}..HEAD")
    existants = {c.rstrip("/").rsplit("/", 1)[-1] for c in git("ls-tree", "-d", "--name-only", base, COLLECTION).split()}
    refus = verifier_changements(sortie.splitlines(), existants)
    for r in refus:
        print(f"REFUS : {r}")
    if not refus:
        print("Garde-fou : uniquement de nouveaux paquets dans revue/veille.")
    return 1 if refus else 0


if __name__ == "__main__":
    sys.exit(main())
