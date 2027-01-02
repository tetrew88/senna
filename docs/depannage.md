# Dépannage

[Sommaire](README.md)

## Installation

| Message | Solution |
| --- | --- |
| `ModuleNotFoundError: No module named 'psutil'` (ou `babel`, `cryptography`) | tu n'utilises pas le Python de `.venv`, ou les bibliothèques ne sont pas installées : voir [Installation](installation.md) |
| `QtTool.create_application()` renvoie `False` | Qt n'est pas installé, il n'y a pas d'écran (connexion SSH), ou ce n'est pas le thread principal : voir [Interface graphique](core/graphique.md) |
| `libxcb-cursor0 is needed` sur Linux | installe la bibliothèque : `sudo apt install libxcb-cursor0` |
| `ModuleNotFoundError: No module named 'classes'` ou `'globalValues'` | Python ne trouve pas senna : voir [Utiliser senna depuis ton programme](installation.md#utiliser-senna-depuis-ton-programme) |
| `error: externally-managed-environment` | `pip` est lancé en dehors de l'environnement virtuel : utilise `.venv/bin/python -m pip` |
| `TypeError` avec `onexc` | Python est trop ancien : il faut la version 3.12 ou plus |

## « La méthode renvoie False et je ne sais pas pourquoi »

```mermaid
flowchart TD
    a["La méthode renvoie False"] --> b{"L'objet est-il créé<br/>avec readOnly=False ?"}
    b -->|non| c["C'est sûrement cela"]
    b -->|oui| d{"Y a-t-il un journal ?"}
    d -->|oui| e["Lis ses dernières lignes"]
    d -->|non| f["Donne un logFilePath,<br/>ou écris un on_event<br/>qui affiche tout"]
```

Pour tout afficher pendant un essai :

```python
from classes.networks.networkClient import NetworkClient


class MyClient(NetworkClient):
    def on_event(self, event):
        print(event.className, event.event, event.subEvent)
```

`PermissionError: readOnly class` a la même cause : l'objet est verrouillé.

## Réseau

| Problème | À vérifier |
| --- | --- |
| Le client ne se connecte jamais | le serveur est-il lancé avec `networkServerAddress="0.0.0.0"` ? Avec l'adresse par défaut, il n'accepte que sa propre machine |
| Il ne se connecte toujours pas | le pare-feu de la machine centrale laisse-t-il passer le port 25050 (TCP) ? |
| `client refused by the server` | le nom du serveur est-il exactement le même des deux côtés (`networkServerName`, `networkClientServerName`) ? |
| `data not conform or other secret key` | les deux machines ont-elles la même clé ? Compare leurs [empreintes](core/securite.md#installer-la-clé-sur-tes-machines). Ont-elles la même version de senna ? |
| `MessageTooOld` | les machines sont-elles à l'heure ? |
| Le client sans adresse ne trouve pas le serveur | le port 25051 (UDP) est-il ouvert ? Les machines sont-elles sur le même réseau, et pas sur un wifi invité ? |
| Un câble débranché n'est pas vu tout de suite | c'est normal : il faut environ une minute |
| `start()` du serveur renvoie `False` | le port est peut-être déjà pris par un autre programme, ou la clé fait moins de 32 caractères |

## Ajouter un Raspberry Pi

| Problème | À vérifier |
| --- | --- |
| Aucun nouveau Raspberry trouvé | `pairingLauncher.py wait` tourne-t-il encore dessus ? Les deux machines sont-elles sur le même réseau, et pas sur un wifi invité ? Sinon, tape l'adresse affichée sur le Raspberry |
| La machine est introuvable à cette adresse | le pare-feu du Raspberry laisse-t-il passer le port 25052 (TCP) ? |
| Cet ordinateur a déjà une clé secrète | si l'[empreinte](core/securite.md#installer-la-clé-sur-tes-machines) est la même sur les deux machines, il n'y a rien à faire. Sinon, range d'abord l'ancien fichier `.senna/secret.key` ailleurs, **sans l'effacer** : lui seul peut lire les fichiers chiffrés avec lui |
| Trop de mauvais codes | relance `wait` : il donne un nouveau code |

## Clé secrète et fichiers chiffrés

| Problème | Explication |
| --- | --- |
| `read_secret_key()` renvoie `""` | il n'y a pas de clé pour **cet utilisateur** : la clé est dans son dossier personnel |
| `save_secret_key()` renvoie `False` | une clé existe déjà. La remplacer rend illisibles les fichiers chiffrés avec l'ancienne |
| `decrypt_data()` renvoie `None` | mauvaise clé, ou donnée modifiée |

## Comptes

| Problème | Explication |
| --- | --- |
| « Trop d'essais » | attends le temps indiqué : un redémarrage de l'accueil n'est pas nécessaire |
| Mot de passe oublié | un administrateur en donne un nouveau dans **Comptes** |
| Mot de passe du seul administrateur oublié | sur la machine qui garde les comptes : `python userLauncher.py password NOM` |
| Un droit est refusé à tout le monde sauf aux administrateurs | il demande un [âge minimum](core/autorisations.md#un-âge-minimum), et les comptes ne sont pas liés à une personne avec sa date de naissance |
| Une appli reçoit `None` pour une information d'une personne | elle n'est pas remplie, ou pas encore [autorisée](core/personnes.md#dans-linterface) |
| Un bouton ou un réglage a disparu, ou reste gris | la personne n'a pas ce [droit](core/autorisations.md). Les refus sont dans `.senna/users/rights.log` |
| Les comptes ne peuvent pas être lus | `users.sen` et `users.key` doivent être tous les deux dans `.senna/users`. Remets ta sauvegarde |

## Programmes, applications et mods

| Problème | Explication |
| --- | --- |
| Sur Windows, `stop()` renvoie `False` | le programme n'a pas de fenêtre : utilise `stop(forceStop=True)` |
| Le moniteur relance un programme que je viens d'arrêter | arrête-le avec `monitor.stop_process(nom)` |
| Un programme est dans l'état `abandoned` | il a planté plus de 5 fois en 10 minutes. Corrige-le, puis `monitor.start_process(nom)` |
| Une application ne se lance pas | voir le [guide](guide/creer-une-application.md#quand-ça-ne-marche-pas) |
| Une application avec `startsWithSenna` ne démarre pas | il faut un [`ApplicationMonitor`](core/surveillance.md#applicationmonitor--les-applications), et l'accord de l'utilisateur |
| Un mod ne s'active pas | voir le [guide](guide/creer-un-mod.md#quand-ça-ne-marche-pas) |
| Un widget reste sur « Lancer » | l'appli est arrêtée, ou a planté : regarde son `data/application.log` |
| L'accueil dit que l'appli n'a pas de widget | `create_widget` ne renvoie rien, ou l'appli vient de démarrer |
| `graphicInterfaceLauncher.py` se ferme tout de suite | un accueil est déjà ouvert |
| Mot de passe du navigateur perdu | `python webLauncher.py --new-password` |
| Un téléphone ne trouve pas l'adresse | lance avec `--house`, et autorise Python dans le pare-feu, pour le réseau privé |
| « Cette appli n'a pas de fenêtre, ou elle s'est arrêtée » | regarde son `data/application.log` |

## Historique des mesures

| Problème | Explication |
| --- | --- |
| La courbe a un trou | le capteur ne répondait pas, ou le programme était arrêté |
| Le dernier quart d'heure manque après une coupure de courant | c'est normal : voir [pourquoi](core/historique.md#protéger-la-carte-mémoire-du-raspberry) |
| « L'historique ne peut pas être lu » | `measures.db` est abîmé, ou son dossier est interdit. Mets le fichier de côté et relance : un nouveau est créé |
| La courbe est au mauvais moment | l'heure de la machine était fausse. Un Raspberry sans internet au démarrage peut se tromper d'heure |

## Système

| Problème | Explication |
| --- | --- |
| La température vaut `-1.0` | seul Linux la donne |
| Une valeur vaut `-1`, `""` ou `None` | le système ne donne pas cette information : voir [les valeurs inconnues](core/systeme.md#les-valeurs-inconnues) |
| Un fuseau horaire renvoie `None` sur Windows | installe `tzdata` |
