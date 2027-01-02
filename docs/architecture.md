# Architecture

[Sommaire](README.md)

## L'idée générale

senna est une grande famille de classes. Chaque classe a un rôle précis, et presque toutes descendent de la même mère : `MainClass`. Ce que l'on apprend sur une classe sert donc pour toutes les autres.

```mermaid
flowchart TB
    program["Ton programme"]

    subgraph active["Ce qui travaille en arrière-plan"]
        monitors["Moniteurs"]
        network["Serveur et client réseau"]
        applications["Applications"]
    end

    subgraph describe["Ce qui décrit"]
        files["Fichiers et dossiers"]
        systems["Ordinateur"]
        processes["Programmes"]
        hosts["Machines du réseau"]
    end

    subgraph tools["Ce qui agit : les outils"]
        fileTool["FileTool, FolderTool..."]
        systemTool["SystemTool, ProcessorTool..."]
        processTool["ProcessTool"]
        networkTool["NetworkTool, EncryptionTool..."]
    end

    events(["Events et erreurs"])

    program --> active
    program --> describe
    active --> describe
    active --> tools
    describe --> tools
    active --> events
    events -->|on_event| program
```

## Trois sortes de classes

| Sorte | Rôle | Exemple |
| --- | --- | --- |
| **Les outils** (`...Tool`) | ils **agissent** et ne gardent presque rien en mémoire | `FileTool.copy_file("a.txt", "b.txt")` |
| **Les objets** | ils **décrivent** une chose, à un moment donné | `File(filePath="a.txt").fileSize` |
| **Les classes actives** | elles **travaillent en arrière-plan** et préviennent ton programme | `SystemMonitor`, `NetworkServer` |

Un objet est une photo : `File` garde la taille du fichier au moment où il l'a lue. Pour reprendre la photo, on appelle `refresh()`.

```mermaid
flowchart LR
    disk[("Le disque")]
    tool["FileTool<br/>agit sur le disque"]
    file["File<br/>photo du fichier"]
    program["Ton programme"]
    program -->|"copy_file, delete_file..."| tool
    tool <--> disk
    file -->|"refresh"| tool
    program -->|"fileSize, fileExists..."| file
```

## La famille complète

```mermaid
%%{init: {"class": {"hideEmptyMembersBox": true}}}%%
classDiagram
    direction LR
    MainClass <|-- Tool
    MainClass <|-- Event
    MainClass <|-- File
    MainClass <|-- Folder
    MainClass <|-- System
    MainClass <|-- SystemComponent
    MainClass <|-- Process
    MainClass <|-- Monitor
    MainClass <|-- Message
    MainClass <|-- NetworkServer
    MainClass <|-- NetworkClient
    MainClass <|-- ServerClient
    MainClass <|-- Host
    MainClass <|-- SecretKey
    MainClass <|-- User
    MainClass <|-- UserIdentifier
    MainClass <|-- UserStorage
    MainClass <|-- ClassRegistry
    MainClass <|-- Application
    MainClass <|-- Mod
    MainClass <|-- ModManager
    MainClass <|-- Interface
    Event <|-- Error
```

Chaque branche a son propre dessin dans sa page.

## Les dossiers du projet

```text
senna/
├── globalValues/              valeurs partagées (durées, limites, ports...), un fichier par thème
├── userLauncher.py            gère les comptes dans un terminal
├── pairingLauncher.py         ajoute un nouveau Raspberry Pi
├── graphicInterfaceLauncher.py ouvre l'accueil : applis, widgets, mods, réglages
├── webLauncher.py             montre l'accueil et les applis dans un navigateur
├── webInterfaceLauncher.py    l'interface web d'un système, ouverte par WebInterface
├── launchers/                 programmes lancés par senna lui-même, jamais par toi
│   ├── applicationLauncher.py exécute une application
│   └── webWindowLauncher.py   la fenêtre d'un visiteur dans le navigateur
├── runTest.sh                 lance les tests et mesure leur couverture
├── classes/
│   ├── mainClass.py           la mère de toutes les classes
│   ├── applications/          Application
│   ├── buses/                 Bus, EventBus, NetworkEventBus, BusSubscriber, BusManager
│   ├── events/                les events, et les erreurs dans events/errors/
│   ├── interfaces/            Interface, GraphicInterface (graphicInterfaces/) et WebInterface (webInterfaces/)
│   ├── measureHistories/      MeasureHistory, MeasureHistoryManager
│   ├── messages/              Message
│   ├── mods/                  Mod, ModManager
│   ├── monitors/              les moniteurs
│   ├── networks/              serveur, client, les machines du réseau dans hosts/, l'ajout d'une machine dans hostPairings/
│   ├── notifications/         Notification, NotificationManager
│   ├── registries/            ClassRegistry
│   ├── systems/               l'ordinateur et ses composants
│   ├── tools/                 tous les outils
│   ├── persons/               les personnes : informations, préférences, accès des programmes
│   ├── users/                 les comptes, leur rangement (userStorages/) et la connexion (userIdentifiers/)
│   └── utils/                 fichiers, dossiers, programmes, clé secrète
├── tests/                     trois fichiers de tests par classe
└── docs/                      cette documentation
```

