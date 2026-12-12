"""Contrôles bloquants des articles de la collection Veille (ADR-042), publiés sans relecture.

    python scripts/verifier_curation.py      code 1 et un message par écart, code 0 si tout passe

Chaque article est un paquet de page : site/content/revue/veille/<slug>/ avec index.md, linkedin.yaml,
un visuel linkedin.png, .gif ou .pdf, et apercu.png. Les paquets en brouillon (draft: true) sont ignorés.
Bibliothèque standard seule : le front matter est lu par un sous-ensemble de YAML suffisant pour ces fichiers.
"""

from __future__ import annotations

import os
import re
import struct
import sys

DEPOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
VEILLE = os.path.join(DEPOT, "site", "content", "revue", "veille")
CONTENU = os.path.join(DEPOT, "site", "content")

MOTS_MIN, MOTS_MAX = 500, 1000
DESCRIPTION_MAX = 155
CITATION_MOTS_MAX, CITATIONS_MAX = 30, 2
INTERTITRE_MOTS_MAX = 8
TICS_MAX = 2
PAGE_MOTS_MAX = 20
PAGES_MIN, PAGES_MAX = 3, 6  # pages de contenu du carrousel, hors couverture et page finale : 5 à 8 pages en tout
GIF_MAX, PDF_MAX = 3 * 1024 * 1024, 10 * 1024 * 1024
CHAMPS_OBLIGATOIRES = ("title", "date", "description", "programme", "date_arret_recherches", "veille_note", "sources",
                       "licence", "statut", "version")
CHAMPS_INTERDITS = ("usage_ia", "controles")
PROGRAMMES = ("H1", "C1", "T1", "transversal")
FORMATS = {"illustration": ("linkedin.png", (1200, 1200)), "gif": ("linkedin.gif", (1080, 1080)), "carrousel": ("linkedin.pdf", None)}
APERCU = (1200, 630)
OPINION = ("à notre sens", "à mon sens", "nous pensons", "nous paraît", "nous semble", "selon nous", "nous estimons",
           "à notre avis", "il nous semble", "selon moi", "à mon avis", "à mon estime", "à nos yeux", "nous considérons",
           "nous jugeons", "il faut", "il convient de", "je pense", "j'estime", "je crois")
# Mention de l'usage de l'IA dans le texte publié (décision de Florian du 2026-12-12, ADR-042) ; parler d'un modèle
# comme sujet d'un article reste permis.
MENTION_IA = re.compile(r"\b(?:rédigée?s?|écrite?s?|générée?s?|produite?s?|traduite?s?)\s+(?:automatiquement\s+)?"
                        r"(?:par|avec|à l['’]aide d['’e]\s*\w*)\s+(?:une\s+|un\s+|l['’]\s*)?"
                        r"(?:IA|intelligence artificielle|Claude|ChatGPT|GPT|modèle de langage|LLM)\b", re.IGNORECASE)
DEBUTS_INTERDITS = ("ce que", "ce qui", "pourquoi", "comment")
INTERTITRES_GENERIQUES = ("contexte", "analyse", "les éléments à retenir", "pour situer", "sources", "en résumé", "conclusion",
                          "ce qui s'est passé")
# Tics de la charte éditoriale (docs/charte-editoriale.md, « Tics d'écriture à proscrire ») détectables mot à mot.
TICS = ("profondément", "fondamentalement", "remarquablement", "écosystème", "paysage", "paradigme", "synergie", "tirer parti",
        "robuste", "plonger dans", "il est intéressant de noter", "il convient de souligner", "en conclusion", "pour résumer",
        "malgré ces défis")
ESPACES = str.maketrans({" ": " ", " ": " ", " ": " "})


# --- Lecture : sous-ensemble de YAML ------------------------------------------------------------------
def _scalaire(v: str):
    v = v.strip()
    if len(v) >= 2 and v[0] == v[-1] and v[0] in "\"'":
        return v[1:-1].replace('\\"', '"') if v[0] == '"' else v[1:-1].replace("''", "'")
    if v.startswith("[") and v.endswith("]"):
        return [_scalaire(x) for x in v[1:-1].split(",") if x.strip()]
    if v.lower() in ("true", "false"):
        return v.lower() == "true"
    return v


