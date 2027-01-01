# Référence : Historique des mesures

> Page générée par [`docs/generateReference.py`](https://github.com/tetrew88/senna/blob/master/docs/generateReference.py) : ne pas la modifier à la main.

[Sommaire de la référence](../README.md)

Classes de cette page : [`MeasureHistory`](#measurehistory) · [`MeasureHistoryManager`](#measurehistorymanager) · [`MeasureHistoryStorage`](#measurehistorystorage) · [`MeasureHistoryTool`](#measurehistorytool)

## MeasureHistory

Fichier : [`classes/measureHistories/measureHistory.py`](../../../classes/measureHistories/measureHistory.py) · Hérite de : `MainClass`

```text
class which describes the past of a measure: the temperatures of a sensor or of a room, the power of a plug...

    it is the answer of MeasureHistoryManager, for read or draw a period: changing it does not change what is saved

    a point gathers the measures of a few minutes or of a few hours: {"time", "value", "minimum", "maximum"}
        time: beginning of the point, number of seconds since 1970 in UTC (int)
        value: average of the measures of the point (int or float), minimum and maximum: smallest and biggest ones

    example:
        history = manager.get_history(sensor.uuid, MEASURE_SENSOR_TEMPERATURE)
        history.get_minimum(), history.get_average(), history.get_maximum(), history.measureHistoryUnit -> 18.5, 20.1, 21.5, "°C"
```

**Paramètres de création ajoutés par cette classe**

- `measureHistoryType: str = ''`
- `measureHistoryUnit: str = ''`
- `measureHistorySourceId: str = ''`
- `measureHistorySourceName: str = ''`
- `measureHistoryPlaceId: str = ''`
- `measureHistoryPointDuration: int = 300`
- `measureHistoryPoints: list = None`

**Attributs ajoutés par cette classe**

| Attribut | Modifiable | Description |
| --- | --- | --- |
| `measureHistoryType` | oui | what is measured: "temperature", "humidity"... (str) |
| `measureHistoryUnit` | oui | unit of the measures: "°C", "%"... (str) |
| `measureHistorySourceId` | oui | what measures: the uuid of a device, or the name given by a program ("": several sources, for a place) (str) |
| `measureHistorySourceName` | oui | name of the source, shown to the user (str) |
| `measureHistoryPlaceId` | oui | place where the source was: placeId of a room or of an exterior ("": no place) (str) |
| `measureHistoryPointDuration` | oui | duration of each point, in seconds (int) |
| `measureHistoryPoints` | oui | points, the oldest first (list) |
| `measureHistoryPointsCount` | non | number of points (int) |

**Méthodes ajoutées par cette classe**

#### `get_hidden_attributes_names` *(statique)*

```python
get_hidden_attributes_names()
```

```text
get the names of the attributes which are never written in an event: the measures say when someone is at home
(written again by a daughter or a mod which has another private information)
```

Renvoie : list(str)

#### `get_minimum`

```python
get_minimum()
```

```text
get the smallest measure of the period
```

Renvoie : int or float (None if there is no point)

#### `get_maximum`

```python
get_maximum()
```

```text
get the biggest measure of the period
```

Renvoie : int or float (None if there is no point)

#### `get_average`

```python
get_average()
```

```text
get the average of the period, each point counts the same
```

Renvoie : float (None if there is no point)

#### `get_last_point`

```python
get_last_point()
```

```text
get the newest point
```

Renvoie : dict (None if there is no point)

#### `get_sections`

```python
get_sections()
```

```text
get the points without holes: a new section begins when the source did not measure for too long
(example: a sensor without battery during two days, its curve must not go through these days)
```

Renvoie : list(list(dict)) (\[\] if there is no point)

#### `cut_points` *(statique)*

```python
cut_points(points: list, pointDuration: int)
```

```text
method used by get_sections and by the curves for cut a list of points at each hole, see MEASURE_HISTORY_HOLE_LIMIT in globalValues
```

Renvoie : list(list(dict)) (\[\] if there is no point)

**Méthodes de ses mères réécrites par cette classe** : `update`, `to_dict`, `from_dict`

## MeasureHistoryManager

Fichier : [`classes/measureHistories/measureHistoryManager.py`](../../../classes/measureHistories/measureHistoryManager.py) · Hérite de : `ElementManager`

```text
class which keeps the measures (temperature, humidity, power...) and gives their history

    a source is what measures: a device of the house, but also a program (the temperature of the processor...)
    the history of a place is calculated from the ones of the sources which were in it: nothing is copied in the place

    protection of the memory card of a Raspberry Pi:
    - the measures of 5 minutes make only one point (average, smallest and biggest measure)
    - the points wait in the memory and are written together, every 15 minutes: call save_measures or close at the end of the program
    - a power cut only loses these last minutes
    - after one month the points are gathered by hour, and after two years they are removed: see get_kept_durations

    example:
    manager = MeasureHistoryManager.create_computer_manager(historyDirectory)

    manager.record_measure(sensor.uuid, MEASURE_SENSOR_TEMPERATURE, 21.5, "°C", room.placeId, "Capteur du salon")
    manager.get_history(sensor.uuid, MEASURE_SENSOR_TEMPERATURE)         -> MeasureHistory of the last 24 hours
    manager.get_place_history(room.placeId, MEASURE_SENSOR_TEMPERATURE, startDatetime, endDatetime)

    for record the sensors of the house alone: see MeasureMonitor

    security:
    the measures are never in the log, in an event or in an error: only the type, the source and the number of points
```

**Attributs ajoutés par cette classe**

| Attribut | Modifiable | Description |
| --- | --- | --- |
| `waitingPointsCount` | non | number of points which wait for the next writing (int) |

**Méthodes ajoutées par cette classe**

#### `create_computer_manager` *(statique)*

```python
create_computer_manager(historyDirectory: str)
```

```text
method used by the programs for share the history kept in a folder of this computer
(if it can not be read, nothing is recorded: see is_available)
```

Renvoie : MeasureHistoryManager

#### `close`

```python
close()
```

```text
method used at the end of a program: the waiting measures are written, then the storage is closed
```

Renvoie : bool (False if the manager is locked or not open, or if the measures can not be written: nothing is closed)

#### `record_measure`

```python
record_measure(sourceId: str, measureType: str, measure: float, unit: str = '', placeId: str = '', sourceName: str = '', measureDatetime: datetime = None)
```

```text
record a measure: it waits in the memory, then it is written with the others
    - sourceId: what measures, example: the uuid of a device. unit: "" for the usual one of the type
    - placeId: place of the source, "" if it has no place. measureDatetime: None for now
```

Renvoie : bool (False if the manager is locked or not open, or if a value is not conform)

#### `build_element`

```python
build_element(measureType: str, unit: str, sourceId: str, placeId: str, sourceName: str)
```

```text
method used by record_measure for describe the history of a measure
```

Renvoie : dict (None if a value is not conform)

#### `is_save_needed`

```python
is_save_needed()
```

```text
know if the waiting measures must be written now
```

Renvoie : bool

#### `save_measures`

```python
save_measures()
```

```text
write the waiting measures, with only one writing: called alone every 15 minutes, and by the program before its end
(if they can not be written, they wait for the next time)
```

Renvoie : bool (True if nothing waits anymore)

#### `forget_oldest_points`

```python
forget_oldest_points()
```

```text
method used when the measures can not be written: the memory of the program must not grow without end, see MEASURE_HISTORY_MAX_WAITING_POINTS
```

Renvoie : int (number of forgotten points)

#### `get_kept_durations`

```python
get_kept_durations()
```

```text
know how long the points are kept, written again by a mod for keep them longer or not as long
```

Renvoie : tuple (duration of the points of 5 minutes, duration of the points of one hour, in seconds)

#### `clean_histories`

```python
clean_histories()
```

```text
gather and remove the old points: called alone once a day
```

Renvoie : bool (False if the manager is locked or not open, or if the history can not be written)

#### `get_elements`

```python
get_elements()
```

```text
get the description of all the histories, the ones which are not yet written too
```

Renvoie : list(dict) (None if they can not be read)

#### `get_histories`

```python
get_histories()
```

```text
get all the histories without their points, for propose them to the user
(a source which was in two places has two histories)
```

Renvoie : list(MeasureHistory) (\[\] if they can not be read, see is\_available)

#### `get_source_measures`

```python
get_source_measures(sourceId: str)
```

```text
get the types of the measures known for a source
```

Renvoie : list(str) (example: \["humidity", "temperature"\])

#### `get_place_measures`

```python
get_place_measures(placeId: str)
```

```text
get the types of the measures known for a place
```

Renvoie : list(str) (example: \["humidity", "temperature"\])

#### `get_history`

```python
get_history(sourceId: str, measureType: str, startDatetime: datetime = None, endDatetime: datetime = None)
```

```text
get the history of a source, in all the places where it was
(endDatetime: None for now, startDatetime: None for one day before the end)
```

Renvoie : MeasureHistory (without point if nothing was measured, None if the period is not conform or if it can not be read)

#### `get_place_history`

```python
get_place_history(placeId: str, measureType: str, startDatetime: datetime = None, endDatetime: datetime = None)
```

```text
get the history of a room or of an exterior, calculated from all the sources which were in it
(the average of the sources, or their sum for the power and the energy, like PlaceTool)
```

Renvoie : MeasureHistory (without point if nothing was measured, None if the period is not conform or if it can not be read)

#### `read_history`

```python
read_history(elements: list, description: dict, startDatetime: datetime, endDatetime: datetime)
```

```text
method used by the get methods for read the points of several histories and make only one of them
```

Renvoie : MeasureHistory (None if the period is not conform or if the points can not be read)

#### `read_sources_points`

```python
read_sources_points(elements: list, startTime: int, endTime: int, pointDuration: int)
```

```text
method used by read_history for get the points of each source, the ones which are not yet written too
```

Renvoie : dict ({sourceId: {time: numbers}}, None if they can not be read)

#### `build_history`

```python
build_history(element: dict, pointDuration: int = 300, points: list = None)
```

```text
build the class given to the programs, written again by a mod which has its own one
```

Renvoie : MeasureHistory

#### `remove_source_histories`

```python
remove_source_histories(sourceId: str, measureType: str = '')
```

```text
remove the past of a source, example: a device which was given to someone else
(measureType: "" for all its measures. The history begins again if the source still measures)
```

Renvoie : bool (False if the manager is locked, if nothing is known, or if the history can not be written)

#### `emit_history_event`

```python
emit_history_event(operation: str, element: dict = None, subEvent: str = '', extraData: dict = None)
```

```text
create an event about a history and emit it: it is written in the log and given to on_event
    - element: description of the history, None if the event is not about only one history
    - extraData: details of the event, example: number of written points. Never the measures
```

Renvoie : bool (False if on\_event failed)

**Méthodes de ses mères réécrites par cette classe** : `open`, `get_event_classes`, `get_event_text`

## MeasureHistoryStorage

Fichier : [`classes/storages/measureHistoryStorage.py`](../../../classes/storages/measureHistoryStorage.py) · Hérite de : `ElementStorage`

```text
class which keeps the history of the measures in a database: one file, without any program to install (sqlite3 is given with python)

    why not the encrypted file of the other elements: it is written again completely at each change, and a history has millions of numbers
    a database only writes the new points, which protects the memory card of a Raspberry Pi, and it is not damaged by a power cut

    an element is a history: {"uuid", "type", "unit", "sourceId", "sourceName", "placeId"}, created by save_points with its first points
    the points of a history are read and written by the points methods, see MeasureHistoryTool for their numbers

    example:
    storage = MeasureHistoryStorage(storageName="measures", storagePath="/home/tetrew/.senna/measures/measures.db", readOnly=False)
    storage.open()
    storage.save_points([{"element": {"uuid": "...", "type": "temperature", ...}, "points": {600: [42, 2, 20, 22]}}])
    storage.read_points(["..."], 0, 3600, 300)       -> {"...": {600: [42, 2, 20, 22]}}

    security:
    the file is not encrypted, only the user of the computer can read it: no secret value must be given to it

    limits:
    change_data, save_element and change_element write nothing: a history can not exist without points
```

**Paramètres de création ajoutés par cette classe**

- `storagePath: str = ''`

**Attributs ajoutés par cette classe**

| Attribut | Modifiable | Description |
| --- | --- | --- |
| `storagePath` | oui | path of the database, "" for keep it in the memory of the program (str) |

**Méthodes ajoutées par cette classe**

#### `open`

```python
open()
```

```text
open the database, the first time the folder and the file are created
```

Renvoie : bool (False if the file can not be used: it is damaged, or it is not a history)

#### `close`

```python
close()
```

```text
close the database: open can open it again
```

Renvoie : bool (False if it was not open)

#### `create_tables`

```python
create_tables()
```

```text
method used by open for create the tables of a new database
    - histories: one line for each history
    - points: one line for each point, sorted by history then by time: a reading only looks at the lines of its period
```

Renvoie : None

#### `read_rows`

```python
read_rows(request: str, values: tuple = ())
```

```text
read lines of the database
```

Renvoie : list(tuple) (None if they can not be read)

#### `write_rows`

```python
write_rows(method, *values)
```

```text
change the database: everything is written, or nothing if there is an error
(method: it receives the connection then the values)
```

Renvoie : object returned by the method (None if nothing is written)

#### `save_points`

```python
save_points(histories: list)
```

```text
add points to histories, with only one writing. A point which already exists is gathered with the new one
(histories: [{"element": history, "points": {time: [total, number of measures, smallest one, biggest one]}}], points of MEASURE_HISTORY_POINT_DURATION)
```

Renvoie : bool (False if nothing is written)

#### `put_points`

```python
put_points(connection: Connection, histories: list)
```

```text
method used by save_points for change the database
```

Renvoie : int (number of points)

#### `read_points`

```python
read_points(historiesUuids: list, startTime: int, endTime: int, pointDuration: int)
```

```text
read the points of histories during a period, gathered by points of pointDuration
(startTime is in the period, endTime is not)
```

Renvoie : dict ({uuid: {time: \[total, number of measures, smallest one, biggest one\]}}, None if they can not be read)

#### `remove_histories`

```python
remove_histories(historiesUuids: list)
```

```text
remove histories with all their points, with only one writing
```

Renvoie : bool (False if none of them exists or if the database can not be written)

#### `take_histories`

```python
take_histories(connection: Connection, historiesUuids: list)
```

```text
method used by remove_histories for change the database
```

Renvoie : int (number of removed histories)

#### `clean_points`

```python
clean_points(gatheringTime: int, oldestTime: int)
```

```text
lighten the database: the points older than gatheringTime are gathered by hour, and the ones older than oldestTime are removed
(a history without any point is removed too)
```

Renvoie : dict ({"gatheredPointsCount": int, "removedPointsCount": int, "removedHistoriesCount": int}, None if nothing is written)

#### `gather_old_points`

```python
gather_old_points(connection: Connection, gatheringTime: int, oldestTime: int)
```

```text
method used by clean_points for change the database
```

Renvoie : dict ({"gatheredPointsCount": int, "removedPointsCount": int, "removedHistoriesCount": int})

**Méthodes de ses mères réécrites par cette classe** : `is_ready`, `read_data`, `write_data`, `remove_element`, `update`, `to_dict`, `from_dict`

## MeasureHistoryTool

Fichier : [`classes/tools/measureHistoryTools/measureHistoryTool.py`](../../../classes/tools/measureHistoryTools/measureHistoryTool.py) · Hérite de : `Tool`

```text
class contained all basic information/functinality of a measure history tool

    it does the calculations of the history of the measures, it reads and writes nothing:
    - the numbers of a point are kept in a list: [total of the measures, number of measures, smallest one, biggest one]
    - so two points can be gathered without losing anything: 12 points of 5 minutes give the real average of their hour

    example:
    numbers = MeasureHistoryTool.add_measure(None, 20)          # [20, 1, 20, 20]
    numbers = MeasureHistoryTool.add_measure(numbers, 22)       # [42, 2, 20, 22]
    MeasureHistoryTool.build_points({600: numbers})             # [{"time": 600, "value": 21, "minimum": 20, "maximum": 22}]
```

**Méthodes ajoutées par cette classe**

#### `get_clean_text` *(statique)*

```python
get_clean_text(text: str)
```

```text
get a text accepted by MeasureHistory: the name of a device can be too long or contain an invisible character
```

Renvoie : str ("" if the value is not a text)

#### `get_history_uuid` *(statique)*

```python
get_history_uuid(measureType: str, unit: str, sourceId: str, placeId: str)
```

```text
get the identifier of a history: always the same one for the same values, in all the programs
(a sensor moved to another room begins another history: the past of a room is never mixed with the past of another one)
```

Renvoie : str

#### `get_timestamp` *(statique)*

```python
get_timestamp(value: datetime = None)
```

```text
get the number of seconds since 1970 in UTC
(None: now. A datetime without timezone is in the local time of the computer)
```

Renvoie : int (None if the value is not a usable datetime)

#### `get_point_time` *(statique)*

```python
get_point_time(timestamp: int, pointDuration: int)
```

```text
get the beginning of the point which contains a moment

    example:
        1000, 300 -> 900
```

Renvoie : int

#### `choose_point_duration` *(statique)*

```python
choose_point_duration(startTime: int, endTime: int, currentTime: int = None)
```

```text
choose the duration of the points for show a period: enough points for a beautiful curve, never too many for a small computer
(the points of 5 minutes are only kept one month: an older period is shown with the ones of one hour. currentTime: None for now)
```

Renvoie : int (in seconds)

#### `add_measure` *(statique)*

```python
add_measure(numbers: list, measure: float)
```

```text
add a measure to the numbers of a point
(numbers: None for a new point)
```

Renvoie : list (\[total, number of measures, smallest one, biggest one\])

#### `gather_numbers` *(statique)*

```python
gather_numbers(numbers: list, otherNumbers: list)
```

```text
gather the numbers of two points
(numbers: None if there is only the other point)
```

Renvoie : list (\[total, number of measures, smallest one, biggest one\])

#### `gather_points` *(statique)*

```python
gather_points(points: dict, otherPoints: dict, pointDuration: int)
```

```text
add points to others, each one goes in the point which contains its beginning
(points: {time: numbers}, changed by the method)
```

Renvoie : dict (points)

#### `combine_sources` *(statique)*

```python
combine_sources(sourcesPoints: list, isSummed: bool)
```

```text
get only one list of points from the ones of several sources: all the sensors of a room
    - sourcesPoints: list of {time: numbers}
    - isSummed: True for add them (two plugs of 100 W use 200 W), False for their average. A source which did not measure is ignored
```

Renvoie : dict ({time: numbers})

#### `build_points` *(statique)*

```python
build_points(points: dict)
```

```text
get the points given to MeasureHistory
```

Renvoie : list(dict) (\[{"time": int, "value": int or float, "minimum": int or float, "maximum": int or float}\], the oldest first)
