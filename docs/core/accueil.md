# Accueil et widgets

[Sommaire](../README.md) · [Référence](../reference/classes/applications.md) · Avant cette page : [Applications](applications.md) et [Éléments graphiques](elements-graphiques.md)

L'**accueil** est l'écran principal de senna, comme celui d'un téléphone : on y dépose ses applis, on les lance, et on voit leurs **widgets**.

![L'accueil avec le widget d'une appli](../images/accueil.png)

## L'ouvrir

Depuis le dossier de senna, avec le Python de `.venv` :

```bash
python graphicInterfaceLauncher.py
```

La première fois, il propose de créer ton compte avec le nom et le mot de passe de ta session sur la machine. Ensuite, il demande un nom et un mot de passe : voir [Comptes des utilisateurs](utilisateurs.md).

Un seul accueil peut être ouvert à la fois. Si tu le fermes, les applis continuent, et le prochain accueil les retrouve.

## Les pages

| Icône | Page | Ce qu'elle montre |
| --- | --- | --- |
| ⌂ | Accueil | l'heure, les notifications non lues, les widgets, les applis à autoriser |
| ▦ | Applis | les icônes, l'endroit où déposer un dossier, les applis en cours |
| ✉ | Notifications | les messages des applis et des scénarios, voir [Notifications](notifications.md) |
| ✦ | Mods | les mods de l'accueil |
| ⚙ | Réglages | mon compte, plein écran, barre, couleur, quitter |

Ce que tu vois dépend de [tes droits](autorisations.md) : au départ, un invité n'utilise que les widgets.

Le bouton ≡, en haut de la barre, la cache. Pour la revoir, touche la languette au bord gauche, ou glisse le doigt vers la droite depuis ce bord.

La page, la barre, le plein écran et les widgets choisis sont gardés pour la prochaine fois, dans `.senna/home/data/home.json`.

## Ajouter une appli

```mermaid
flowchart TD
    drop["Déposer le dossier sur la fenêtre<br/>ou toucher Ajouter"] --> check{"Appli ou mod<br/>de senna ?"}
    check -->|non| refused["Refusé, avec un message"]
    check -->|oui| copy["Copié dans le dossier .senna"]
    copy --> look["Tu regardes l'auteur<br/>et la description"]
    look --> authorize["Autoriser"]
    authorize --> start["Lancer"]
```

- Seul un administrateur peut ajouter et autoriser : ce [droit](autorisations.md) ne se donne pas à une seule personne.
- Rien n'est exécuté avant ton autorisation.
- Si les fichiers changent ensuite, l'appli doit être autorisée de nouveau.
- Un dossier déjà installé n'est jamais remplacé : enlève d'abord l'ancien de `.senna/applications`.
- Un appui court sur une icône lance l'appli. Un appui long montre sa page : auteur, état, arrêt, widget.
- L'icône est la première lettre du nom. Pour une image, mets un fichier `icon.png` dans le dossier de l'appli.
- Une appli qui plante est relancée par l'[ApplicationMonitor](surveillance.md).

## Donner un widget à ton appli

Écris `create_widget`. Elle renvoie un conteneur avec quelques éléments :

```python
from classes.applications.application import Application
from classes.graphics.elements.graphicElement import GraphicElement


class MusicApplication(Application):
    def create_widget(self):
        create = GraphicElement.get_element_class
        self.track = 1
        self.title = create("Label")(elementName="title", displayText="Morceau 1", labelAlignment="center", readOnly=False)
        button = create("Button")(elementName="next", inputText="Suivant", readOnly=False)
        button.set_change_method(self.play_next)

        widget = create("GraphicContainer")(elementName="widget", containerColumns=1, readOnly=False)
        widget.add_element(self.title)
        widget.add_element(button)

        return widget

    def play_next(self, name):
        self.track += 1
        self.title.displayText = f"Morceau {self.track}"
```