def _cle_valeur(ligne: str):
    m = re.match(r"^([A-Za-z_][\w-]*):(?:\s+(.*))?$", ligne)
    return (m.group(1), m.group(2) or "") if m else (None, None)


def lire_yaml(texte: str) -> dict:
    """Clés de premier niveau : scalaires, listes en ligne, blocs « | », listes de scalaires ou de dictionnaires."""
    lignes = texte.replace("\r\n", "\n").split("\n")
    donnees: dict = {}
    i = 0
    while i < len(lignes):
        ligne = lignes[i]
        if not ligne.strip() or ligne.lstrip().startswith("#") or ligne.startswith(" "):
            i += 1
            continue
        cle, valeur = _cle_valeur(ligne)
        i += 1
        if cle is None:
            continue
        if re.fullmatch(r"[|>][+-]?", valeur.strip()):
            # Bloc littéral (|) ou replié (>), avec indicateur de fin facultatif (- retire le saut final).
            bloc = []
            while i < len(lignes) and (lignes[i].startswith(" ") or not lignes[i].strip()):
                bloc.append(lignes[i][2:] if lignes[i].startswith("  ") else lignes[i].strip())
                i += 1
            if valeur.strip()[0] == ">":
                texte_bloc = " ".join(l.strip() for l in bloc if l.strip())
            else:
                texte_bloc = "\n".join(bloc).rstrip("\n")
            donnees[cle] = texte_bloc if valeur.strip().endswith("-") else texte_bloc + "\n"
        elif valeur.strip():
            donnees[cle] = _scalaire(valeur)
        else:
            elements: list = []
            while i < len(lignes) and (lignes[i].startswith(" ") or not lignes[i].strip()):
                l = lignes[i]
                i += 1
                if not l.strip():
                    continue
                contenu = l.strip()
                if contenu.startswith("- "):
                    reste = contenu[2:]
                    k, v = _cle_valeur(reste)
                    if k is not None:
                        elements.append({k: _scalaire(v)})
                    else:
                        elements.append(_scalaire(reste))
                elif elements and isinstance(elements[-1], dict):
                    k, v = _cle_valeur(contenu)
                    if k is not None:
                        elements[-1][k] = _scalaire(v)
            donnees[cle] = elements
    return donnees


def lire_front_matter(texte: str) -> tuple[dict, str]:
    texte = texte.lstrip("﻿").replace("\r\n", "\n")
    m = re.match(r"^---\n(.*?)\n---\n?(.*)$", texte, re.DOTALL)
    if not m:
        return {}, texte
    return lire_yaml(m.group(1)), m.group(2)


# --- Mesures sur le texte ------------------------------------------------------------------------------
def _sans_markdown(texte: str) -> str:
    texte = re.sub(r"!\[[^\]]*\]\([^)]*\)", " ", texte)
    texte = re.sub(r"\[([^\]]*)\]\([^)]*\)", r"\1", texte)
    texte = re.sub(r"<[^>]+>", " ", texte)
    return texte.translate(ESPACES)


def compter_mots(texte: str) -> int:
    return len(re.findall(r"[\w’'-]+", _sans_markdown(texte), re.UNICODE))


def intertitres(corps: str, niveau: str = "#{2,3}") -> list[str]:
    return [m.group(1).strip().translate(ESPACES) for m in re.finditer(rf"^{niveau}\s+(.+?)\s*(?:\{{[^}}]*\}})?\s*$", corps, re.MULTILINE)]


def _paragraphes(corps: str) -> str:
    return "\n".join(l for l in corps.split("\n") if not re.match(r"^#{1,6}\s", l))


def _a_du_je(texte: str) -> bool:
    return bool(re.search(r"(?<![\w])(je|j['’])(?![\w-])|(?<![\w])j['’]\w", texte.translate(ESPACES), re.IGNORECASE))


