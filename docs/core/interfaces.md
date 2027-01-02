# Les interfaces d'un système

[Sommaire](../README.md) · [Référence](../reference/classes/interfaces.md) · Avant cette page : [Accueil et widgets](accueil.md), [Programmes](programmes.md)

Une **interface** est ce qu'un système montre à ses utilisateurs. Le système la garde en paramètre, et décide quand elle est ouverte :

```python
from classes.interfaces.graphicInterfaces.graphicInterface import GraphicInterface

homeAutomationEngine.graphicInterface = GraphicInterface(interfaceSystemName="homeAutomationEngine", readOnly=False)
homeAutomationEngine.graphicInterface.enable()

print(homeAutomationEngine.graphicInterface.interfaceState)   # open

homeAutomationEngine.graphicInterface.disable()
```

L'interface s'ouvre dans **son propre programme**. Si elle plante, le système continue et l'interface est rouverte.

## Les classes

```mermaid
classDiagram
    MainClass <|-- Interface
    Interface <|-- GraphicInterface
    Interface <|-- WebInterface
    Interface --> InterfaceMonitor : surveille son programme
    ProcessMonitor <|-- InterfaceMonitor
    GraphicInterface ..> GraphicInterfaceApplication : ouvre
    WebInterface ..> WebApplication : ouvre
    WebInterface ..> GraphicInterface : montre la même fenêtre
```

| Classe | Rôle |
| --- | --- |
| `Interface` | la mère commune : ouvrir, fermer, surveiller, prévenir |
| `GraphicInterface` | une fenêtre sur l'écran de la machine |
| `WebInterface` | la même fenêtre, dans les navigateurs de la maison |
| `GraphicInterfaceApplication` | le programme de la fenêtre de senna : ses pages, ses widgets, ses réglages |
| `InterfaceMonitor` | utilisé par `Interface`, un système ne s'en sert pas directement |
| `Shortcut`, `ShortcutManager` | les raccourcis que chaque utilisateur met dans sa barre |

## Les attributs

| Attribut | Rôle |
| --- | --- |
| `interfaceName` | le nom de l'interface |
| `interfaceSystemName` | le nom du système qui l'utilise |
| `interfaceDirectory` | son dossier, avec ses choix et son journal. Vide : `.senna/home` de l'utilisateur |
| `interfaceLauncherPath` | le fichier Python qui l'ouvre. Vide : celui de senna |
| `interfaceStartsWithSystem` | l'ouvrir avec le système, voir `start_with_system` |
| `interfaceIsSpared` | ouvrir l'interface de secours après trop de plantages |
| `interfaceState` | son état maintenant, en lecture seule |
| `interfaceIsFullScreen`, `interfaceBarSide`, `interfaceBarAlignment`, `interfaceLockDelay` | pour `GraphicInterface` : plein écran, côté de la barre (`left` ou `bottom`), place des icônes dans la barre (`start`, `center` ou `end`), secondes avant le verrouillage (0 : jamais) |

| `interfacePort`, `interfaceIsOpenToTheHouse` | pour `WebInterface` : le port, et qui peut entrer (`False` : seulement cette machine, `True` : toute la maison, en HTTPS) |
| `interfaceGraphicDirectory`, `interfaceGraphicLauncherPath` | pour `WebInterface` : l'interface graphique montrée, à remplir avec `set_graphic_interface` |

Le côté de la barre, la place des icônes et le délai sont les **premiers choix** de la fenêtre. Ce que l'utilisateur change ensuite dans les réglages est gardé.

## Les méthodes

| Méthode | Ce qu'elle fait |
| --- | --- |
| `enable()` | ouvre l'interface et la garde ouverte |
| `disable()` | lui demande de se fermer, puis l'arrête si elle ne répond pas |
| `restart()` | la ferme et la rouvre, par exemple après un changement d'attribut |
| `start_with_system()` | à appeler au démarrage du système |
| `is_enabled()`, `is_open()` | est-elle demandée ? est-elle ouverte maintenant ? |

Si l'utilisateur a déjà ouvert l'interface à la main, `enable()` la retrouve : il n'y en a jamais deux. S'il la ferme lui-même, elle reste fermée jusqu'au prochain `enable()`.

## Dans un navigateur

`WebInterface` montre **exactement la même fenêtre** que `GraphicInterface`. Rien n'est écrit deux fois : si tu changes une page, un widget ou le thème de l'interface graphique, le navigateur change aussi.

```python
from classes.interfaces.webInterfaces.webInterface import WebInterface

homeAutomationEngine.webInterface = WebInterface(interfaceSystemName="homeAutomationEngine", interfaceIsOpenToTheHouse=True, readOnly=False)
homeAutomationEngine.webInterface.set_graphic_interface(homeAutomationEngine.graphicInterface)
homeAutomationEngine.webInterface.enable()

print(homeAutomationEngine.webInterface.get_url())
```

