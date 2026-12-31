"""Prépare une mise à jour : recopie les dll et réécrit versions.txt.

Exemple : python3 publier.py Mods/Minefy.dll 1.3.0 /chemin/Minefy.dll "Nouvel écran d'accueil"
Ensuite : git add -A, git commit, git push. Les joueurs la reçoivent au prochain lancement du jeu.
La version doit être la même que la version d'assembly de la dll, et toujours plus grande qu'avant.
"""
import hashlib, pathlib, shutil, sys
ICI = pathlib.Path(__file__).parent
LISTE = ICI / "versions.txt"
ENTETE = "# fichier | version | sha256 | nouveautés   (écrit par publier.py)\n"

def publier(nom, version, source, texte):
    dossier, fichier = nom.split("/")
    assert dossier in ("Mods", "Plugins", "UserLibs") and fichier.endswith(".dll"), "chemin refusé"
    assert len(version.split(".")) == 3 and "|" not in texte
    lignes = {}
    if LISTE.exists():
        for l in LISTE.read_text(encoding="utf-8").splitlines():
            if l and not l.startswith("#"): lignes[l.split("|")[0]] = l
    if nom in lignes:
        avant = lignes[nom].split("|")[1]
        assert tuple(map(int, version.split("."))) > tuple(map(int, avant.split("."))), f"la version doit dépasser {avant}"
    donnees = pathlib.Path(source).read_bytes()
    but = ICI / "fichiers" / nom
    but.parent.mkdir(parents=True, exist_ok=True)
    but.write_bytes(donnees)
    lignes[nom] = "|".join((nom, version, hashlib.sha256(donnees).hexdigest(), texte))
    LISTE.write_text(ENTETE + "\n".join(lignes[k] for k in sorted(lignes)) + "\n", encoding="utf-8")

if __name__ == "__main__":
    publier(*sys.argv[1:5])