def _opinion(texte: str) -> list[str]:
    bas = texte.translate(ESPACES).lower().replace("’", "'")
    return [o for o in OPINION if re.search(r"(?<!\w)" + re.escape(o) + r"(?!\w)", bas)]


CONDITIONNEL = re.compile(r"\b(?:aurai(?:t|ent)|serai(?:t|ent))\b|selon (?:des|nos|plusieurs) (?:sources|informations)"
                          r"|de sources? proches?|selon la rumeur", re.IGNORECASE)


def conditionnels(texte: str) -> list[str]:
    """Faits rapportés au conditionnel ou sur sources anonymes : non confirmés, donc refusés sans relecture."""
    return [m.group(0) for m in CONDITIONNEL.finditer(texte)]


def extraire_citations(corps: str) -> list[str]:
    """Citations du corps : guillemets français, anglais ou droits, et paragraphes en bloc de citation (>)."""
    texte = re.sub(r"```.*?```|`[^`\n]*`", " ", corps.translate(ESPACES), flags=re.DOTALL)
    citations = re.findall(r"«(.*?)»", texte, re.DOTALL)
    citations += re.findall(r"“(.*?)”", texte, re.DOTALL)
    citations += re.findall(r'"([^"\n]+)"', texte)
    bloc: list[str] = []
    for ligne in texte.split("\n") + [""]:
        if ligne.lstrip().startswith(">"):
            bloc.append(ligne.lstrip()[1:].strip())
        elif bloc:
            citations.append(" ".join(bloc))
            bloc = []
    return citations


def controler_texte(texte: str, nom: str, je_admis: bool = False) -> list[str]:
    """Contrôles de voix communs au corps, au titre, à la description, au visuel et au post : pas de « je » (sauf
    dans le post, au nom de Florian), pas de marqueur d'opinion, pas de conditionnel, pas de mention de l'IA."""
    erreurs = []
    for m in MENTION_IA.finditer(texte):
        erreurs.append(f"{nom} : mention de l'usage de l'IA « {m.group(0)} » (interdite, ADR-042)")
    if not je_admis and _a_du_je(texte):
        erreurs.append(f"{nom} : « je » interdit (article au « nous », sans opinion)")
    for o in _opinion(texte):
        erreurs.append(f"{nom} : marqueur d'opinion « {o} »")
    for c in conditionnels(texte):
        erreurs.append(f"{nom} : fait au conditionnel ou de source anonyme « {c} » (retirer ou confirmer à la source)")
    return erreurs


# --- Médias --------------------------------------------------------------------------------------------
def dimensions(chemin: str) -> tuple[int, int] | None:
    with open(chemin, "rb") as f:
        tete = f.read(32)
    if tete.startswith(b"\x89PNG\r\n\x1a\n") and tete[12:16] == b"IHDR":
        return struct.unpack(">II", tete[16:24])
    if tete[:6] in (b"GIF87a", b"GIF89a"):
        return struct.unpack("<HH", tete[6:10])
    return None


def pages_pdf(chemin: str) -> int:
    with open(chemin, "rb") as f:
        return len(re.findall(rb"/Type\s*/Page(?!s)", f.read()))


