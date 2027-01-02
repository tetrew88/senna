# Sauvegardes

[Sommaire](../README.md) · [Référence](../reference/classes/sauvegardes.md) · Avant cette page : [Notes et minuteurs](notes-et-minuteurs.md)

Une **sauvegarde** est une copie des choix d'une personne à une date donnée : son accueil, les réglages d'un mod... Elle permet de revenir en arrière, ou de retrouver le même accueil sur une autre machine.

```mermaid
flowchart LR
    interface["Interface"] -->|save_backup| manager["BackupManager<br/>.senna/backups, chiffré"]
    manager -->|restore_backup| interface
    manager -->|export_backup| file["fichier .senna-backup.json"]
    file -->|import_backup| other["BackupManager<br/>d'une autre machine"]
```

## Utiliser les sauvegardes

```python
from classes.backups.backupManager import BackupManager

manager = BackupManager.create_computer_manager(directory)
manager.save_backup({"items": ["widget:clock"]}, "home", "tetrew", "Avant Noël")

backup = manager.get_backups("home", "tetrew")[0]    # la plus récente
manager.restore_backup(backup.uuid, put_home)
```

`put_home` est une fonction de ton programme : elle reçoit la copie et répond `True` si elle l'a remise en place. Le manager ne sait pas ce que le contenu veut dire, ton programme doit donc le vérifier.

| Attribut | Ce que c'est |
| --- | --- |
| `backupName` | le nom choisi, 50 caractères au plus |
| `backupCategory` | ce qui est copié : `home` pour l'accueil, ou le nom de ton choix |
| `backupOwner` | la personne à qui sont ces choix |
| `backupDate` | la date de la copie, en UTC |
| `backupIsAutomatic` | `True` si senna l'a faite seule |
| `backupContent` | les choix copiés, tout ce qui peut s'écrire en JSON |

## Les sauvegardes automatiques

`save_backup(..., isAutomatic=True)` n'écrit rien si rien n'a changé depuis la dernière. Seules les 5 dernières de chaque personne sont gardées. Celles que la personne a créées elle-même ne sont jamais effacées seules. 200 sauvegardes sont gardées au plus.

## Changer de machine

```python
manager.export_backup(backup.uuid, "/media/usb/salon.senna-backup.json")
otherManager.import_backup("/media/usb/salon.senna-backup.json", "tetrew", "home")
```

Un fichier faux, trop gros ou écrit par une version plus récente de senna est refusé.

## Vie privée

Les sauvegardes sont chiffrées sur la machine. Leur nom, leur contenu et la personne n'apparaissent jamais dans un event, une erreur ou un journal. Un fichier exporté, lui, est lisible par tous : n'y mets jamais un mot de passe. Le nom de la personne n'y est pas écrit.

## Les events

`BackupRegistered`, `BackupUpdated`, `BackupUnregistered`, `BackupRestored`, `BackupExported`, `BackupImported`, et l'erreur qui correspond. Ils passent par le bus des notifications, voir [Les bus](bus.md).
