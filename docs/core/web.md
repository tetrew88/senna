# senna dans un navigateur

[Sommaire](../README.md) · [Référence](../reference/classes/applications.md) · Avant cette page : [Applications](applications.md) et [Accueil et widgets](accueil.md)

`WebApplication` montre **tout l'accueil de senna** dans le navigateur d'un ordinateur ou d'un téléphone de la maison : la barre du côté, les widgets, les applis, les mods et les réglages. Les applis s'ouvrent dans le même navigateur. **Tu n'as rien à changer dans tes applis** : mêmes éléments, même thème, mêmes mods.

![L'accueil dans le navigateur d'un ordinateur, une appli ouverte, et l'accueil sur un téléphone](../images/web.png)

## L'installer

Il faut Qt (voir [Installation](../installation.md#interface-graphique)) et `websockets` :

```bash
.venv/bin/python -m pip install websockets        # Linux, macOS, Raspberry Pi
.venv\Scripts\python -m pip install websockets    # Windows
```

Aucun écran n'est nécessaire sur la machine qui montre les applis.

## Le lancer

Depuis le dossier de senna, avec le Python de `.venv` :

| Commande | Qui peut entrer |
| --- | --- |
| `python webLauncher.py` | seulement cet ordinateur |
| `python webLauncher.py --house` | toute la maison, en HTTPS |
| `python webLauncher.py --new-password` | pareil que la première, avec un nouveau mot de passe |
| `python webLauncher.py --port 9000` | pareil que la première, sur un autre port |

Le terminal affiche l'adresse à ouvrir.

- Si des [comptes](utilisateurs.md) existent, le navigateur demande **le nom et le mot de passe de ton compte**, les mêmes que sur l'accueil.
- Sinon, un seul mot de passe sert à toute la maison. Il est créé et affiché **au premier lancement seulement** : note-le. Si tu crées ensuite des comptes, relance `webLauncher.py`.

Avec `--house`, le navigateur affiche un avertissement la première fois. C'est normal : le certificat est créé par ta machine, aucune entreprise ne le garantit.

Un système ouvre la même chose depuis son code, avec sa propre interface graphique : voir [`WebInterface`](interfaces.md#dans-un-navigateur).

## S'en servir

1. Ouvre l'adresse, connecte-toi : l'accueil s'ouvre.
2. Touche une appli : elle s'ouvre à la place de l'accueil.
3. Le bouton **Accueil**, en haut, ou le bouton « retour » du navigateur, ferme l'appli et revient à l'accueil.

L'accueil est le même que sur l'écran, avec quelques différences :

| Sur l'écran de la machine | Dans un navigateur |
| --- | --- |
| Toucher une icône lance l'appli sur l'écran | elle s'ouvre dans ce navigateur, même si elle est déjà en cours sur l'écran |
| Bouton « Lancer » d'une appli | « Ouvrir ici », ou « Lancer sur la machine » |
| Ajouter une appli ou un mod | impossible : fais-le sur l'écran |
| Flèches, molette, touche Entrée | pareil |
| Plein écran, « Quitter l'accueil » | remplacés par « Se déconnecter » |

Une appli sans fenêtre ne peut pas s'ouvrir dans le navigateur : l'accueil te propose de la lancer sur la machine.

Tu as les mêmes [droits](autorisations.md) que sur l'écran. Avec le mot de passe unique de la maison, tu as ceux d'un habitant : autoriser une appli ou un mod demande un compte d'administrateur.

## Comment ça marche

```mermaid
flowchart LR
    phone["Navigateur<br/>(webPage.html)"] <-->|"HTTPS<br/>images et appuis"| server["WebServer<br/>mot de passe"]
    server <-->|"un programme<br/>par visiteur"| window["WebWindow<br/>l'accueil, puis ton appli, sans écran"]
```

- **Chacun sa fenêtre.** Chaque visiteur a son propre programme, avec une fenêtre à la taille de son écran. Compte environ 100 Mo de mémoire par visiteur, 200 Mo quand il ouvre une appli, et 4 visiteurs au maximum.
- **Seuls les changements sont envoyés.** La fenêtre est comparée par carrés de 64 pixels.
- **La page est envoyée en entier**, même plus haute que l'écran. Le navigateur la fait défiler tout seul, sans attendre la machine.
- **L'accueil attend derrière l'appli** : le retour est immédiat.
- **Le clavier du téléphone s'ouvre** quand tu touches un champ de texte.

## Ce qui est partagé, ce qui ne l'est pas

Les **widgets** sont partagés : tous les accueils, sur l'écran et dans les navigateurs, montrent l'appli en cours sur la machine. Un changement fait sur l'un se voit sur les autres.

La fenêtre d'une appli ouverte dans un navigateur est une **autre exécution** de cette appli :

| | Partagé avec l'appli de la machine ? |
| --- | --- |
| Fichiers du dossier `data`, mods, thème | oui |
| Valeurs gardées en mémoire (`self.compteur`) | non |

Chaque compte garde ses propres choix dans le navigateur (page, barre, widgets), dans `.senna/home/data/visitors`. La première fois, ce sont ceux de l'écran.

Les applis avec `startsWithSenna` sont démarrées par l'accueil de l'écran (`graphicInterfaceLauncher.py`), jamais par celui d'un navigateur. Sur un Linux sans écran, une appli lancée depuis le navigateur travaille sans montrer sa fenêtre : son widget marche.

Pour qu'une lampe ait le même état partout, l'état doit être gardé à un seul endroit : un fichier de `data`, ou le programme central par le [réseau](reseau.md).

## Sécurité

- **Fermé par défaut** : sans `--house`, seule la machine elle-même peut entrer.
- Une adresse d'internet est toujours refusée. N'ouvre pas ce port dans ta box.
- Rien n'est lancé avant le mot de passe.
- Après 5 mauvais mots de passe, il faut attendre une minute.
- Un compte désactivé par un administrateur perd sa fenêtre.
- Le mot de passe n'est jamais écrit : seule son empreinte l'est, dans `.senna/web/data`.
- Un mot de passe tapé dans une appli (`PasswordInput`) n'est jamais renvoyé au navigateur.
- Une appli demandée par l'accueil est vérifiée une seconde fois par le serveur : elle doit être autorisée, et le visiteur aussi.
- Le navigateur reste connecté 12 heures, ou jusqu'à la fermeture de l'onglet, ou jusqu'à **Se déconnecter**.

## L'utiliser dans ton programme

```python
from classes.applications.web.webServer import WebServer
from classes.tools.webTools.webTool import WebTool

server = WebServer(serverPort=8443, readOnly=False)
server.set_password_record(WebTool.create_password_record("un long mot de passe"))
server.set_applications_method(lambda: ["applications/house"])

if server.start():
    print(server.get_url())
```

Ici, le visiteur choisit une appli dans une simple liste. Pour lui montrer tout l'accueil, donne le dossier de l'accueil à `server.set_home_directory`.

Pour utiliser les comptes, donne un `UserManager` ou un `UserClient` à `server.set_user_identifier`. Dans une classe fille de `WebApplication`, réécris `create_user_identifier`.

Ton appli peut savoir qui l'utilise : voir [Demander qui est connecté](utilisateurs.md#demander-qui-est-connecté).

## Limites

- Une page de plus de 8000 pixels de haut est coupée.
- Un seul doigt à la fois.
- Le son et les vidéos ne passent pas.
- `choose_folder` et le dépôt de fichiers ne marchent que sur l'écran de la machine.
