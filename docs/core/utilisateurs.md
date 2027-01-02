# Les comptes des utilisateurs

[Sommaire](../README.md) · [Référence](../reference/classes/utilisateurs.md) · Avant cette page : [Réseau](reseau.md) et [Accueil](accueil.md)

senna demande un nom et un mot de passe avant de montrer l'accueil, et aussi dans le [navigateur](web.md). Les comptes sont gardés sur **une seule machine**, homeAutomationSystem. Les autres programmes les lui demandent par le réseau.

![La page de connexion](../images/connexion.png)

## Les catégories

Chaque catégorie est une classe. Une classe fille a les droits de sa mère.

```mermaid
classDiagram
    MainClass <|-- User
    User <|-- Invited
    User <|-- SuperUser
    SuperUser <|-- Admin
```

Ce que chacune peut faire au départ :

| | `Invited` (invité) | `SuperUser` (habitant) | `Admin` (administrateur) |
| --- | --- | --- | --- |
| Utiliser les widgets, changer son mot de passe | oui | oui | oui |
| Voir les mesures, commander les lampes | oui | oui | oui |
| Commander le reste de la maison, lancer et modifier les scénarios | | oui | oui |
| Lancer les applis, aussi dans un [navigateur](web.md), choisir les widgets | | oui | oui |
| Régler les appareils, changer la couleur, quitter l'accueil | | | oui |
| Ajouter et autoriser une appli ou un mod, gérer les comptes | | | oui |

Un administrateur peut changer ces droits pour une seule personne. La liste complète et les vérifications sont dans [Autorisations](autorisations.md).

## Le premier compte

Au premier démarrage, l'accueil propose un **compte de base** : le nom de ta session sur la machine (par exemple `senna` sur le Raspberry), en administrateur. Tape une fois le mot de passe de cette session. La machine le vérifie, puis senna crée le compte.

- senna ne garde que sa propre empreinte. Si tu changes ensuite le mot de passe de la machine, celui de senna ne change pas.
- Un code PIN n'est pas un mot de passe. Dans ce cas, ou si le mot de passe fait moins de 8 caractères, touche **Choisir un autre mot de passe**.

Seul l'écran de la machine le permet, jamais le réseau ni le navigateur.

Sur une machine sans écran, utilise le terminal :

```bash
python userLauncher.py                    # crée le compte de base, puis montre les comptes
python userLauncher.py create             # crée un autre compte
python userLauncher.py password tetrew    # donne un nouveau mot de passe
```

Ensuite, un administrateur gère les comptes dans **Réglages**, puis **Mon compte**, puis **Comptes**. Le dernier administrateur ne peut être ni supprimé, ni désactivé, ni changé de catégorie.

## Demander qui est connecté

Dans une application avec une fenêtre :

```python
session = self.get_user_session()

if session is not False:
    print(session.userName)
```

