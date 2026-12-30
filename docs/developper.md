# Développer senna

[Sommaire](README.md)

Cette page est pour ceux qui modifient le core. Pour l'utiliser, lis plutôt l'[architecture](architecture.md).

## Le style du code

Le but est un code explicite, qu'un débutant peut lire.

- **Un fichier, une classe, le même nom** : `processMonitor.py` contient `ProcessMonitor`.
- Les classes sont en `PascalCase`, les attributs en `camelCase`, les méthodes en `snake_case`.
- Chaque classe commence par son **descripteur** : à quoi elle sert, ses mères, ses paramètres, ses attributs et ses méthodes.
- Chaque méthode a un petit texte : `method used for ...`, puis ce qu'elle renvoie.
- Les séparateurs des parties (`###Properties###`, `"""... methods"""`) sont gardés.
- Une valeur partagée ou utile à régler va dans le dossier `globalValues`, dans le fichier de son thème (`timeValues.py`, `networkValues.py`...), avec un commentaire. Dans une classe, l'import ne change jamais : `from globalValues import LE_NOM`. Un nouveau fichier de valeurs doit être ajouté dans `globalValues/__init__.py`.
- Le code et ses commentaires sont en anglais, cette documentation est en français.

## Les règles à respecter

| Règle | Pourquoi |
| --- | --- |
| Les méthodes des outils et des objets ne lèvent pas d'exception, elles renvoient une valeur d'échec | un problème ne doit pas arrêter un programme de la maison |
| Les outils ne créent pas d'event | ce sont les classes qui les utilisent qui décident |
| Rien de secret dans un event, une erreur ou un journal | ils peuvent être envoyés ou affichés |
| Les dates sont en UTC | voir l'[architecture](architecture.md#des-dates-en-utc) |
| Le code marche sur Windows, Linux, macOS et Raspberry Pi | les programmes sont installés sur plusieurs systèmes |
| Les noms et les paramètres existants restent stables | des applications et des mods s'appuient dessus |

## Ajouter une classe

```mermaid
flowchart TD
    a["1. Écrire la classe<br/>fille de MainClass, Tool, File..."] --> b["2. Écrire son descripteur"]
    b --> c["3. Écrire ses events et ses erreurs,<br/>si elle en a besoin"]
    c --> d["4. Écrire ses trois fichiers de tests"]
    d --> e["5. Lancer les tests"]
    e --> f["6. Générer la référence"]
```

Ce que `MainClass` fait déjà, et qu'il ne faut pas recopier : `__init_from_dict__`, `__init_from_json__`, `__init_from_bytes__`, `clone` et `diff`.

Deux méthodes servent à adapter le chargement d'un objet sauvegardé :

| Méthode | À réécrire quand |
| --- | --- |
| `get_restored_attributes_names` | un attribut ne doit pas être donné au `__init__`. Par exemple `filePath` : un fichier sauvegardé se recharge sans relire le disque |
| `restore_informations` | la classe doit remettre en place des informations sauvegardées |

Le [registre](core/registre.md) trouve la nouvelle classe tout seul.

## Les tests

Chaque classe a trois fichiers de tests, rangés comme elle :

| Dossier | Fin du nom | Vérifie |
| --- | --- | --- |
| `tests/unitarys` | `_u.py` | chaque méthode, une par une |
| `tests/functionnals` | `_f.py` | des situations réelles, du début à la fin |
| `tests/securitys` | `_s.py` | les mauvaises valeurs, le verrou, les secrets |

Les tests communs à plusieurs classes sont dans `tests/commons` : une nouvelle classe les reprend au lieu de les recopier. Les outils des tests (dossiers temporaires, faux réseau, exemples...) sont dans `tests/commons/testHelpers`. Le but est de couvrir 100 % des lignes.

```bash
pip install pytest coverage freezegun

# les tests d'une seule partie
python -m pytest tests/unitarys/classes/monitors

# tous les tests, avec la couverture : c'est long, il y en a plus de 200 000
bash runTest.sh
```

### Les tests sur GitHub

GitHub lance aussi tous les tests, sans rien occuper sur ta machine. Les résultats sont dans l'[onglet Actions](https://github.com/tetrew88/senna/actions) du dépôt.

| Fichier dans `.github/workflows` | Systèmes | Quand |
| --- | --- | --- |
| `tests.yml` | Linux, Linux ARM (la famille de processeur du Raspberry Pi) et Windows | à chaque push, sauf si seule la documentation a changé |
| `testsMacos.yml` | macOS | chaque lundi, car GitHub manque souvent de machines macOS |

Pour les lancer à la main : onglet **Actions**, choisir les tests à gauche, puis **Run workflow**.

## La documentation

Les pages de `docs/` sont écrites à la main, sauf celles de `docs/reference/` : elles sont générées depuis les descripteurs du code. Après un changement dans une classe :

```bash
python docs/generateReference.py
```

Les diagrammes sont écrits en [Mermaid](https://mermaid.js.org), que GitHub affiche directement.
