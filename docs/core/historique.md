# Historique des mesures

[Sommaire](../README.md) · [Référence](../reference/classes/historique.md) · Avant cette page : [Les appareils](appareils.md) et [Éléments graphiques](elements-graphiques.md)

senna garde les mesures des capteurs (température, humidité, lumière, puissance...) et les montre en courbes, sur 24 heures, 7 jours, 30 jours ou un an.

![La température du salon sur 24 heures, sur un an, et sur un téléphone](../images/historique.png)

```mermaid
flowchart LR
    sensors["Capteurs, prises,<br/>thermostats"] -->|"chaque minute"| monitor["MeasureMonitor"]
    program["Un autre programme"] --> manager
    monitor --> manager["MeasureHistoryManager<br/>en mémoire"]
    manager -->|"tous les quarts d'heure"| storage["MeasureHistoryStorage<br/>measures.db"]
    manager --> card["MeasureHistoryCard<br/>écran et navigateur"]
```

Les mesures viennent **toujours des capteurs**. Rien n'est copié dans la pièce : sa courbe est calculée avec les capteurs qui s'y trouvaient.

## Enregistrer les capteurs

```python
from classes.measureHistories.measureHistoryManager import MeasureHistoryManager
from classes.monitors.measureMonitor import MeasureMonitor

historyManager = MeasureHistoryManager.create_computer_manager(historyDirectory)

monitor = MeasureMonitor(monitorName="measures", readOnly=False)
monitor.set_device_manager(deviceManager)
monitor.set_history_manager(historyManager)
monitor.start()
```

`historyDirectory` est le dossier choisi par ton programme, par exemple `measures` dans `.senna`.

À la fin du programme, **arrête le moniteur** : les dernières mesures sont alors écrites.

```python
monitor.stop()
historyManager.close()
```

Tous les appareils qui mesurent quelque chose sont enregistrés, même ajoutés plus tard. Un appareil qui ne répond plus n'est pas enregistré : sa courbe a un trou, jamais une vieille valeur.

Pour ignorer un appareil ou un type de mesure, réécris `is_recorded` dans une classe fille.

## Montrer la courbe

```python
from classes.graphics.elements.containers.measureHistoryCard import MeasureHistoryCard

card = MeasureHistoryCard(elementName="history", elementColumns=2, readOnly=False)
card.set_history_manager(historyManager)
card.set_place_method(window.place_elements)
window.add_element(card)

card.show_place(room.placeId, room.placeName)                  # une pièce
card.show_source(sensor.uuid, sensor.homeAutomationDeviceName) # ou un seul capteur
```

- Les boutons du haut choisissent la mesure, puis la période. S'il n'y a qu'une mesure, sa ligne n'est pas montrée.
- **Toucher la courbe**, ou y glisser le doigt, montre la valeur et l'heure de ce moment.
- La zone pâle va de la plus petite à la plus grande mesure : sur un an, on voit ainsi les écarts de chaque jour.
- Tant qu'elle est affichée, la carte lit les nouvelles mesures toute seule.

La courbe existe aussi sans la carte : `Curve`, avec `curve.show_history(history)`.

## Lire les mesures

```python
from datetime import datetime, timedelta, timezone

now = datetime.now(timezone.utc)
history = historyManager.get_place_history(room.placeId, "temperature", now - timedelta(days=7), now)

if history is not None:
    print(history.get_minimum(), history.get_average(), history.get_maximum(), history.measureHistoryUnit)
```

| Méthode | Ce qu'elle fait |
| --- | --- |
| `get_history` | l'historique d'un capteur. Sans date : les dernières 24 heures |
| `get_place_history` | celui d'une pièce ou d'un extérieur |
| `get_source_measures`, `get_place_measures` | les types de mesures connus |
| `get_histories` | tout ce qui est enregistré, sans les points |
| `record_measure` | enregistre une mesure : un programme peut garder les siennes, par exemple la température de son processeur |
| `remove_source_histories` | efface le passé d'un capteur |

`None` veut dire que l'historique ne peut pas être lu. Un historique vide veut dire que rien n'a été mesuré.

Dans une pièce qui a plusieurs capteurs, on garde leur **moyenne**. Les puissances et les énergies sont **additionnées**.

Un capteur déplacé garde son propre passé, mais l'ancienne pièce garde aussi le sien : les deux ne sont jamais mélangés.

## Protéger la carte mémoire du Raspberry

Une carte mémoire s'use quand on y écrit souvent.

| Quand | Ce qui se passe |
| --- | --- |
| chaque minute | les capteurs sont lus, rien n'est écrit |
| toutes les 5 minutes | ces mesures ne font plus qu'un point : moyenne, minimum, maximum |
| tous les quarts d'heure | tous les points sont écrits ensemble, en une seule fois |
| après 31 jours | les points sont regroupés par heure |
| après 2 ans | ils sont effacés |

Une coupure de courant fait donc perdre **un quart d'heure de mesures au plus**. Une mesure gardée deux ans prend environ 1 Mo.

Ces durées sont dans `globalValues/measureHistoryValues.py`. Un mod peut aussi réécrire `get_kept_durations`.

## Vie privée

- Les mesures disent quand quelqu'un est à la maison. Elles n'apparaissent **jamais dans un event, une erreur ou un journal** : seulement le nom du capteur, le type de mesure et le nombre de points.
- Le fichier `measures.db` **n'est pas chiffré**. Un fichier chiffré devrait être réécrit en entier à chaque fois, ce qui userait la carte mémoire. Sous Linux et macOS, seul ton utilisateur peut le lire.
- Une valeur marquée secrète n'est jamais enregistrée.

## Les events

| Event | Quand |
| --- | --- |
| `MeasureHistoryRegistered` | première mesure d'un capteur dans une pièce |
| `MeasureHistorySaved` | les points sont écrits |
| `MeasureHistoryCleaned` | les vieux points sont regroupés ou effacés |
| `MeasureHistoryUnregistered` | le passé d'un capteur est effacé |

Chacun a son erreur : `FailedRecordMeasureHistory`, `FailedSaveMeasureHistory`, `FailedCleanMeasureHistory`, `FailedUnregisterMeasureHistory` et `MeasureHistoryNotFound`.

## Limites

- L'historique reste sur la machine qui lit les capteurs : il ne passe pas encore d'un Raspberry à l'autre.
- Les détecteurs (mouvement, porte...) ne sont pas enregistrés, seulement les nombres.
- Si l'écriture échoue, par exemple avec un disque plein, les points attendent en mémoire. Au-delà de 20 000, les plus anciens sont oubliés.
