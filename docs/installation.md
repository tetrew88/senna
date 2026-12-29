# Installation

[Sommaire](README.md)

## Ce qu'il faut

| Besoin | Pourquoi |
| --- | --- |
| Python **3.12 ou plus récent** | le core utilise une fonction de Python 3.12 pour supprimer un dossier |
| `psutil` | lire les informations de l'ordinateur et des programmes |
| `babel` | écrire les dates et les durées en français |
| `cryptography` | chiffrer les messages et les fichiers |
| `PySide6-Essentials` | facultatif : ouvrir des fenêtres, voir [Interface graphique](#interface-graphique) |
| `tzdata` | seulement sur Windows : la liste des fuseaux horaires, que Windows ne fournit pas à Python |

Pour connaître ta version de Python :

```bash
python3 --version    # Linux, macOS, Raspberry Pi
python --version     # Windows
```

## Pourquoi un environnement virtuel ?

Un environnement virtuel est un dossier (`.venv`) qui contient les bibliothèques d'un seul projet. Les bibliothèques de senna ne se mélangent pas avec celles des autres programmes. Sur un Raspberry Pi récent, `pip` refuse d'ailleurs d'installer une bibliothèque en dehors d'un environnement virtuel.

## Windows

Dans un terminal (PowerShell ou invite de commandes) :

```bat
git clone https://github.com/tetrew88/senna.git
cd senna
python -m venv .venv
.venv\Scripts\python -m pip install psutil babel cryptography tzdata
```

## Linux et Raspberry Pi

```bash
sudo apt update
sudo apt install git python3-venv
git clone https://github.com/tetrew88/senna.git
cd senna
python3 -m venv .venv
.venv/bin/python -m pip install psutil babel cryptography
```

> **Raspberry Pi :** la version « Trixie » (Debian 13) de Raspberry Pi OS contient Python 3.13. La version précédente, « Bookworm » (Debian 12), contient Python 3.11 : elle est trop ancienne.

## macOS

```bash
git clone https://github.com/tetrew88/senna.git
cd senna
python3 -m venv .venv
.venv/bin/python -m pip install psutil babel cryptography
```

## Interface graphique

Pour ouvrir des fenêtres, ajoute Qt (environ 85 Mo à télécharger, 250 Mo une fois installé) :

```bash
.venv/bin/python -m pip install PySide6-Essentials        # Linux, macOS, Raspberry Pi
.venv\Scripts\python -m pip install PySide6-Essentials    # Windows
```

Sur un Raspberry Pi, le système doit être en 64 bits : `uname -m` affiche alors `aarch64`. Sur macOS, il faut la version 14 ou plus récente. Une machine sans écran n'en a besoin que pour montrer ses applis [dans un navigateur](core/web.md).

## Vérifier l'installation

Depuis le dossier de senna, avec le Python de `.venv` :

```bash
.venv/bin/python -c "from classes.registries.classRegistry import ClassRegistry; print(ClassRegistry().classesCount, 'classes')"
```

Sur Windows, remplace `.venv/bin/python` par `.venv\Scripts\python`. Si un nombre de classes s'affiche, senna est prêt.

## Utiliser senna depuis ton programme

Python doit savoir où se trouve le dossier de senna, celui qui contient `globalValues` et `classes`. Il y a deux solutions.

**1. Mettre ton programme à la racine du dossier de senna.** C'est le plus simple : Python cherche toujours à côté du fichier qu'il lance.

**2. Donner le chemin de senna à Python**, si ton programme est ailleurs :

```bash
PYTHONPATH=/chemin/vers/senna /chemin/vers/senna/.venv/bin/python mon_programme.py
```

Sur Windows, dans PowerShell :

```powershell
$env:PYTHONPATH = "C:\chemin\vers\senna"
C:\chemin\vers\senna\.venv\Scripts\python mon_programme.py
```

> Une [application](guide/creer-une-application.md) n'a pas besoin de cela : senna s'en occupe quand il la lance.

## Mettre à jour

```bash
git pull
```

Si plusieurs machines communiquent, mets-les **toutes** à jour : elles doivent parler le même langage, donc avoir la même version de senna.

## Ce que senna écrit sur ta machine

senna n'écrit rien pendant l'installation. Plus tard, un dossier `.senna` peut apparaître dans ton dossier personnel :

| Fichier | Contenu | Créé quand |
| --- | --- | --- |
| `.senna/users/` | les [comptes des utilisateurs](core/utilisateurs.md), chiffrés, et leur clé | tu crées le premier compte |
| `.senna/secret.key` | la [clé secrète](core/securite.md) partagée par tes programmes | un programme crée la clé |
| `.senna/applicationAuthorizations.json` | les [applications](core/applications.md) que tu as autorisées | tu autorises une application |

Ce dossier est en dehors du code : il ne peut pas partir sur GitHub par erreur.

Suite : [Premiers pas](premiers-pas.md)