def _verifier_medias(dossier: str, linkedin: dict) -> list[str]:
    erreurs = []
    apercu = os.path.join(dossier, "apercu.png")
    if not os.path.isfile(apercu):
        erreurs.append("apercu.png manquant (image de partage, 1200 × 630)")
    elif dimensions(apercu) != APERCU:
        erreurs.append(f"apercu.png : {dimensions(apercu)} au lieu de 1200 × 630")
    visuels = [n for n in ("linkedin.png", "linkedin.gif", "linkedin.pdf") if os.path.isfile(os.path.join(dossier, n))]
    if len(visuels) != 1:
        erreurs.append(f"un seul visuel linkedin.* attendu, trouvé : {visuels or 'aucun'}")
        return erreurs
    nom = visuels[0]
    chemin = os.path.join(dossier, nom)
    fmt = linkedin.get("format")
    if fmt not in FORMATS:
        erreurs.append(f"linkedin.yaml : format « {fmt} » inconnu (illustration, gif ou carrousel)")
        return erreurs
    attendu, taille = FORMATS[fmt]
    if nom != attendu:
        erreurs.append(f"linkedin.yaml : format « {fmt} » mais visuel {nom} (attendu : {attendu})")
        return erreurs
    if taille and dimensions(chemin) != taille:
        erreurs.append(f"{nom} : {dimensions(chemin)} au lieu de {taille[0]} × {taille[1]}")
    poids = os.path.getsize(chemin)
    if nom.endswith(".gif") and poids > GIF_MAX:
        erreurs.append(f"{nom} : {poids} octets, plus de 3 Mo")
    if nom.endswith(".pdf"):
        if poids > PDF_MAX:
            erreurs.append(f"{nom} : {poids} octets, plus de 10 Mo")
        attendues = len(linkedin.get("pages") or []) + 2
        if pages_pdf(chemin) != attendues:
            erreurs.append(f"{nom} : {pages_pdf(chemin)} page(s), {attendues} attendues (couverture, pages, fin)")
    return erreurs


def _verifier_linkedin(linkedin: dict) -> list[str]:
    erreurs = []
    for cle in ("format", "titre", "alt", "post"):
        if not linkedin.get(cle):
            erreurs.append(f"linkedin.yaml : champ « {cle} » manquant")
    fmt = linkedin.get("format")
    if fmt == "gif" and not linkedin.get("chiffre"):
        erreurs.append("linkedin.yaml : format gif sans « chiffre »")
    if fmt == "carrousel":
        pages = linkedin.get("pages") or []
        if not PAGES_MIN <= len(pages) <= PAGES_MAX:
            erreurs.append(f"linkedin.yaml : {len(pages)} pages de contenu, {PAGES_MIN} à {PAGES_MAX} attendues")
        for n, p in enumerate(pages, start=1):
            texte = p.get("texte", "") if isinstance(p, dict) else str(p)
            if compter_mots(texte) > PAGE_MOTS_MAX:
                erreurs.append(f"linkedin.yaml : page {n} de plus de 20 mots")
            if not isinstance(p, dict) or not p.get("source"):
                erreurs.append(f"linkedin.yaml : page {n} sans source")
    textes = [str(linkedin.get(c, "")) for c in ("titre", "alt", "chiffre")]
    textes += [p.get("texte", "") for p in linkedin.get("pages") or [] if isinstance(p, dict)]
    erreurs += controler_texte("\n".join(textes), "linkedin.yaml (texte du visuel)")
    erreurs += controler_texte(str(linkedin.get("post", "")), "linkedin.yaml (post)", je_admis=True)
    return erreurs


# --- Article -------------------------------------------------------------------------------------------
def _est_brouillon(front: dict) -> bool:
    return front.get("draft") is True


def lire_paquet(dossier: str) -> tuple[dict, str]:
    with open(os.path.join(dossier, "index.md"), encoding="utf-8") as f:
        return lire_front_matter(f.read())