C'est tout. L'accueil suit chaque changement, et appelle ta méthode quand l'utilisateur touche le bouton.

- Une appli sans fenêtre peut avoir un widget. Une `GraphicApplication` aussi, voir `examples/applications/house`.
- `create_widget` est appelée avant `on_start` (et avant `create_content`).
- Pour un widget plus grand, donne `elementColumns` ou `elementRows` au conteneur.
- L'utilisateur choisit les widgets affichés avec **Ajouter un widget**.

## Montrer les fenêtres ouvertes

Chaque appli avec une fenêtre (`GraphicApplication`) la partage avec l'interface, sans rien écrire. L'interface peut ainsi faire comme le bouton « applis en cours » d'un téléphone :

```python
client = WidgetClient(applicationDirectory=dossierDeLAppli, readOnly=False)
client.start()

client.get_window_state()            # {"title": "Minuteur", "isVisible": True, "picture": ""}
client.send_window_action("picture") # l'image arrive ensuite dans get_window_state
client.send_window_action("show")    # la fenêtre passe devant
client.send_window_action("close")   # comme sa croix
```

- Le lien est celui du widget : il ne sort jamais de l'ordinateur, et il faut sa clé pour entrer.
- Une image n'est faite que si l'interface la demande. Le navigateur d'un visiteur ne reçoit rien.
- Une appli avec un widget peut continuer sans sa fenêtre : c'est elle qui choisit, dans `close_window`.
- Pour ne pas partager la fenêtre d'une appli : `windowIsShared = False` dans sa classe.
- Juste avant `"show"`, l'interface appelle `QtTool.allow_other_windows()` : sans cela, Windows laisse la fenêtre derrière.

## Comment ça marche

```mermaid
sequenceDiagram
    participant A as Appli (WidgetServer)
    participant H as Accueil (WidgetClient)
    A->>H: description du widget (to_dict)
    H->>H: ApplicationWidget dessine les éléments
    H->>A: élément touché et nouvelle valeur
    A->>A: receive_change, puis ta méthode
    A->>H: nouvelle description
```

L'appli reste dans son propre programme : si elle plante, l'accueil continue. L'accueil ne reçoit qu'une description. Il n'exécute jamais le code de l'appli, et la dessine avec son propre thème.

La liaison ne sort pas de l'ordinateur (adresse `127.0.0.1`). Sa clé change à chaque démarrage de l'appli, dans `data/application.widget.json`, que seul l'utilisateur peut lire.

## Une fenêtre avec des pages

La barre et les pages ne sont pas réservées à l'accueil :

```python
from classes.graphics.elements.containers.pagedWindow import PagedWindow
from classes.graphics.elements.displays.label import Label
from classes.tools.qtTools.qtTool import QtTool

window = PagedWindow(windowTitle="Maison", readOnly=False)
window.add_page("home", "⌂")
window.add_page("settings", "⚙")
window.add_page_element("home", Label(elementName="hello", displayText="Bonjour", readOnly=False))
window.add_page_element("settings", Label(elementName="none", displayText="Rien à régler", readOnly=False))

if window.open():
    QtTool.run_application()
```

## Le personnaliser

- **Couleur** : dans les Réglages. Elle change toutes les applis, au prochain démarrage pour celles qui sont ouvertes.
- **Mod** : dépose son dossier sur la fenêtre, autorise-le, puis ouvre de nouveau l'accueil. Le mod `examples/mods/spaceship` lui donne l'apparence d'un vaisseau.
- **Code** : hérite de `GraphicInterfaceApplication` et réécris `create_home_page`, `create_applications_page`, `get_text`...

## Limites

- Les widgets sont dans l'ordre où tu les ajoutes.
- Pour supprimer une appli, arrête-la puis supprime son dossier dans `.senna/applications`.
- Un widget n'est donné qu'à un seul accueil à la fois.
- Déposer un dossier demande une souris et l'explorateur de fichiers. Sur un écran tactile seul, utilise **Ajouter**.