Pour savoir ce que cette personne peut faire, utilise `self.is_allowed` et `self.check_right` : voir [Autorisations](autorisations.md#dans-ton-application).

L'application choisit qui vérifie les comptes en réécrivant `create_user_identifier`. Elle renvoie :

- un `UserManager` sur la machine qui garde les comptes ;
- un `UserClient` sur les autres.

Dans un navigateur, le visiteur est déjà connecté : l'application reçoit sa session toute seule.

Les deux ont les mêmes méthodes : `login`, `check_session`, `logout`, `change_password`, `get_waiting_time`.

## Avec le UserManager

```python
from classes.users.userStorages.encryptedUserStorage import EncryptedUserStorage
from classes.users.userIdentifiers.userManager import UserManager

storage = EncryptedUserStorage(storagePath="essai/users.sen", readOnly=False)
manager = UserManager(readOnly=False)

if storage.open() and manager.open(storage):
    manager.create_first_administrator("tetrew", "un long mot de passe")
    manager.create_user("lea", "un autre mot de passe", "Invited")

    session = manager.login("lea", "un autre mot de passe")
    print(session.userName, session.userCategory)                         # lea Invited
    print(manager.check_session(session.userSessionToken) is not False)   # True
    manager.logout(session.userSessionToken)
```

`on_event` reçoit chaque event : `UserLoggedIn`, `FailedLoginUser`, `UserLoginPaused`... Réécris-la pour réagir. Pour suivre les comptes en arrière-plan et savoir qui est connecté, utilise le [`UserMonitor`](surveillance.md#usermonitor--les-comptes).

## Verrouiller une session

Une session peut être verrouillée sans être fermée, par exemple quand plus personne ne touche l'écran :

```python
manager.lock_session(session.userSessionToken)                                    # True
manager.check_session(session.userSessionToken).userSessionIsLocked               # True, sans aucun droit
manager.unlock_session(session.userSessionToken, "un long mot de passe")          # la session, ou False
```

Une session verrouillée n'a plus aucun droit et ne peut pas changer le mot de passe. Les mauvais mots de passe sont comptés comme pour une connexion. Verrouiller ne change pas l'heure de fin de la session. `UserClient` a les mêmes méthodes, par le réseau.

Les events sont `UserSessionLocked`, `UserSessionUnlocked` et `FailedUnlockUserSession`. Pour flouter la fenêtre en même temps, voir [Verrouiller l'écran](interfaces.md#verrouiller-lécran).

## Le code PIN

Un code PIN de 4 à 8 chiffres rouvre vite une session verrouillée. Il n'ouvre **jamais** une nouvelle session : la première connexion, et le retour après une session terminée, demandent toujours le mot de passe.

```python
token = session.userSessionToken
manager.change_pin(token, "un long mot de passe", "2580")   # True : le mot de passe est demandé pour choisir un code
manager.lock_session(token)
manager.can_use_pin(token)                                  # True
manager.unlock_session_with_pin(token, "2580")              # la session, ou False
manager.remove_pin(token)                                   # True
```

- Après 5 codes faux, le code est bloqué jusqu'au prochain bon mot de passe (`MAX_PIN_ERRORS`). Ce nombre est gardé en mémoire : il repart de zéro si le programme redémarre.
- Seule l'empreinte du code est gardée, comme pour le mot de passe. Le code n'apparaît jamais dans les events ni dans le log.
- Un administrateur qui donne un nouveau mot de passe à une personne enlève aussi son code.
- `UserClient` a les mêmes méthodes, par le réseau.

Les events sont `UserPinChanged`, `UserPinRemoved`, `UserPinBlocked` et `FailedChangeUserPin`.

## Les deux outils

| Outil | Travail |
| --- | --- |
| `UserTool` | trouver l'utilisateur de la machine et vérifier son mot de passe, vérifier un nom, créer le jeton d'une session et son empreinte |
| `PasswordTool` | créer l'empreinte lente d'un mot de passe ou d'un code PIN, et les vérifier |

Ils ne gardent rien et ne connaissent pas les comptes. Se connecter, se déconnecter et gérer les comptes restent le travail du `UserManager`.

```python
from classes.tools.userTools.userTool import UserTool

UserTool.get_system_user_name()                 # "senna"
UserTool.check_user_name_conformity("tetrew")   # True
UserTool.get_user_name_key("Tetrew") == UserTool.get_user_name_key("tetrew")   # True : le même compte
```

## Par le réseau

```mermaid
sequenceDiagram
    participant I as Interface
    participant C as UserClient
    participant S as UserServer (homeAutomationSystem)
    participant M as UserManager
    I->>C: login(nom, mot de passe)
    C->>S: message chiffré et signé
    S->>M: login
    M-->>S: session
    S-->>C: message chiffré et signé
    C-->>I: UserSession
```

Sur homeAutomationSystem :

```python
class HomeServer(NetworkServer):
    def on_message(self, message):
        if userServer.receive_message(message) == False:
            ...   # le message ne parle pas des comptes

userServer.start(manager, server)
```

Sur les autres machines :

```python
class MediaClient(NetworkClient):
    def on_message(self, message):
        if userClient.receive_message(message) == False:
            ...

userClient.start(client)
session = userClient.login("tetrew", "un long mot de passe")
```

- Par le réseau, on peut se connecter, se déconnecter et changer son propre mot de passe. On ne peut pas créer ni modifier un compte.
- N'appelle jamais une méthode du `UserClient` dans `on_message` : la réponse ne pourrait pas arriver.

## Changer l'endroit où sont les comptes

Tout passe par un `UserStorage`. Pour utiliser une base de données, écris une classe fille avec ces méthodes, et donne-la à `manager.open`. Le reste ne change pas.

| Méthode | Travail |
| --- | --- |
| `is_ready()` | dire si la base peut être utilisée |
| `read_users()` | donner tous les comptes, ou `None` s'ils ne peuvent pas être lus |
| `save_user(user)`, `remove_user(userName)` | ajouter ou remplacer, supprimer avec les sessions du compte |
| `read_sessions()` | donner toutes les sessions, ou `None` |
| `save_session(session)`, `remove_session(sessionFingerprint)` | ajouter, supprimer |

`user.get_saved_data()` donne ce qu'il faut enregistrer, `build_user(data)` recrée le compte. Renvoie bien `None`, et pas une liste vide, si la base ne répond pas : une liste vide permettrait de créer un nouvel administrateur.

## Ajouter une catégorie

Un mod peut ajouter une classe, par exemple `class Child(Invited)`. Quand elle est dans le [registre](registre.md) donné au stockage par `set_class_registry`, elle apparaît parmi les catégories. Si le mod est enlevé, le compte devient `Invited` : il ne gagne jamais de droits.

## Ce qui protège les comptes

- Le mot de passe n'est jamais gardé. senna garde une empreinte lente à calculer (scrypt), avec un sel différent pour chaque compte.
- Il n'apparaît jamais dans un event, une erreur ou un journal.
- Après 5 erreurs, il faut attendre une minute, puis de plus en plus longtemps. Des erreurs faites depuis le réseau ne bloquent pas l'écran de la maison.
- Un nom inconnu et un mauvais mot de passe donnent la même réponse, après le même travail.
- Une session dure 12 heures, ou 30 jours avec **Rester connecté**. Elle est fermée si le mot de passe change.
- Le fichier `.senna/users/users.sen` est chiffré avec sa propre clé, `users.key`, dans le même dossier. **Sauvegarde les deux ensemble** : sans la clé, les comptes sont perdus.

## Limites

- Il n'y a pas de clavier à l'écran : un écran tactile seul a besoin d'un clavier pour se connecter.
- Quelqu'un qui a accès aux fichiers de ton utilisateur sur la machine peut lire la clé des comptes.
- Une appli lancée ne connaît pas toute seule la personne connectée à l'accueil.
