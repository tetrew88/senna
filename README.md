# senna

**senna** est le cœur (le « core ») commun à plusieurs programmes Python installés sur des ordinateurs et des Raspberry Pi qui travaillent ensemble : domotique, gestion de la maison, serveur multimédia...

Au lieu de réécrire les mêmes choses dans chaque programme, ils utilisent tous senna : lire un fichier, surveiller l'ordinateur, relancer un programme qui plante, parler à une autre machine en sécurité, lancer l'application d'un utilisateur.

**Pour comprendre le projet en quelques minutes, avec des schémas : [la présentation](docs/presentation.md).**

```mermaid
flowchart TB
    subgraph maison["Ta maison"]
        direction TB
        system["homeAutomationSystem<br/>gestion de la maison, centre du système"]
        engine["homeAutomationEngine<br/>domotique : commande les appareils"]
        media["homeAutomationMediaSystem<br/>fichiers, audio, jeux"]
        engine <-->|messages chiffrés| system
        media <-->|messages chiffrés| system
    end
    core(["senna : le core, installé avec chaque programme"])
    core -.-> system
    core -.-> engine
    core -.-> media
```

> Le core est le sujet de ce dépôt. Les programmes `homeAutomation...` sont ceux pour lesquels il est construit : ils n'en font pas partie.

## Ce que senna sait faire

