# Les outils et le temps

[Sommaire](../README.md) · [Référence de Tool](../reference/classes/base.md#tool) · [Référence de TimeTool](../reference/classes/temps.md)

## Qu'est-ce qu'un outil ?

Un outil est une classe dont le nom finit par `Tool`. Il regroupe les actions d'un même domaine. Presque toutes ses méthodes sont **statiques** : on les appelle directement sur la classe, sans créer d'objet.

```python
from classes.tools.fileTools.fileTool import FileTool

print(FileTool.file_exists("README.md"))
```

```mermaid
%%{init: {"class": {"hideEmptyMembersBox": true}}}%%
classDiagram
    direction LR
    MainClass <|-- Tool
    Tool <|-- FileTool
    Tool <|-- FolderTool
    Tool <|-- TimeTool
    Tool <|-- SystemTool
    Tool <|-- ProcessorTool
    Tool <|-- OperatingSystemTool
    Tool <|-- SystemStockageTool
    Tool <|-- RamTool
    Tool <|-- ProcessTool
    Tool <|-- NetworkTool
    Tool <|-- EncryptionTool
    Tool <|-- SecretKeyTool
    Tool <|-- ApplicationTool
    FileTool <|-- JsonFileTool
    FileTool <|-- BytesFileTool
    FileTool <|-- LogFileTool
    FileTool <|-- EncryptedFileTool
    NetworkTool <|-- NetworkDiscoveryTool
```

| Outil | Domaine | Page |
| --- | --- | --- |
| `FileTool` et ses filles, `FolderTool` | fichiers et dossiers | [Fichiers et dossiers](fichiers-et-dossiers.md) |
| `TimeTool` | dates et durées | plus bas |
| `SystemTool`, `ProcessorTool`, `RamTool`, `SystemStockageTool`, `OperatingSystemTool` | l'ordinateur | [Système](systeme.md) |
| `ProcessTool` | les programmes | [Programmes](programmes.md) |
| `NetworkTool`, `NetworkDiscoveryTool` | le réseau | [Réseau](reseau.md) |
| `EncryptionTool`, `SecretKeyTool` | la sécurité | [Sécurité](securite.md) |
| `ApplicationTool` | les applications | [Applications](applications.md) |

## La configuration d'un outil

Créer un objet d'un outil est utile pour lui donner une configuration. `configure` **fusionne** les nouvelles valeurs avec les anciennes, même dans les dictionnaires imbriqués.

```python
from classes.tools.tool import Tool

tool = Tool(toolName="radio", toolConfig={"volume": 5, "station": {"nom": "jazz"}}, readOnly=False)
tool.configure({"station": {"fréquence": 98.2}})

print(tool.toolConfig)
# {'volume': 5, 'station': {'nom': 'jazz', 'fréquence': 98.2}}
```

## TimeTool

### Les deux sortes de dates

| Méthode | Donne | Pour |
| --- | --- | --- |
| `get_current_utc_datetime()` | l'heure en UTC | garder, comparer, transmettre |
| `get_current_datetime()` | l'heure de l'ordinateur | afficher à quelqu'un |

```mermaid
flowchart LR
    local["Heure de l'ordinateur"]
    utc["UTC<br/>ce que senna garde"]
    iso["Texte iso<br/>fichier, réseau"]
    text["Texte en français<br/>écran"]
    local -->|convert_to_utc| utc
    utc -->|normalize_datetime| local
    utc -->|datetime_to_iso_format| iso
    iso -->|iso_format_to_datetime| local
    utc -->|datetime_to_text| text
```

### Exemples

```python
from datetime import datetime
from classes.tools.timeTools.timeTool import TimeTool

party = datetime(2027, 1, 31, 20, 30)

print(TimeTool.datetime_to_text(party, "full"))
print(TimeTool.get_day_name(party))                         # dimanche
print(TimeTool.add_months(party, 1))                        # 2027-02-28 20:30:00
print(TimeTool.datetime_to_custom_format(party, "%d/%m/%Y"))  # 31/01/2027
print(TimeTool.is_leap_year(2028))                          # True
```

Des durées :

```python
from classes.tools.timeTools.timeTool import TimeTool

print(TimeTool.duration_to_text(93784))         # 1 jour, 2 heures, 3 minutes, 4 secondes

threeHoursAgo = TimeTool.add_duration(TimeTool.get_current_datetime(), hours=-3)
print(TimeTool.get_relative_text(threeHoursAgo))    # il y a 3 heures

start = TimeTool.start_chronometer()
TimeTool.wait(0.2)
print(TimeTool.read_chronometer(start) >= 0.2)  # True
```

Un autre pays :

```python
from classes.tools.timeTools.timeTool import TimeTool

now = TimeTool.get_current_utc_datetime()
print(TimeTool.convert_to_timezone(now, "Asia/Tokyo"))
```

> Sur Windows, les fuseaux horaires demandent la bibliothèque `tzdata` : sans elle, seul `UTC` est connu, et la méthode renvoie `None`.

### Toutes les actions

| Pour | Méthodes |
| --- | --- |
| Connaître l'heure | `get_current_datetime`, `get_current_utc_datetime`, `get_current_timestamp` |
| Changer de fuseau | `convert_to_utc`, `normalize_datetime`, `convert_to_timezone`, `convert_from_timezone`, `get_available_timezones`, `get_utc_offset` |
| Convertir | `datetime_to_timestamp`, `timestamp_to_datetime`, `datetime_to_iso_format`, `iso_format_to_datetime`, `datetime_to_custom_format`, `custom_format_to_datetime` |
| Écrire pour un humain | `datetime_to_text`, `duration_to_text`, `get_relative_text`, `get_day_name`, `get_month_name` |
| Calculer | `add_duration`, `add_months`, `get_seconds_between`, `split_duration`, `get_start_of_day`, `get_end_of_day` |
| Comparer | `is_past`, `is_future`, `is_between`, `is_same_day` |
| Le calendrier | `is_leap_year`, `get_days_in_month`, `get_month_weeks`, `get_week_number` |
| Mesurer et attendre | `start_chronometer`, `read_chronometer`, `wait` |