def verifier_paquet(dossier: str, autres: list[dict]) -> list[str]:
    """Écarts d'un paquet ; `autres` : {"slug", "veille_note", "h2"} des autres articles de la collection."""
    if not os.path.isfile(os.path.join(dossier, "index.md")):
        return ["index.md manquant"]
    front, corps = lire_paquet(dossier)
    if _est_brouillon(front):
        return []
    erreurs = []
    slug = os.path.basename(os.path.normpath(dossier))
    if not 3 <= len(slug.split("-")) <= 6:
        erreurs.append(f"slug « {slug} » : 3 à 6 mots attendus")
    for champ in CHAMPS_OBLIGATOIRES:
        if not front.get(champ):
            erreurs.append(f"front matter : champ « {champ} » manquant ou vide")
    for champ in CHAMPS_INTERDITS:
        if champ in front:
            erreurs.append(f"front matter : champ « {champ} » interdit dans la collection Veille (ADR-042)")
    if front.get("programme") and front["programme"] not in PROGRAMMES:
        erreurs.append(f"front matter : programme « {front['programme']} » inconnu ({', '.join(PROGRAMMES)})")
    if len(str(front.get("description", ""))) > DESCRIPTION_MAX:
        erreurs.append(f"description de {len(str(front['description']))} caractères, {DESCRIPTION_MAX} au plus")
    if front.get("sources") and not (isinstance(front["sources"], list)
                                     and all(isinstance(x, dict) and x.get("url") for x in front["sources"])):
        erreurs.append("sources : liste attendue d'entrées avec titre, editeur, url et date")
    sources = front.get("sources") if isinstance(front.get("sources"), list) else []
    urls = {s.get("url") for s in sources if isinstance(s, dict)}
    for n, s in enumerate(sources, start=1):
        if not isinstance(s, dict) or not all(s.get(k) for k in ("titre", "url", "date")):
            erreurs.append(f"source {n} : titre, url et date attendus")

    texte = _paragraphes(corps)
    mots = compter_mots(texte)
    if not MOTS_MIN <= mots <= MOTS_MAX:
        erreurs.append(f"{mots} mots, {MOTS_MIN} à {MOTS_MAX} attendus")
    erreurs += controler_texte(corps, "texte")
    entete = f"{front.get('title', '')}\n{front.get('description', '')}"
    erreurs += controler_texte(entete, "titre ou description")
    if "jerlash" in entete.lower():
        erreurs.append("titre ou description : « jerlash » ne doit pas apparaître (le suffixe du site est ajouté par le gabarit)")
    if "jerlash" in corps.lower():
        erreurs.append("texte : « jerlash » ne doit pas apparaître dans le corps (lien implicite)")
    for url in re.findall(r"\]\((https?://[^)\s]+)\)|<(https?://[^>\s]+)>", corps):
        u = url[0] or url[1]
        if u not in urls:
            erreurs.append(f"lien {u} absent du champ sources")

    citations = extraire_citations(corps)
    for c in citations:
        if compter_mots(c) > CITATION_MOTS_MAX:
            erreurs.append(f"citation de {compter_mots(c)} mots, {CITATION_MOTS_MAX} au plus")
    if len(citations) > CITATIONS_MAX:
        erreurs.append(f"{len(citations)} citations, {CITATIONS_MAX} au plus")

    h2_autres = {h.lower() for a in autres for h in a.get("h2", [])}
    for titre in intertitres(corps):
        bas = titre.lower().strip()
        if bas.startswith(DEBUTS_INTERDITS):
            erreurs.append(f"intertitre « {titre} » : pas de titre en « Ce que », « Ce qui », « Pourquoi », « Comment »")
        if bas.endswith("?"):
            erreurs.append(f"intertitre « {titre} » : pas de question")
        if bas.rstrip(" ?:.") in INTERTITRES_GENERIQUES:
            erreurs.append(f"intertitre « {titre} » : intitulé générique")
        if compter_mots(titre) > INTERTITRE_MOTS_MAX:
            erreurs.append(f"intertitre « {titre} » : plus de {INTERTITRE_MOTS_MAX} mots")
    for titre in intertitres(corps, "##"):
        if titre.lower() in h2_autres:
            erreurs.append(f"intertitre « {titre} » déjà utilisé dans un autre article de la collection")

    bas = texte.translate(ESPACES).lower()
    tics = [t for t in TICS for _ in re.finditer(rf"(?<!\w){re.escape(t)}", bas)]
    if len(tics) > TICS_MAX:
        erreurs.append(f"{len(tics)} tics d'écriture de la charte ({', '.join(sorted(set(tics)))}), {TICS_MAX} au plus")

    if front.get("veille_note") and front["veille_note"] in {a.get("veille_note") for a in autres}:
        erreurs.append(f"veille_note « {front['veille_note']} » déjà traitée par un autre article")

    chemin_yaml = os.path.join(dossier, "linkedin.yaml")
    if not os.path.isfile(chemin_yaml):
        erreurs.append("linkedin.yaml manquant")
        linkedin = {}
    else:
        with open(chemin_yaml, encoding="utf-8") as f:
            linkedin = lire_yaml(f.read())
        erreurs += _verifier_linkedin(linkedin)
    erreurs += _verifier_medias(dossier, linkedin)
    return erreurs