| Partie | Exemples | Page |
| --- | --- | --- |
| Classes de base | sauvegarder, recharger, verrouiller et comparer un objet | [Classe de base](docs/core/classe-de-base.md) |
| Events et erreurs | décrire ce qui se passe, dans tous les programmes de la même façon | [Events et erreurs](docs/core/events-et-erreurs.md) |
| Fichiers et dossiers | texte, json, binaire, configuration, journaux (logs) | [Fichiers et dossiers](docs/core/fichiers-et-dossiers.md) |
| Temps | dates, durées, fuseaux horaires | [Outils et temps](docs/core/outils-et-temps.md) |
| Interface graphique | fenêtres, boutons, jauges, thèmes, écran tactile | [Interface graphique et tactile](docs/core/graphique.md), [Éléments graphiques](docs/core/elements-graphiques.md) |
| Accueil | applis, widgets, mods et réglages sur un écran, comme sur un téléphone | [Accueil et widgets](docs/core/accueil.md) |
| Notifications | des messages courts sur l'accueil, envoyés par une appli ou un scénario | [Notifications](docs/core/notifications.md) |
| Notes et minuteurs | le pense-bête, les courses, le calendrier et les minuteurs partagés de la maison | [Notes et minuteurs](docs/core/notes-et-minuteurs.md) |
| Sauvegardes | garder les choix d'une personne, revenir en arrière, les copier sur une autre machine | [Sauvegardes](docs/core/sauvegardes.md) |
| Mode enfant | un accueil simple, un temps d'écran et des heures pour chaque enfant | [Mode enfant](docs/core/mode-enfant.md) |
| Web | tout l'accueil et les applis dans un navigateur, sur un ordinateur ou un téléphone de la maison | [senna dans un navigateur](docs/core/web.md) |
| Système | processeur, RAM, disques, système d'exploitation | [Système](docs/core/systeme.md) |
| Programmes | lancer, arrêter, suspendre, retrouver un programme | [Programmes](docs/core/programmes.md) |
| Surveillance | être prévenu si un programme plante, si un disque est plein, si une machine ne répond plus | [Surveillance](docs/core/surveillance.md) |
| Réseau | envoyer des messages et des events entre machines, trouver les machines toutes seules | [Réseau](docs/core/reseau.md) |
| Bus | publier un event une fois, et prévenir toutes les classes abonnées, même sur un autre Raspberry Pi | [Les bus](docs/core/bus.md) |
| Interfaces | donner une interface à un système avec `enable()`, sur son écran ou dans un navigateur, avec un secours si elle plante | [Les interfaces d'un système](docs/core/interfaces.md) |
| Sécurité | clé secrète, chiffrement, fichiers chiffrés | [Sécurité](docs/core/securite.md) |
| Nouvelle machine | relier un Raspberry Pi avec un code, sans copier la clé secrète | [Ajouter un Raspberry Pi](docs/guide/ajouter-un-raspberry.md) |
| Comptes | se connecter, invités, habitants et administrateurs, les mêmes comptes sur toutes les machines | [Comptes des utilisateurs](docs/core/utilisateurs.md) |
| Personnes | l'âge, la famille et les préférences de chacun, lus seulement par les programmes autorisés | [Personnes](docs/core/personnes.md) |
| Autorisations | choisir ce que chaque personne peut faire, sur l'écran, dans le navigateur et par le réseau | [Autorisations](docs/core/autorisations.md) |
| Domotique | domicile, pièces, lampes, relais, capteurs, télécommandes | [Modifier un appareil](docs/core/modifier-un-appareil.md), [Référence](docs/reference/classes/domotique.md) |
| Historique des mesures | garder la température, l'humidité, la puissance... et les voir en courbes | [Historique des mesures](docs/core/historique.md) |
| Scénarios | des actions faites l'une après l'autre, lancées à la main, à une heure ou par un capteur | [Modifier un scénario](docs/core/modifier-un-scenario.md), [Référence](docs/reference/classes/scenarios.md) |
| Tâches programmées | faire une action chaque jour à la même heure, ou à intervalles réguliers | [Référence](docs/reference/classes/temps.md) |
| Registre | retrouver une classe par son nom, ajouter celles d'un mod | [Registre des classes](docs/core/registre.md) |
| Applications | autoriser, lancer et arrêter les applications des utilisateurs | [Applications](docs/core/applications.md) |
| Mods | compléter ou modifier un programme de senna, avec l'accord de l'utilisateur | [Mods](docs/core/mods.md) |

## Installation rapide

Il faut **Python 3.12 ou plus récent**. senna est prévu pour Windows, Linux, macOS et Raspberry Pi.

```bash
git clone https://github.com/tetrew88/senna.git
cd senna
python -m venv .venv
```

Puis, sur **Linux, macOS ou Raspberry Pi** :

```bash
.venv/bin/python -m pip install psutil babel cryptography
```

Ou, sur **Windows** :

```bat
.venv\Scripts\python -m pip install psutil babel cryptography tzdata
```

Les détails et les problèmes possibles sont dans la page [Installation](docs/installation.md).

## Premier exemple

Crée un fichier `essai.py` dans le dossier de senna :

```python
from classes.systems.mainSystem import MainSystem

computer = MainSystem()
processor = computer.systemComponents["processor"]
ram = computer.systemComponents["ram"]

print("Machine :", computer.systemMachine)
print("Processeur :", processor.componentName)
print("RAM utilisée :", ram.stockageUsagePercentage, "% de", ram.strStockageTotalMemory)
```

Puis lance-le :

```bash
.venv/bin/python essai.py        # Linux, macOS, Raspberry Pi
.venv\Scripts\python essai.py    # Windows
```

La suite est dans [Premiers pas](docs/premiers-pas.md).

## Documentation

- [**Présentation**](docs/presentation.md) : le projet et le core, en une page
- [**Sommaire de la documentation**](docs/README.md) : tout, dans l'ordre de lecture conseillé
- [Créer une application](docs/guide/creer-une-application.md) et [créer un mod](docs/guide/creer-un-mod.md) : les guides de l'utilisateur
- [Architecture](docs/architecture.md) : comment les parties s'emboîtent
- [Référence](docs/reference/README.md) : toutes les classes, tous les events, toutes les valeurs

## Où en est le projet

| Partie | État |
| --- | --- |
| Tout ce qui est dans le tableau « Ce que senna sait faire » | disponible |
| Les programmes `homeAutomation...` et le Z-Wave | prévu |