**Un fichier contient une seule classe, du même nom** : `ProcessMonitor` est dans `processMonitor.py`. Le [registre des classes](core/registre.md) s'appuie sur cette règle.

## Les règles communes

### Verrouillé par défaut

`readOnly` vaut `True` si on ne dit rien. Un objet verrouillé peut être lu, mais il refuse d'être modifié, démarré ou arrêté.

### Des valeurs plutôt que des exceptions

| Situation | Ce qui se passe |
| --- | --- |
| Une méthode ne peut pas faire son travail | elle renvoie `False`, `None`, `""`, `-1`, `[]` ou `{}`, selon ce qu'elle renvoie d'habitude |
| Un attribut reçoit une valeur du mauvais type | exception `TypeError` |
| Un attribut d'un objet verrouillé est modifié | exception `PermissionError` |
| Le code que tu as écrit dans `on_event` ou `on_message` plante | l'erreur est écrite dans le journal, et le moniteur, le serveur ou le client continue |

La [référence](reference/README.md) donne, pour chaque méthode, la valeur renvoyée en cas d'échec.

### Des dates en UTC

senna garde et transmet toutes ses dates en **UTC**, l'heure commune à toute la planète. Elles sont converties en heure locale seulement pour être affichées. Deux machines dans deux pays, ou un changement d'heure, ne posent donc aucun problème.

| Attribut | Contenu | Usage |
| --- | --- | --- |
| `eventDatetime` | la date, en UTC | calculer, comparer |
| `eventDatetimeIsoFormat` | un texte en UTC | sauvegarder, transmettre |
| `strEventDatetime` | un texte en français, à l'heure locale | afficher |

Les autres dates du core suivent ces mêmes trois formes.

### Rien de secret dans les events et les journaux

Une clé, la commande d'un programme (elle peut contenir un mot de passe), les valeurs d'une configuration, une adresse IP ou une adresse MAC ne sont **jamais** écrites dans un event, une erreur ou un journal du core.

### Les mêmes résultats partout

Le core est écrit pour Windows, Linux, macOS et Raspberry Pi. Quand un système ne donne pas une information, senna renvoie la valeur « inconnue » au lieu de planter. Par exemple, la température du processeur n'est donnée que par Linux : ailleurs, elle vaut `-1.0`.

### Personnaliser sans modifier

On ne change pas une classe du core : on écrit une **classe fille** qui réécrit la méthode voulue. Un [mod](core/mods.md) fait la même chose dans un programme déjà écrit.

| Méthode à réécrire | Classe | Appelée quand |
| --- | --- | --- |
| `on_event` | moniteurs, serveur, client, `ModManager` | un event ou une erreur arrive |
| `on_message` | serveur, client | un message est accepté |
| `on_start`, `on_stop` | `Application` | l'application démarre ou s'arrête |
| `on_enable`, `on_disable` | `Mod` | le mod est activé ou désactivé |
| `create_client` | `NetworkServer` | un nouveau client se connecte |
| `create_host`, `ask_host` | `NetworkMonitor` | une machine est ajoutée, ou vérifiée |

## Le trajet d'une alerte entre deux machines

Cet exemple montre plusieurs parties qui travaillent ensemble : la carte mémoire d'un Raspberry Pi est presque pleine, et le programme central est prévenu.

```mermaid
sequenceDiagram
    participant D as Disque du Raspberry
    participant M as SystemMonitor
    participant C as NetworkClient
    participant S as NetworkServer
    participant H as Programme central
    M->>D: lit la place utilisée
    D-->>M: 92 %
    M->>M: crée SystemStockageAlmostFull
    M->>C: on_event : ton code appelle send_event
    C->>C: signe puis chiffre
    C->>S: message
    S->>S: déchiffre, vérifie la signature et l'âge
    S->>H: on_message
    H->>H: recrée le même event, puis réagit
```

Le code complet est dans la page [Réseau](core/reseau.md#exemple-complet--une-alerte-qui-traverse-le-réseau).
