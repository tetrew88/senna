# Les applications

[Sommaire](../README.md) · [Référence](../reference/classes/applications.md)

Cette page explique comment un **programme** gère les applications. Pour écrire une application, lis le guide [Créer une application](../guide/creer-une-application.md).

## L'idée

Une application est un petit programme écrit par un utilisateur, rangé dans un dossier. senna la trouve, demande l'accord de l'utilisateur, puis la lance dans **son propre programme** :

- si l'application plante, senna continue ;
- si senna s'arrête, l'application continue ;
- le code de l'application n'est jamais chargé dans senna.

Pour changer senna lui-même, il faut un [mod](mods.md) : la différence est expliquée [ici](mods.md#mod-ou-application-).

```mermaid
flowchart LR
    subgraph p1["Programme de senna"]
        app["Application<br/>décrit, autorise, lance, arrête"]
        tool["ApplicationTool"]
        process["ApplicationProcess"]
        app --> tool
        app --> process
    end
    subgraph p2["Programme de l'application"]
        launcher["launchers/applicationLauncher.py"]
        user["La classe de l'utilisateur<br/>on_start, on_stop"]
        launcher --> user
    end
    process -->|"start, stop"| launcher
    user -->|"data/application.log"| app
```

| Classe | Rôle |
| --- | --- |
| `Application` | la mère des applications des utilisateurs, et la description d'une application pour senna |
| `ApplicationTool` | trouver, vérifier, autoriser |
| `ApplicationProcess` | le programme en cours d'une application |

## Le dossier d'une application

```text
applications/
└── meteo/
    ├── application.json    la fiche : nom, version, auteur...
    ├── main.py             le code de l'utilisateur
    └── data/               les fichiers écrits par l'application
```

## Trouver, autoriser, lancer

```python
from classes.applications.application import Application
from classes.tools.applicationTools.applicationTool import ApplicationTool

for directory in ApplicationTool.find_applications("applications"):
    application = Application.__init_from_directory__(directory, readOnly=False)
    print(application.applicationName, "par", application.applicationAuthor)

    if application.is_authorized() == False:
        answer = input("Autoriser cette application ? (oui/non) ")

        if answer == "oui":
            application.authorize()

    if application.is_authorized() and application.start():
        print("lancée")
```

Pour aider l'auteur d'une application refusée :

```python
from classes.tools.applicationTools.applicationTool import ApplicationTool

for directory in ApplicationTool.find_refused_applications("applications"):
    print(directory, ApplicationTool.get_application_errors(directory))
```

## L'autorisation

Une application est un programme Python : elle peut faire **tout ce que l'utilisateur peut faire**. L'autorisation n'est pas une cage, c'est la confiance de l'utilisateur dans un contenu précis.

```mermaid
stateDiagram-v2
    state "Non autorisée" as no
    state "Autorisée" as yes
    [*] --> no: nouvelle application
    no --> yes: authorize(), après l'accord de l'utilisateur
    yes --> no: un fichier change
    yes --> no: revoke_authorization()
```

- L'autorisation est donnée pour l'**empreinte** de tous les fichiers du dossier. Un seul caractère changé, et il faut redemander.
- Seul le dossier `data` peut changer librement. L'application ne doit donc jamais y mettre de code.
- Les liens (symlink, jonction) sont refusés.
- L'empreinte est vérifiée une seconde fois juste avant de charger le code.
- Les autorisations sont dans `.senna/applicationAuthorizations.json`, dans le dossier personnel de l'utilisateur : une application copiée ne peut pas contenir sa propre autorisation.

> N'appelle `authorize()` qu'après un vrai accord de l'utilisateur, jamais automatiquement.

## Arrêter

```mermaid
sequenceDiagram
    participant S as senna
    participant D as dossier data
    participant A as L'application
    S->>D: écrit application.stop.json
    loop toutes les 0,5 seconde
        A->>D: dois-je m'arrêter ?
    end
    A->>A: wait_stop renvoie True
    A->>A: on_stop : sauvegarde son travail
    A-->>S: fin du programme
```

Cette demande par fichier marche sur tous les systèmes, Windows compris. `on_stop` est donc exécutée, sauf si le programme est arrêté de force avec `stop(forceStop=True)` après le délai.

## L'état d'une application

`get_state()` donne `stopped`, `running` ou `crashed`. Une application lancée avant le redémarrage de senna est retrouvée.

`start()` renvoie `True` dès que le programme est lancé. Une application qui plante juste après donne donc `True` : c'est `get_state()` qui le dit ensuite.

## Relancer une application qui plante

```python
from classes.monitors.processMonitor import ProcessMonitor

monitor = ProcessMonitor(monitorName="applications", readOnly=False)
application.watch(monitor)
monitor.start()
```

Le moniteur lance l'application et la relance si elle plante. Une application dont l'autorisation a été retirée n'est **pas** relancée. `application.stop()` l'arrête sans que le moniteur la relance.

## Lancer au démarrage

`startsWithSenna`, dans la fiche, dit qu'une application doit démarrer avec senna. C'est l'[`ApplicationMonitor`](surveillance.md#applicationmonitor--les-applications) qui la lit : il lance ces applications si elles sont autorisées, les relance si elles plantent, et signale celles dont un fichier a changé.

```python
from classes.monitors.applicationMonitor import ApplicationMonitor

monitor = ApplicationMonitor(monitorName="applications", applicationsDirectory="applications", readOnly=False)
monitor.start()
```

Sans ce moniteur, rien n'est lancé tout seul.
