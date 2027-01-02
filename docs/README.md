# Documentation de senna

## Par où commencer ?

```mermaid
flowchart TD
    q{"Que veux-tu faire ?"}
    q -->|découvrir senna| i["Présentation, puis Installation"]
    q -->|créer une application| g["Guide : Créer une application"]
    q -->|modifier ou compléter un programme| m["Guide : Créer un mod"]
    q -->|écrire un programme avec senna| a["Architecture, puis les pages du core"]
    q -->|chercher une méthode précise| r["Référence"]
    q -->|modifier senna| d["Développer senna"]
    q -->|régler un problème| p["Dépannage"]
```

## Découvrir

1. [Présentation](presentation.md) : le projet et le core en une page, avec des schémas
2. [Installation](installation.md) : Windows, Linux, macOS, Raspberry Pi
3. [Premiers pas](premiers-pas.md) : un petit programme, étape par étape
4. [Glossaire](glossaire.md) : les mots utilisés dans cette documentation

## Guide de l'utilisateur

- [Créer une application](guide/creer-une-application.md) : un petit programme à part
- [Créer une application avec une fenêtre](guide/creer-une-application-graphique.md) : boutons, jauges, écran tactile
- [Ajouter un Raspberry Pi](guide/ajouter-un-raspberry.md) : relier une nouvelle machine, sans copier la clé secrète
- [Créer un mod](guide/creer-un-mod.md) : ajouter ou changer quelque chose dans un programme de senna

## Comprendre le core

Les pages se lisent dans cet ordre, mais chacune peut se lire seule.

1. [Architecture](architecture.md) : la vue d'ensemble et les règles communes
2. [Classe de base](core/classe-de-base.md) : `MainClass`
3. [Outils et temps](core/outils-et-temps.md) : `Tool`, `TimeTool`
4. [Events et erreurs](core/events-et-erreurs.md) : `Event`, `Error` et leurs familles
5. [Fichiers et dossiers](core/fichiers-et-dossiers.md) : `File`, `Folder`, configuration, journaux
6. [Système](core/systeme.md) : `MainSystem` et ses composants
7. [Programmes](core/programmes.md) : `Process` et `ProcessTool`
8. [Surveillance](core/surveillance.md) : `ProcessMonitor`, `ApplicationMonitor`, `ModMonitor`, `UserMonitor`, `SystemMonitor`, `NetworkMonitor`, `EventMonitor`
9. [Sécurité](core/securite.md) : clé secrète, chiffrement
10. [Réseau](core/reseau.md) : `NetworkServer`, `NetworkClient`, `Message`, découverte
11. [Registre des classes](core/registre.md) : `ClassRegistry`
12. [Applications](core/applications.md) : `Application`, `ApplicationTool`
13. [Mods](core/mods.md) : `Mod`, `ModTool`, `ModManager`
14. [Interface graphique et tactile](core/graphique.md) : `QtTool`, `TouchTool`, `PictureTool`, `GraphicTheme`, `GraphicThemeManager`, `GraphicThemeTool`
15. [Éléments graphiques](core/elements-graphiques.md) : boutons, champs, jauges, bannières, cartes
16. [Accueil et widgets](core/accueil.md) : `GraphicInterfaceApplication`, `ApplicationWidget`, `PagedWindow`
17. [Comptes des utilisateurs](core/utilisateurs.md) : `User`, `UserManager`, `UserClient`, connexion
18. [senna dans un navigateur](core/web.md) : `WebApplication`, `WebServer`, `WebWindow`, `WebTool`
19. [Notifications](core/notifications.md) : `Notification`, `NotificationManager`, `NotificationTool`
20. [Les appareils](core/appareils.md) : prise, volet, serrure, thermostat, vanne, sirène, et la température voulue d'une pièce
21. [Modifier un appareil](core/modifier-un-appareil.md) : `HomeAutomationDeviceEditor`, tous les réglages d'un appareil
22. [Modifier les actions d'un scénario](core/modifier-un-scenario.md) : `ScenarioActionsEditor`
23. [Historique des mesures](core/historique.md) : `MeasureHistoryManager`, `MeasureMonitor`, `MeasureHistoryCard`, `Curve`
24. [Autorisations](core/autorisations.md) : `UserRight`, `UserRightManager`, ce que chaque personne peut faire
25. [Personnes](core/personnes.md) : `Person`, `PersonManager`, âge, famille, préférences, accès des programmes
26. [Les bus](core/bus.md) : `BusManager`, `EventBus`, `NetworkEventBus`, `BusSubscriber`
27. [Les interfaces d'un système](core/interfaces.md) : `Interface`, `GraphicInterface`, `ShortcutManager`
28. [Notes et minuteurs](core/notes-et-minuteurs.md) : `Note`, `NoteManager`, `Timer`, `TimerManager`, `SharedElementManager`
29. [Sauvegardes](core/sauvegardes.md) : `Backup`, `BackupManager`
30. [Mode enfant](core/mode-enfant.md) : `ChildMode`, `ChildModeManager`

## Aller plus loin

- [Référence](reference/README.md) : toutes les classes, les events, les erreurs et les valeurs partagées
- [Développer senna](developper.md) : style du code, tests, ajouter une classe
- [Dépannage](depannage.md) : les problèmes fréquents et leur solution