- L'interface graphique n'a pas besoin d'être ouverte : une machine sans écran peut n'avoir que l'interface web.
- Chaque visiteur se connecte avec son [compte](utilisateurs.md) et a sa propre fenêtre. Le premier compte se crée sur l'écran de la machine, jamais dans un navigateur.
- Ton fichier `interfaceLauncherPath` n'a rien à changer : il est lancé une fois par visiteur, et sa `GraphicApplication` s'ouvre dans le navigateur au lieu de l'écran.
- Si ton fichier ne peut pas s'ouvrir, le visiteur voit l'interface de senna, comme sur l'écran.
- Il faut `websockets`, voir [senna dans un navigateur](web.md).

## Le secours

```mermaid
stateDiagram-v2
    [*] --> closed
    closed --> open : enable()
    open --> closed : disable(), ou fermée par l'utilisateur
    open --> crashed : plantage
    crashed --> open : rouverte
    crashed --> spared : trop de plantages
    spared --> closed : disable()
```

Un système peut avoir sa propre fenêtre, avec `interfaceLauncherPath`. Si elle plante trop souvent, l'interface de senna prend sa place : l'utilisateur garde toujours un écran.

Le fichier donné reçoit le dossier de l'interface en premier argument (`sys.argv[1]`). Pour que `disable()` le ferme proprement, sa fenêtre doit être une [`GraphicApplication`](graphique.md) ouverte avec ce dossier.

## Être prévenu

Réécris `on_event`, ou donne-lui directement un [bus](bus.md) :

```python
homeAutomationEngine.graphicInterface.on_event = busManager.publish
```

| Event ou erreur | Quand |
| --- | --- |
| `InterfaceOpened`, `InterfaceClosed` | `enable()` ou `disable()` a réussi |
| `InterfaceCrashed`, `InterfaceRestarted` | elle a planté, elle est rouverte |
| `InterfaceRestartLimitReached`, `SpareInterfaceOpened` | trop de plantages, le secours est ouvert |
| `FailedOpenInterface`, `FailedCloseInterface` | la raison est dans `subEvent` |

`InterfaceDisabled` existe aussi, mais parle de l'attribut `isActive`, comme pour toutes les classes.

## Ce que voit chaque utilisateur

La fenêtre suit les [droits](autorisations.md) de la personne connectée : une page sans droit n'a pas de bouton dans la barre et ne s'ouvre pas, et chaque action est vérifiée une deuxième fois quand on la touche.

Dans une classe fille de `GraphicInterfaceApplication` :

```python
def get_pages_rights(self):
    # un seul de ces droits suffit, une page absente est pour tout le monde
    return GraphicInterfaceApplication.get_pages_rights(self) | {"lights": [USER_RIGHT_CONTROL_LIGHTS]}

def get_actions_rights(self):
    # actions proposées dans les raccourcis ("" : tout le monde)
    return {"allLightsOff": USER_RIGHT_CONTROL_LIGHTS}
```

`is_page_allowed(page)` et `is_shortcut_allowed(raccourci)` donnent la réponse. Un raccourci dont le droit est enlevé est caché, pas supprimé : il revient avec le droit.

## Verrouiller l'écran

Quand la session est verrouillée ou terminée, la fenêtre devient floue et redemande le mot de passe. Le bon mot de passe rend la page où l'utilisateur était.

- Dans une `GraphicApplication` : `self.set_lock_delay(300)` verrouille après 5 minutes sans toucher, `self.lock_screen()` verrouille tout de suite.
- Dans une `GraphicInterfaceApplication` : réécris `is_lock_used` et renvoie `True`. Une session terminée montre alors l'écran flouté à la place de la page de connexion.

Si l'utilisateur a un [code PIN](utilisateurs.md#le-code-pin), un pavé de chiffres (`PinPad`) prend la place du mot de passe. Un bouton permet de passer de l'un à l'autre, et après 5 erreurs seul le mot de passe reste. Dans une `GraphicInterfaceApplication`, le code se choisit dans la page du compte.

Pendant ce temps, **rien n'est permis** : tous les droits sont refusés, et la session est aussi [verrouillée dans les comptes](utilisateurs.md#verrouiller-une-session).

## Créer une autre sorte d'interface

Hérite de `Interface` et donne le fichier à ouvrir :

```python
class MyInterface(Interface):
    def get_launcher_path(self):
        return self.interfaceLauncherPath or "/chemin/de/mon/interface.py"

    def get_spare_command(self):
        # [] : pas d'interface de secours
        return []
```

## Limites

- L'interface de senna garde pour l'instant son ancien affichage : `interfaceBarSide`, `interfaceBarAlignment` et `interfaceLockDelay` n'ont d'effet que dans une fenêtre qui utilise `TaskBarWindow` et le verrouillage.
- Une appli ouverte par-dessus l'interface est un autre programme : elle n'est pas floutée, et le temps passé dedans compte comme du temps sans toucher l'interface. Dans un navigateur, ce temps ne compte pas.
- Dans un navigateur : pas de son, un seul doigt à la fois, voir [les limites du web](web.md#limites).
