# Créer une application avec une fenêtre

[Sommaire](../README.md) · Avant ce guide : [Créer une application](creer-une-application.md) et [Interface graphique](../installation.md#interface-graphique)

Une application avec une fenêtre est une [application](../core/applications.md) comme les autres : un dossier, une fiche, une autorisation. Il y a une seule différence : tu hérites de `GraphicApplication`, et tu écris `create_content`.

## Essayer l'exemple

Depuis le dossier de senna, avec le Python de `.venv` :

```bash
python examples/launchHouse.py              # le thème de base
python examples/launchHouse.py spaceship    # la même application, avec le mod futuriste
```

Le code est dans `examples/applications/house`. Les valeurs affichées sont inventées.

## Écrire la tienne

`application.json` :

```json
{
    "name": "compteur",
    "version": "1.0.0",
    "author": "moi",
    "description": "Compte les appuis",
    "startFile": "application.py",
    "startsWithSenna": false
}
```

`application.py` :

```python
from classes.applications.graphicApplication import GraphicApplication


class CounterApplication(GraphicApplication):
    def create_content(self, window):
        window.containerColumns = 1
        self.count = 0
        window.add_element(self.get_element_class("Label")(elementName="count", displayText="0", labelSize="bigText", labelAlignment="center", readOnly=False))

        button = self.get_element_class("Button")(elementName="add", inputText="Ajouter", buttonIsMain=True, readOnly=False)
        button.set_change_method(self.add_one)
        window.add_element(button)

    def add_one(self, name):
        self.count += 1
        self.get_element("count").displayText = str(self.count)
```

Autorise-la et lance-la comme dans [Créer une application](creer-une-application.md). Fermer la fenêtre arrête l'application, et arrêter l'application ferme la fenêtre.

## Ce que tu peux utiliser

| Méthode | Rôle |
| --- | --- |
| `create_content(window)` | à réécrire : ajoute tes éléments |
| `create_window()` | à réécrire pour choisir la taille, les colonnes, le plein écran |
| `create_widget()` | à réécrire pour donner un widget à l'accueil |
| `on_stop()` | à réécrire : dernier travail avant la fin |
| `get_element_class(nom)` | donne la classe d'un élément, remplacée ou non par un mod |
| `get_element(nom)` | retrouve un élément de la fenêtre |
| `repeat(méthode, secondes)` | appelle une méthode régulièrement |
| `write_log(message)`, `get_data_path(nom)` | comme dans toutes les applications |

Pour choisir la taille :

```python
    def create_window(self):
        window = GraphicApplication.create_window(self)
        window.update({"windowWidth": 600, "windowHeight": 400, "containerColumns": 2})

        return window
```

> Une méthode appelée par la fenêtre doit être courte : pendant qu'elle travaille, la fenêtre ne bouge plus. Pour un long travail, utilise un thread. Il peut changer les éléments sans risque.

Si une de tes méthodes a une erreur, la fenêtre continue et l'erreur est dans `data/application.log`.

## Ajouter un widget pour l'accueil

Réécris `create_widget` : une petite partie de ton application apparaît alors sur l'[accueil](../core/accueil.md#donner-un-widget-à-ton-appli). L'exemple `examples/applications/house` le fait.

## Comment l'utilisateur la personnalise

| Fichier | Effet |
| --- | --- |
| `.senna/graphicTheme.json`, dans le dossier de l'utilisateur | couleurs, polices et tailles de toutes les applications, voir [Changer l'apparence](../core/graphique.md#changer-lapparence) |
| `data/mods/<mod>`, dans le dossier de l'application | un [mod](creer-un-mod.md) pour cette application |

Un mod qui n'est pas autorisé par l'utilisateur n'est jamais chargé : l'application l'écrit seulement dans son journal.