def _slugs_existants(contenu: str, exclure: str) -> set[str]:
    slugs = set()
    exclure = os.path.normpath(exclure)
    for racine, dossiers, fichiers in os.walk(contenu):
        if os.path.normpath(racine).startswith(exclure):
            continue
        slugs.update(d for d in dossiers if os.path.normpath(os.path.join(racine, d)) != exclure)
        slugs.update(re.sub(r"(\.en)?\.md$", "", f) for f in fichiers if f.endswith(".md") and not f.startswith("_index"))
    return slugs


FICHIERS_PAQUET = {"index.md": 200 * 1024, "linkedin.yaml": 50 * 1024, "linkedin.png": 5 * 1024 * 1024,
                   "apercu.png": 5 * 1024 * 1024, "linkedin.gif": GIF_MAX, "linkedin.pdf": PDF_MAX}


def verifier_contenu_dossier(dossier: str) -> list[str]:
    """Gabarit d'un paquet, brouillon compris : index.md présent, seulement les fichiers attendus, en fichiers
    ordinaires, sous leur poids maximal. Hugo publie toute ressource d'un paquet : rien d'autre n'y entre."""
    erreurs = []
    noms = sorted(os.listdir(dossier))
    if "index.md" not in noms:
        erreurs.append("index.md manquant (dossier non vérifié, publié tel quel par Hugo)")
    for nom in noms:
        chemin = os.path.join(dossier, nom)
        if nom not in FICHIERS_PAQUET:
            erreurs.append(f"fichier ou dossier inattendu « {nom} » (admis : {', '.join(sorted(FICHIERS_PAQUET))})")
        elif os.path.islink(chemin) or not os.path.isfile(chemin):
            erreurs.append(f"« {nom} » n'est pas un fichier ordinaire")
        elif os.path.getsize(chemin) > FICHIERS_PAQUET[nom]:
            erreurs.append(f"« {nom} » : poids de {os.path.getsize(chemin)} octets, {FICHIERS_PAQUET[nom]} au plus")
    return erreurs


def verifier_collection(racine: str, contenu: str) -> list[str]:
    if not os.path.isdir(racine):
        return []
    articles = []
    gabarit = []
    for nom in sorted(os.listdir(racine)):
        dossier = os.path.join(racine, nom)
        if not os.path.isdir(dossier):
            if not nom.startswith("_index"):
                gabarit.append(f"{nom} : fichier inattendu à la racine de la collection")
            continue
        gabarit += [f"{nom} : {e}" for e in verifier_contenu_dossier(dossier)]
        if not os.path.isfile(os.path.join(dossier, "index.md")):
            continue
        front, corps = lire_paquet(dossier)
        if _est_brouillon(front):
            continue
        articles.append({"slug": nom, "dossier": dossier, "veille_note": front.get("veille_note"), "h2": intertitres(corps, "##")})
    existants = _slugs_existants(contenu, racine)
    erreurs = gabarit
    for a in articles:
        autres = [b for b in articles if b is not a]
        erreurs += [f"{a['slug']} : {e}" for e in verifier_paquet(a["dossier"], autres)]
        if a["slug"] in existants:
            erreurs.append(f"{a['slug']} : slug déjà utilisé ailleurs dans le site")
    return erreurs


def main(argv=None) -> int:
    if hasattr(sys.stdout, "reconfigure"):
        sys.stdout.reconfigure(encoding="utf-8", errors="replace")
    erreurs = verifier_collection(VEILLE, CONTENU)
    nombre = len([d for d in os.listdir(VEILLE) if os.path.isdir(os.path.join(VEILLE, d))]) if os.path.isdir(VEILLE) else 0
    for e in erreurs:
        print(f"    {e}")
    print(f"{nombre} article(s), {len(erreurs)} écart(s)" if erreurs else f"{nombre} article(s), aucun écart")
    return 1 if erreurs else 0


if __name__ == "__main__":
    sys.exit(main())
