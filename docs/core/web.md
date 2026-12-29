# Applis dans un navigateur

[Sommaire](../README.md) · [Référence](../reference/classes/applications.md) · Avant cette page : [Applications](applications.md) et [Accueil et widgets](accueil.md)

`WebApplication` montre tes applis dans le navigateur d'un ordinateur ou d'un téléphone de la maison. **Tu n'as rien à changer dans tes applis** : mêmes éléments, même thème, mêmes mods.

![Une appli dans le navigateur d'un ordinateur, et la même sur un téléphone](../images/web.png)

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

## S'en servir

1. Ouvre l'adresse, connecte-toi.
2. Choisis une appli. La liste montre celles de l'accueil (`.senna/applications`) que tu as **autorisées**.
3. Le bouton « retour » du navigateur ferme l'appli et revient à la liste.

Avec les comptes, un habitant ou un administrateur ouvre les applis. Un invité ne le peut pas, comme sur l'accueil.

Une appli sans fenêtre est dans la liste, mais ne peut pas être montrée : un message le dit.

## Comment ça marche

```mermaid
flowchart LR
    phone["Navigateur<br/>(webPage.html)"] <-->|"HTTPS<br/>images et appuis"| server["WebServer<br/>mot de passe"]
    server <-->|"un programme<br/>par visiteur"| window["WebWindow<br/>ton appli, sans écran"]
```

- **Chacun sa fenêtre.** Chaque visiteur a son propre programme, avec une fenêtre à la taille de son écran. Compte environ 100 Mo de mémoire par visiteur, et 4 visiteurs au maximum.
- **Seuls les changements sont envoyés.** La fenêtre est comparée par carrés de 64 pixels.
- **La page est envoyée en entier**, même plus haute que l'écran. Le navigateur la fait défiler tout seul, sans attendre la machine.
- **Le clavier du téléphone s'ouvre** quand tu touches un champ de texte.

## Ce qui est partagé, ce qui ne l'est pas

La fenêtre d'un visiteur est une **autre exécution** de ton appli :

| | Partagé avec l'appli de l'ordinateur ? |
| --- | --- |
| Fichiers du dossier `data`, mods, thème | oui |
| Valeurs gardées en mémoire (`self.compteur`) | non |
| Widget de l'accueil | non, l'accueil garde celui de l'ordinateur |

Pour qu'une lampe ait le même état partout, l'état doit être gardé à un seul endroit : un fichier de `data`, ou le programme central par le [réseau](reseau.md).

## Sécurité

- **Fermé par défaut** : sans `--house`, seule la machine elle-même peut entrer.
- Une adresse d'internet est toujours refusée. N'ouvre pas ce port dans ta box.
- Rien n'est lancé avant le mot de passe.
- Après 5 mauvais mots de passe, il faut attendre une minute.
- Un compte désactivé par un administrateur perd sa fenêtre.
- Le mot de passe n'est jamais écrit : seule son empreinte l'est, dans `.senna/web/data`.
- Un mot de passe tapé dans une appli (`PasswordInput`) n'est jamais renvoyé au navigateur.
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

Pour utiliser les comptes, donne un `UserManager` ou un `UserClient` à `server.set_user_identifier`. Dans une classe fille de `WebApplication`, réécris `create_user_identifier`.

Ton appli peut savoir qui l'utilise : voir [Demander qui est connecté](utilisateurs.md#demander-qui-est-connecté).

## Limites

- Une page de plus de 8000 pixels de haut est coupée.
- Un seul doigt à la fois.
- Le son et les vidéos ne passent pas.
- `choose_folder` et le dépôt de fichiers ne marchent que sur l'ordinateur.
