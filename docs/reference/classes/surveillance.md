# Référence : Surveillance

> Page générée par [`docs/generateReference.py`](https://github.com/tetrew88/senna/blob/master/docs/generateReference.py) : ne pas la modifier à la main.

[Sommaire de la référence](../README.md)

Classes de cette page : [`Monitor`](#monitor) · [`DomicileMonitor`](#domicilemonitor) · [`EventMonitor`](#eventmonitor) · [`HomeAutomationDeviceMonitor`](#homeautomationdevicemonitor) · [`MeasureMonitor`](#measuremonitor) · [`ModMonitor`](#modmonitor) · [`NetworkMonitor`](#networkmonitor) · [`PlaceMonitor`](#placemonitor) · [`ProcessMonitor`](#processmonitor) · [`ProgrammedTaskMonitor`](#programmedtaskmonitor) · [`ProtocolMonitor`](#protocolmonitor) · [`ScenarioMonitor`](#scenariomonitor) · [`SystemMonitor`](#systemmonitor) · [`UserMonitor`](#usermonitor) · [`ApplicationMonitor`](#applicationmonitor)

## Monitor

Fichier : [`classes/monitors/monitor.py`](../../../classes/monitors/monitor.py) · Hérite de : `MainClass`

```text
class contained all basic information/functionality of all monitor of the core:
a monitor checks something at regular intervals, in the background: the program which starts it continues during this time
```

**Paramètres de création ajoutés par cette classe**

- `monitorName: str = ''`
- `monitorInterval: float = 5.0`
- `logFilePath: str = ''`

**Attributs ajoutés par cette classe**

| Attribut | Modifiable | Description |
| --- | --- | --- |
| `monitorName` | oui | name of the monitor, written in its log (str) |
| `monitorInterval` | oui | duration between two checks, in seconds (float) |
| `logFilePath` | oui | path of the log where the events are written, "" for write nothing (str) |
| `monitorIsRunning` | non | allow to know if the monitor works in the background (bool) |
| `monitorCheckCount` | non | number of checks done (int) |
| `monitorLastCheckDatetime` | non | datetime of the last check, in UTC (datetime (None: no check done)) |

**Méthodes ajoutées par cette classe**

#### `start`

```python
start()
```

```text
start the monitor in the background: the first check is done immediately
(the monitor ends with the program: use wait at the end of a program which only has its monitor to do)
```

Renvoie : bool (False if the monitor is locked, already started, or if the computer refuses to start it)

#### `stop`

```python
stop(timeout: float = 10)
```

```text
stop the monitor: the check in progress is finished before
(timeout: maximum duration in seconds given to the check in progress)
```

Renvoie : bool (True if the monitor is stopped, False if it is locked, not started, or if the check in progress is too long)

#### `wait`

```python
wait(timeout: float = None)
```

```text
wait for the end of the monitor: the program does nothing else during this time
(timeout: maximum duration in seconds, None for wait without limit)
```

Renvoie : bool (True if the monitor is stopped)

#### `run_checks`

```python
run_checks(stopRequest: Event)
```

```text
method executed in the background by start: it does the checks until the stop
(an error never stops the monitor: check gives it to on_event and the next check is done)
```

Renvoie : None

#### `check`

```python
check()
```

```text
do one check immediately, the monitor does not need to be started
```

Renvoie : bool (True if all is good)

#### `execute_check`

```python
execute_check()
```

```text
work of the monitor, called at each check: written again by each monitor
```

Renvoie : bool (True if all is good)

#### `on_event`

```python
on_event(event: Event)
```

```text
method called for each event and each error of the monitor: written again for react to them (send an alert, warn another program...)
(it is called during the check: a long work delays the next checks)

    example:
        class MyMonitor(ProcessMonitor):
            def on_event(self, event):
                if isinstance(event, ProcessCrashed):
                    print(event.targetProcessName)
```

Renvoie : None

#### `get_event_classes`

```python
get_event_classes()
```

```text
get the classes of the events of the monitor: written again by a monitor which has its own events
(imported here and not at the beginning of the file: these events import the class Monitor)
```

Renvoie : dict ({name of the operation: class of the event})

#### `get_event_text`

```python
get_event_text(event: Event)
```

```text
get the text of an event written in the log
```

Renvoie : str

#### `get_event_log_level`

```python
get_event_log_level(event: Event)
```

```text
get the level of an event in the log
```

Renvoie : str (see LOG\_LEVELS)

#### `emit_event`

```python
emit_event(event: Event)
```

```text
write an event in the log, then give it to on_event
(an error in the on_event of a mod never stops the monitor: it is only written in the log)
```

Renvoie : bool (False if on\_event failed)

#### `emit_monitor_event`

```python
emit_monitor_event(operation: str, subEvent: str = '')
```

```text
create an event about the monitor and emit it
(operation: key of get_event_classes, example: "started")
```

Renvoie : bool

#### `write_log`

```python
write_log(message: str, level: str = 'INFO')
```

```text
write a message in the log of the monitor
(the folder of the log is created if it does not exist, and a log too big becomes an archive)
```

Renvoie : bool (False if the monitor has no log, or if the log can not be written)

#### `get_log_file`

```python
get_log_file()
```

```text
get the log of the monitor, with its informations
```

Renvoie : LogFile (None if the monitor has no log)

**Méthodes de ses mères réécrites par cette classe** : `update`, `to_dict`, `from_dict`

## DomicileMonitor

Fichier : [`classes/monitors/domicileMonitor.py`](../../../classes/monitors/domicileMonitor.py) · Hérite de : `Monitor`

```text
class which watches the domiciles of a DomicileManager and signals their changes, even if another program made them
(it only signals: it never changes a domicile)

    example:
        class MyMonitor(DomicileMonitor):
            def on_event(self, event):
                if isinstance(event, DomicileStatusChanged):
                    print(event.targetDomicileName, event.domicileOldValue, event.domicileNewValue)

        monitor = MyMonitor(monitorName="domiciles", readOnly=False)
        monitor.set_domicile_manager(manager)
        monitor.start()
```

**Attributs ajoutés par cette classe**

| Attribut | Modifiable | Description |
| --- | --- | --- |
| `domicileManager` | non | manager of the watched domiciles, see set\_domicile\_manager (DomicileManager (None: nothing is watched)) |
| `monitorDomicileCount` | non | number of domiciles, seen at the last check (int) |
| `monitorPlaceCount` | non | number of places (rooms and exteriors) of these domiciles (int) |

**Méthodes ajoutées par cette classe**

#### `set_domicile_manager`

```python
set_domicile_manager(domicileManager: DomicileManager)
```

```text
give the manager of the domiciles to watch, the monitor only reads them
```

Renvoie : bool (False if the monitor is locked, or if the value is not a manager)

#### `forget_checks`

```python
forget_checks()
```

```text
forget the previous checks: the next one learns the domiciles again, without signal them
```

Renvoie : None

#### `get_watched_domiciles`

```python
get_watched_domiciles()
```

```text
get the domiciles seen at the last check
```

Renvoie : list(Domicile)

#### `signal_domiciles_changes`

```python
signal_domiciles_changes(domiciles: list, damagedUuids: list)
```

```text
method used by execute_check for signal the new domiciles, the changed ones and the removed ones
```

Renvoie : None

#### `signal_damaged_domiciles`

```python
signal_damaged_domiciles(damagedUuids: list)
```

```text
method used by execute_check for signal one time each domicile which can not be read any more
```

Renvoie : None

**Méthodes de ses mères réécrites par cette classe** : `execute_check`, `get_event_classes`, `get_event_text`

## EventMonitor

Fichier : [`classes/monitors/eventMonitor.py`](../../../classes/monitors/eventMonitor.py) · Hérite de : `Monitor`

```text
class which follows the events of the other classes and signals the unusual situations: repeated errors, too many events, silent sources, untreated errors
(it only signals: it never modifies, treats or blocks an event)
```

**Paramètres de création ajoutés par cette classe**

- `maxRepeatedErrors: int = 5`
- `repeatedErrorPeriod: float = 600.0`
- `maxSourceEvents: int = 300`
- `sourceEventPeriod: float = 60.0`
- `untreatedErrorDelay: float = 0.0`

**Attributs ajoutés par cette classe**

| Attribut | Modifiable | Description |
| --- | --- | --- |
| `maxRepeatedErrors` | oui | number of times the same error of the same source can come during the period before the alert (int (0: not checked)) |
| `repeatedErrorPeriod` | oui | duration of this period, in seconds: the alert ends after a whole period without this error (float) |
| `maxSourceEvents` | oui | number of events a source can give during the period before the alert (int (0: not checked)) |
| `sourceEventPeriod` | oui | duration of this period, in seconds: the alert ends when there are less than half of the events (float) |
| `untreatedErrorDelay` | oui | duration given to the program for treat an error, in seconds, see treat of Event (float (0: not checked)) |
| `monitorEventCount` | non | number of received events, without the ignored ones (int) |
| `monitorErrorCount` | non | number of errors in these events, see is\_error (int) |
| `monitorLastEventDatetime` | non | datetime of the last received event, in UTC (datetime (None: no event)) |
| `monitorAlertCount` | non | number of alerts in progress (int) |

**Méthodes ajoutées par cette classe**

#### `get_recent_count` *(statique)*

```python
get_recent_count(times, period: float, now: float)
```

```text
count the times which are in the period
(times and now are given by time.monotonic: clock which never goes back, even if the hour of the computer is changed)
```

Renvoie : int

#### `receive_event`

```python
receive_event(event: Event)
```

```text
give an event to the monitor: call it in the on_event of each class to follow
    - the event is only counted here, the alerts are given by the next check: the class which calls never waits
    - a locked monitor continues to receive

    example:
        class MyServer(NetworkServer):
            def on_event(self, event):
                eventMonitor.receive_event(event)
```

Renvoie : bool (False if the value is not an event, or if the event is ignored)

#### `count_name`

```python
count_name(counts: dict, name: str)
```

```text
method used by receive_event for count an event under a name
(too many different names: the new ones are counted together, under OTHER_EVENT_NAMES)
```

Renvoie : None

#### `add_event_time`

```python
add_event_time(eventTimes: dict, eventName: str, sourceName: str, maxCount: int, period: float, now: float)
```

```text
method used by receive_event for keep the time of an event
(only the last times are kept: when the oldest one is in the period, the limit is reached)
```

Renvoie : None

#### `is_event_ignored`

```python
is_event_ignored(event: Event)
```

```text
know if an event must not be followed: written again for ignore other events
(keep the result of the EventMonitor: without it, two monitors which follow each other would never stop)

    example:
        class MyEventMonitor(EventMonitor):
            def is_event_ignored(self, event):
                return EventMonitor.is_event_ignored(self, event) or isinstance(event, MessageReceived)
```

Renvoie : bool

#### `is_error`

```python
is_error(event: Event)
```

```text
know if an event announces a problem: written again for add or remove some events
(an Error, a crash, or an event whose level is medium or high, example: HostUnreachable)
```

Renvoie : bool

#### `watch_source`

```python
watch_source(sourceName: str, maxSilence: float = 0)
```

```text
be warned when a source does not give any event anymore
    - sourceName: sourceName of the class which gives the events
    - maxSilence: duration in seconds without event before the alert, it starts now
```

Renvoie : bool (False if the monitor is locked, or if a value is not conform)

#### `unwatch_source`

```python
unwatch_source(sourceName: str)
```

```text
stop to watch the silence of a source, its events are still counted
```

Renvoie : bool (False if the monitor is locked, or if the source is not watched)

#### `get_watched_sources`

```python
get_watched_sources()
```

```text
get the sources watched by watch_source
```

Renvoie : dict ({name of the source: maximum duration of its silence, in seconds})

#### `get_event_counts`

```python
get_event_counts()
```

```text
get the number of received events of each class
```

Renvoie : dict ({name of the class: number of events})

#### `get_source_counts`

```python
get_source_counts()
```

```text
get the number of received events of each source
```

Renvoie : dict ({name of the source: number of events})

#### `get_untreated_errors`

```python
get_untreated_errors()
```

```text
get the errors which wait for treat since more than untreatedErrorDelay, the oldest first
(these are the received events, not copies: the program can call their treat method)
```

Renvoie : list of Event

#### `get_alerts`

```python
get_alerts()
```

```text
get the alerts in progress
```

Renvoie : dict ({name of the alert: event which started it})

#### `get_alert_name`

```python
get_alert_name(alertName: str, eventName: str = '', sourceName: str = '')
```

```text
get the name of an alert: each error and each source has its own alerts
(alertName: REPEATED_ERROR_ALERT, EVENT_FLOOD_ALERT, SILENT_SOURCE_ALERT or UNTREATED_ERROR_ALERT)
```

Renvoie : str (example: "repeatedError: HostUnreachable: garage")

#### `reset_counts`

```python
reset_counts()
```

```text
start again all the counts from 0 (the alerts in progress and the watched sources do not change)
```

Renvoie : bool (False if the monitor is locked)

#### `check_repeated_errors`

```python
check_repeated_errors()
```

```text
check the errors which come back again and again
(the alert ends after a whole period without this error)
```

Renvoie : bool (True if there is no alert)

#### `check_event_floods`

```python
check_event_floods()
```

```text
check the number of events of each source
(the alert ends when there are less than half of the maximum: a number which moves around only one limit would give an alert at each check)
```

Renvoie : bool (True if there is no alert)

#### `check_event_times`

```python
check_event_times(alertName: str, eventTimes: dict, period: float, normalCount: float)
```

```text
method used by check_repeated_errors and check_event_floods: start the alerts whose limit is reached, end the others
(normalCount: the alert ends when there are less events than this number in the period)
```

Renvoie : bool (True if there is no alert)

#### `check_silent_sources`

```python
check_silent_sources()
```

```text
check the silence of the sources given to watch_source
```

Renvoie : bool (True if there is no alert)

#### `check_untreated_errors`

```python
check_untreated_errors()
```

```text
check the errors which wait for treat since too long: only one alert for all of them, see get_untreated_errors
```

Renvoie : bool (True if there is no alert)

#### `end_unwatched_alerts`

```python
end_unwatched_alerts(alertName: str, watchedNames: list)
```

```text
end the alerts of what is not watched anymore: source removed by unwatch_source, or setting changed
(alertName: only the alerts of this kind are checked)
```

Renvoie : list of str (names of the ended alerts)

#### `update_alert`

```python
update_alert(alertName: str, name: str, isAlert: bool, eventName: str = '', sourceName: str = '', eventCount: int = 0, subEvent: str = '')
```

```text
start or end an alert and emit its event, nothing is done if the situation does not change
    - alertName: kind of alert, its classes are the "alertNameDetected" and the "alertNameEnded" of get_event_classes
    - name: name of the alert in get_alerts, see get_alert_name
```

Renvoie : str (ALERT\_STARTED, ALERT\_ENDED or ALERT\_UNCHANGED)

**Méthodes de ses mères réécrites par cette classe** : `execute_check`, `get_event_classes`, `get_event_text`, `get_event_log_level`, `update`, `to_dict`, `from_dict`

## HomeAutomationDeviceMonitor

Fichier : [`classes/monitors/homeAutomationDeviceMonitor.py`](../../../classes/monitors/homeAutomationDeviceMonitor.py) · Hérite de : `Monitor`

```text
class which watches the devices of a HomeAutomationDeviceManager and signals the ones which do not answer anymore and the contents asked which are never confirmed
(it only signals: it never changes a device and never sends an order, the program decides)
```

**Paramètres de création ajoutés par cette classe**

- `deviceAnswerLimit: float = 60.0`
- `deviceSilenceLimit: float = 86400.0`

**Attributs ajoutés par cette classe**

| Attribut | Modifiable | Description |
| --- | --- | --- |
| `deviceAnswerLimit` | oui | duration given to a device for confirm a content asked, and for give its first answer after the start of the monitor, in seconds (float) |
| `deviceSilenceLimit` | oui | duration without any sign of a device before the alert, in seconds (float) |
| `deviceManager` | non | manager of the watched devices, see set\_device\_manager (HomeAutomationDeviceManager (None: nothing is watched)) |
| `monitorDeviceCount` | non | number of devices, seen at the last check (int) |
| `monitorReachableDeviceCount` | non | number of devices which answer, seen at the last check (int) |

**Méthodes ajoutées par cette classe**

#### `set_device_manager`

```python
set_device_manager(deviceManager: HomeAutomationDeviceManager)
```

```text
give the manager of the devices to watch, the monitor only reads them
```

Renvoie : bool (False if the monitor is locked, or if the value is not a manager)

#### `forget_checks`

```python
forget_checks()
```

```text
forget the previous checks: the next one learns the devices again
```

Renvoie : None

#### `get_device_state`

```python
get_device_state(deviceUuid: str)
```

```text
get the state of a device at the last check: "unknown" (it did not answer yet), "reachable" or "unreachable"
```

Renvoie : str ("" if the device is not watched)

#### `get_unreachable_devices`

```python
get_unreachable_devices()
```

```text
get the devices in alert at the last check
```

Renvoie : list(HomeAutomationDevice)

#### `get_silence_limit`

```python
get_silence_limit(device: HomeAutomationDevice)
```

```text
get the duration without sign allowed for a device, written again by a mod which knows its devices
(a device which sleeps between two uses, a remote control for example: its silence is normal)
```

Renvoie : float (in seconds, math.inf: no limit)

#### `get_answer_limit`

```python
get_answer_limit(device: HomeAutomationDevice, value: HomeAutomationDeviceValue)
```

```text
get the duration given to a device for confirm a value, written again by a mod which knows its devices
(example: a radiator with a battery only listens every 5 minutes, its protocol gives this duration)
```

Renvoie : float (in seconds, math.inf: no limit)

#### `check_devices`

```python
check_devices()
```

```text
check all the devices of the manager
(an error on a device does not prevent the check of the others)
```

Renvoie : bool (True if there is no alert)

#### `check_device`

```python
check_device(device: HomeAutomationDevice)
```

```text
check one device: its silence, then its waiting values
```

Renvoie : bool (True if there is no alert)

#### `check_silence`

```python
check_silence(watched: dict)
```

```text
method used by check_device for know if the device answers, and signal the change
(the durations are measured by the monitor: a change of the hour of the computer gives no alert)
```

Renvoie : None

#### `change_device_state`

```python
change_device_state(watched: dict, state: str, subEvent: str = '')
```

```text
change the state of a device, before its event: on_event already sees the new state
```

Renvoie : None

#### `check_requests`

```python
check_requests(watched: dict)
```

```text
method used by check_device for signal the contents asked since too long
```

Renvoie : bool (True if no request is expired)

#### `emit_device_event`

```python
emit_device_event(eventClass: type, device: HomeAutomationDevice, subEvent: str = '')
```

```text
create an event about a device and emit it
```

Renvoie : bool

#### `emit_request_expired`

```python
emit_request_expired(device: HomeAutomationDevice, value: HomeAutomationDeviceValue, content)
```

```text
create the event of a request which is not confirmed, and emit it
(the event contains the confirmed content and the asked one, except if the value is secret)
```

Renvoie : bool

**Méthodes de ses mères réécrites par cette classe** : `run_checks`, `execute_check`, `get_event_classes`, `get_event_text`, `update`, `to_dict`, `from_dict`

## MeasureMonitor

Fichier : [`classes/monitors/measureMonitor.py`](../../../classes/monitors/measureMonitor.py) · Hérite de : `Monitor`

```text
class which looks at the sensors regularly and gives their measures to the history

    the sensors, but also the plugs, the thermostats...: all the devices which measure something, see PlaceTool.is_measuring_device
    a device which does not answer anymore is not recorded: its curve has a hole, never an old value

    example:
    monitor = MeasureMonitor(monitorName="measures", readOnly=False)
    monitor.set_device_manager(deviceManager)
    monitor.set_history_manager(MeasureHistoryManager.create_computer_manager(historyDirectory))
    monitor.start()

    at the end of the program, for write the last measures:
        monitor.stop()
```

**Attributs ajoutés par cette classe**

| Attribut | Modifiable | Description |
| --- | --- | --- |
| `deviceManager` | non | manager of the sensors, see set\_device\_manager (HomeAutomationDeviceManager (None: nothing is recorded)) |
| `historyManager` | non | manager which keeps the measures, see set\_history\_manager (MeasureHistoryManager (None: nothing is recorded)) |
| `monitorSensorCount` | non | number of devices which gave a measure at the last check (int) |
| `monitorMeasureCount` | non | number of measures recorded at the last check (int) |

**Méthodes ajoutées par cette classe**

#### `set_device_manager`

```python
set_device_manager(deviceManager: HomeAutomationDeviceManager)
```

```text
give the manager of the sensors, the monitor only reads them
```

Renvoie : bool (False if the monitor is locked, or if the value is not a manager)

#### `set_history_manager`

```python
set_history_manager(historyManager: MeasureHistoryManager)
```

```text
give the manager which keeps the measures
```

Renvoie : bool (False if the monitor is locked, or if the value is not a manager)

#### `is_recorded`

```python
is_recorded(device: HomeAutomationDevice, measureType: str)
```

```text
know if a measure must be recorded, written again by a mod for ignore a device or a type of measure
```

Renvoie : bool

#### `record_sensor`

```python
record_sensor(sensor: HomeAutomationDevice, device: HomeAutomationDevice)
```

```text
method used by execute_check for record the measures of a device, or of a part of a MultiDevice
(device: the real device, a part without place or without name uses its ones)
```

Renvoie : tuple (number of recorded measures, False if one of them was refused)

**Méthodes de ses mères réécrites par cette classe** : `stop`, `execute_check`, `get_event_classes`

## ModMonitor

Fichier : [`classes/monitors/modMonitor.py`](../../../classes/monitors/modMonitor.py) · Hérite de : `Monitor`

```text
class which watches the mods of a ModManager and signals those which are new, changed, removed or crashed
(it only signals: it never authorizes, enables or disables a mod, the user decides)
```

**Attributs ajoutés par cette classe**

| Attribut | Modifiable | Description |
| --- | --- | --- |
| `modManager` | non | manager of the watched mods, see set\_mod\_manager (ModManager (None: nothing is watched)) |
| `monitorModCount` | non | number of mods known by the manager (int) |
| `monitorEnabledModCount` | non | number of enabled mods (int) |

**Méthodes ajoutées par cette classe**

#### `set_mod_manager`

```python
set_mod_manager(modManager: ModManager)
```

```text
give the manager of the mods to watch
(the manager must not be locked: the monitor asks to it to read the new mods)
```

Renvoie : bool (False if the monitor is locked, or if the value is not a manager which can be used)

#### `get_unauthorized_mods`

```python
get_unauthorized_mods()
```

```text
get the mods to show to the user: at the last check they were not authorized, or a file changed
```

Renvoie : list of str (names of the mods)

#### `find_mods`

```python
find_mods()
```

```text
ask to the manager to read the new mods and the changed ones
(the manager reads all the files: it is asked only if a name, a size or a date changed)
```

Renvoie : list of str (names of the new mods)

#### `is_search_needed`

```python
is_search_needed()
```

```text
method used by find_mods for know if a mod must be read by the manager: it is new, or its files changed since the last search
(an enabled mod is ignored, like in the manager: it is read when it is disabled)
```

Renvoie : bool

#### `find_removed_mods`

```python
find_removed_mods()
```

```text
signal the mods whose folder does not exist anymore, and remove them from the manager
(an enabled mod continues: it is signaled immediately, and removed when it is disabled)
```

Renvoie : list of str (names of the signaled mods)

#### `check_mods`

```python
check_mods()
```

```text
check all the mods known by the manager
(an error on a mod does not prevent the check of the others)
```

Renvoie : bool (True if all is good)

#### `check_mod`

```python
check_mod(name: str)
```

```text
check one mod: its files, then its crashes
```

Renvoie : bool (True if the mod is authorized and if it is not crashed, False if the name is unknown)

#### `check_mod_files`

```python
check_mod_files(mod: Mod, watched: dict)
```

```text
method used by check_mod for signal a new mod, or a mod whose files are not the authorized ones anymore
(an authorization given or removed by the user is not signaled: the ModManager already does it)
(a file can be read while it is written: the mod is signaled again if its content changes after the event, the authorization of the first content is refused)
```

Renvoie : bool (True if the mod is authorized)

#### `check_mod_crash`

```python
check_mod_crash(mod: Mod, watched: dict)
```

```text
method used by check_mod for signal the last crash of a mod, only one time
(a mod which crashed, then enabled again before the check, is signaled too)
```

Renvoie : bool (True if the mod is not crashed)

#### `emit_mod_event`

```python
emit_mod_event(eventClass, mod: Mod)
```

```text
create an event about a mod and emit it
```

Renvoie : bool

**Méthodes de ses mères réécrites par cette classe** : `execute_check`, `get_event_classes`, `get_event_text`, `get_event_log_level`

## NetworkMonitor

Fichier : [`classes/monitors/networkMonitor.py`](../../../classes/monitors/networkMonitor.py) · Hérite de : `Monitor`

```text
class which watches computers of the network and warns when one of them does not answer, all is written in a log
(it only warns. The computers do not need senna: an internet box, a NAS, a printer or a web site can be watched)
```

**Paramètres de création ajoutés par cette classe**

- `hostFailureLimit: int = 3`
- `hostTimeout: float = 5.0`
- `hostSlowLimit: float = 0.5`
- `hostSlowNormalLimit: float = 0.3`

**Attributs ajoutés par cette classe**

| Attribut | Modifiable | Description |
| --- | --- | --- |
| `hostFailureLimit` | oui | number of bad checks which must follow each other before an alert, 1 for warn immediately (int) |
| `hostTimeout` | oui | maximum duration of the wait for the answer of a computer, in seconds (float) |
| `hostSlowLimit` | oui | response time from which a computer is slow, in seconds (float (more than hostTimeout: no alert)) |
| `hostSlowNormalLimit` | oui | response time under which a slow computer is normal again, in seconds (float) |
| `monitorHostCount` | non | number of watched computers (int) |
| `monitorReachableHostCount` | non | number of watched computers which answer, the slow ones are counted too (int) |
| `monitorDiscoveryIsRunning` | non | allow to know if the search of the computers of the network is started (bool) |

**Méthodes ajoutées par cette classe**

#### `get_host_names`

```python
get_host_names()
```

```text
get the names of the watched computers
```

Renvoie : list of str

#### `get_hosts`

```python
get_hosts()
```

```text
get the watched computers: these instances are the ones used by the monitor, each check updates them
```

Renvoie : list of Host

#### `get_host`

```python
get_host(name: str)
```

```text
get a watched computer: it is the instance used by the monitor, each check updates it
```

Renvoie : Host (None if the name is unknown)

#### `get_host_state`

```python
get_host_state(name: str)
```

```text
get the state of a watched computer at the last check
```

Renvoie : str ("" if the name is unknown)

#### `add_host`

```python
add_host(name: str, address: str, port: int)
```

```text
give a computer to watch, from the next check
    - name: name chosen for the computer, it is written in the events and in the log ("nas", "raspberry kitchen"...)
    - address: name or ip address of the computer, it is never written in the events and in the log
    - port: port of a program which always listens on this computer (80: web page, 443: secure web page, 22: ssh, 445: shared folders, 53: dns)

(the computers are never saved: give them again at each start of your program)
```

Renvoie : bool (False if a value is not conform, if the name is already used or if the monitor is locked)

#### `remove_host`

```python
remove_host(name: str)
```

```text
stop watching a computer
```

Renvoie : bool (False if the name is unknown or if the monitor is locked)

#### `create_host`

```python
create_host(name: str, address: str, port: int)
```

```text
create the Host of a computer, called by add_host: written again by a mod which has its own Host

    example:
        class RoomMonitor(NetworkMonitor):
            def create_host(self, name, address, port):
                return RoomHost(hostName=name, hostAddress=address, hostPort=port, readOnly=False)
```

Renvoie : Host (not locked: the monitor updates it at each check)

#### `start_discovery`

```python
start_discovery(secretKey: str = '', findExternalHosts: bool = True)
```

```text
start the search of the computers of the network in the background, the monitor does not need to be started
    - secretKey: key shared by the programs, "" for not recognize them. It is never saved with the monitor
    - findExternalHosts: True for also search the computers which do not use senna
    - each new computer gives the event HostDiscovered: at the start, there is one for each computer present
    - the list of the previous discovery is forgotten
```

Renvoie : bool (False if a value is not conform, if there is nothing to search, if the monitor is locked or if the discovery is already started)

#### `stop_discovery`

```python
stop_discovery()
```

```text
stop the search of the computers of the network, the list stays as it is
(the search in progress is not waited: it ends by itself and its result is ignored)
```

Renvoie : bool (False if the monitor is locked or if the discovery is not started)

#### `get_discovered_hosts`

```python
get_discovered_hosts()
```

```text
get the computers present on the network: the programs which use senna, then the other computers
(these instances are the ones used by the monitor, it updates them at each sign of the computer)
```

Renvoie : list of Host (SennaHost and ExternalHost)

#### `listen_senna_hosts`

```python
listen_senna_hosts(secretKey: str, stopRequest: Event)
```

```text
method executed in the background by start_discovery: it receives the announcements of the programs which use senna, until the stop
(an error never stops it: it is given to on_event and the listening continues)
```

Renvoie : None

#### `search_external_hosts`

```python
search_external_hosts(stopRequest: Event)
```

```text
method executed in the background by start_discovery: it searches the computers which do not use senna, again and again until the stop
(an error never stops it: it is given to on_event and the next search is done)
```

Renvoie : None

#### `handle_senna_host`

```python
handle_senna_host(host: SennaHost)
```

```text
method used when a program which uses senna announces itself
```

Renvoie : None

#### `handle_external_hosts`

```python
handle_external_hosts(hosts: list)
```

```text
method used after a search of the computers which do not use senna
(the computers of the programs which use senna are ignored: they are already in the list)
```

Renvoie : None

#### `register_discovered_host`

```python
register_discovered_host(key: tuple, host: Host)
```

```text
add a new computer to the list, or note that it is still there
(a computer with a cable and the wifi has two addresses: the first one is kept while it gives signs)
```

Renvoie : None

#### `forget_lost_hosts`

```python
forget_lost_hosts(family: str, delay: float)
```

```text
remove from the list the computers which give no sign anymore
    - family: "sennaHost" or "externalHost"
    - delay: duration without sign, in seconds
```

Renvoie : None

#### `get_discovered_host_name`

```python
get_discovered_host_name(host: Host)
```

```text
get the name of a discovered computer written in its events and in the log
(the network does not know the names of all the computers, and the address is never written)
```

Renvoie : str

#### `get_senna_addresses`

```python
get_senna_addresses()
```

```text
get the addresses of the computers which execute the programs which use senna, with all their network cards
```

Renvoie : list of str

#### `check_hosts`

```python
check_hosts()
```

```text
check all the watched computers
(they are asked at the same time: a computer which is off does not delay the others)
(an error on a computer does not prevent the check of the others)
```

Renvoie : bool (True if there is no alert)

#### `check_host`

```python
check_host(name: str, answer: dict = None)
```

```text
check one watched computer
(answer: given by ask_host, None for ask it now. It can also be the error met by ask_host)
```

Renvoie : bool (True if there is no alert, False if the computer is unreachable, slow, or not watched)

#### `ask_hosts`

```python
ask_hosts(names: list)
```

```text
ask an answer to several computers at the same time, MAX_HOST_CHECKS at most
```

Renvoie : dict ({name of the computer: answer given by ask\_host, or error met by ask\_host})

#### `ask_host`

```python
ask_host(host: Host)
```

```text
ask an answer to a computer: senna connects to its port, then closes the connection immediately
(written again by a mod for check the computers in another way. It is executed in several threads at the same time)
```

Renvoie : dict ({"state": str (see get\_host\_state of NetworkTool), "responseTime": float (in seconds, UNKNOWN\_RESPONSE\_TIME: unknown)})

#### `handle_host_response`

```python
handle_host_response(name: str, connectionState: str, responseTime: float = -0)
```

```text
method used when a computer has answered: its alert ends if it was unreachable, then its speed is checked
```

Renvoie : None

#### `handle_host_silence`

```python
handle_host_silence(name: str, connectionState: str)
```

```text
method used when a computer has not answered: the alert starts after hostFailureLimit checks without answer
(the reason is in the extraData of the event: {"hostConnectionState": "timeout"})
```

Renvoie : None

#### `check_host_speed`

```python
check_host_speed(name: str, responseTime: float, lastResponseTime: float = -0)
```

```text
know if a computer which answers is slow: the alert starts after hostFailureLimit slow answers
(an unknown response time is ignored: it starts nothing and ends nothing)
```

Renvoie : None

#### `change_host_state`

```python
change_host_state(name: str, state: str)
```

```text
change the state of a watched computer, before its event: on_event already sees the new state
```

Renvoie : str (previous state)

#### `emit_host_event`

```python
emit_host_event(eventClass, name: str, host: Host, **attributes)
```

```text
create an event about a watched computer and emit it
    - the name chosen for the computer is in the subEvent
    - **attributes: other attributes of the event, example: newState="unreachable"
```

Renvoie : bool

**Méthodes de ses mères réécrites par cette classe** : `stop`, `run_checks`, `execute_check`, `get_event_classes`, `get_event_text`, `get_event_log_level`, `update`, `to_dict`, `from_dict`

## PlaceMonitor

Fichier : [`classes/monitors/placeMonitor.py`](../../../classes/monitors/placeMonitor.py) · Hérite de : `Monitor`

```text
class which watches the rooms and the exteriors and signals the changes of their temperature, of their humidity, of their detections...
(it only signals: the values are calculated from the sensors by PlaceTool, and never written in the places)

    example:
        class MyMonitor(PlaceMonitor):
            def on_event(self, event):
                if isinstance(event, PlaceMeasureChanged) and event.placeAttributeName == MEASURE_SENSOR_TEMPERATURE:
                    print(event.targetPlaceName, event.placeOldValue, event.placeNewValue, event.extraData["unit"])

        monitor = MyMonitor(monitorName="places", readOnly=False)
        monitor.set_domicile_manager(domicileManager)
        monitor.set_device_manager(deviceManager)
        monitor.start()

        in the on_event of the device manager, for not wait for the next check:
            monitor.request_check()
```

**Attributs ajoutés par cette classe**

| Attribut | Modifiable | Description |
| --- | --- | --- |
| `domicileManager` | non | manager of the domiciles whose places are watched, see set\_domicile\_manager (DomicileManager (None: nothing is watched)) |
| `deviceManager` | non | manager of the sensors, see set\_device\_manager (HomeAutomationDeviceManager (None: nothing is watched)) |
| `monitorSensorCount` | non | number of sensors in the watched places (the silent ones too), seen at the last check (int) |
| `monitorPlaceCount` | non | number of watched places (rooms and exteriors), seen at the last check (int) |

**Méthodes ajoutées par cette classe**

#### `set_domicile_manager`

```python
set_domicile_manager(domicileManager: DomicileManager)
```

```text
give the manager of the domiciles whose places are watched, the monitor only reads them
```

Renvoie : bool (False if the monitor is locked, or if the value is not a manager)

#### `set_device_manager`

```python
set_device_manager(deviceManager: HomeAutomationDeviceManager)
```

```text
give the manager of the sensors, the monitor only reads them
```

Renvoie : bool (False if the monitor is locked, or if the value is not a manager)

#### `forget_checks`

```python
forget_checks()
```

```text
forget the previous checks: the next one learns the places again, without signal them
```

Renvoie : None

#### `get_watched_places`

```python
get_watched_places()
```

```text
get the places seen at the last check
```

Renvoie : list(Place)

#### `get_place_measures`

```python
get_place_measures(placeId: str)
```

```text
get the measures of a place at the last check
(for the values of now: HomeAutomationDeviceManager.get_place_measures)
```

Renvoie : dict (see PlaceTool.get\_place\_measures, {} if the place is not watched)

#### `get_place_detections`

```python
get_place_detections(placeId: str)
```

```text
get the detections of a place at the last check
(for the values of now: HomeAutomationDeviceManager.get_place_detections)
```

Renvoie : dict (see PlaceTool.get\_place\_detections, {} if the place is not watched)

#### `get_measure_step`

```python
get_measure_step(place: Place, measureType: str)
```

```text
get the change of a measure which deserves an event, written again by a mod
(the change is counted since the last event: a slow change is signaled too)
```

Renvoie : int or float (0: each change)

#### `request_check`

```python
request_check()
```

```text
ask a check now to the started monitor, without waiting for it: it can be called by the on_event of a manager
```

Renvoie : bool (False if the monitor is not started)

#### `read_places`

```python
read_places()
```

```text
method used by execute_check for update the list of the watched places: the new ones are added and the removed ones are forgotten
```

Renvoie : bool (False if they can not be read: the last known ones are kept)

#### `check_place`

```python
check_place(watched: dict, devices: list)
```

```text
method used by execute_check for calculate the values of a place, then signal the changes
```

Renvoie : None

#### `signal_measures`

```python
signal_measures(watched: dict)
```

```text
method used by check_place for signal the measures which changed and the ones which are unknown now
```

Renvoie : None

#### `signal_detections`

```python
signal_detections(watched: dict)
```

```text
method used by check_place for signal the detections which start, which end and the ones which are unknown now
```

Renvoie : None

#### `emit_place_event`

```python
emit_place_event(eventClass: type, place: Place, attributeName: str, oldValue, newValue, extraData: dict)
```

```text
create an event about a place and emit it
(attributeName: type of the measure or of the detection, None for an unknown value)
```

Renvoie : bool

**Méthodes de ses mères réécrites par cette classe** : `run_checks`, `stop`, `execute_check`, `get_event_classes`, `get_event_text`

## ProcessMonitor

Fichier : [`classes/monitors/processMonitor.py`](../../../classes/monitors/processMonitor.py) · Hérite de : `Monitor`

```text
class which watches programs, starts again those which crash and writes all in a log:
```

**Paramètres de création ajoutés par cette classe**

- `maxProcessRestarts: int = 5`
- `processRestartPeriod: float = 600.0`

**Attributs ajoutés par cette classe**

| Attribut | Modifiable | Description |
| --- | --- | --- |
| `maxProcessRestarts` | oui | number of restarts accepted during the period, the program is given up after (int (0: never start again)) |
| `processRestartPeriod` | oui | duration of the period, in seconds (float) |
| `monitorProcessCount` | non | number of watched programs (int) |
| `monitorRunningProcessCount` | non | number of watched programs in progress at the last check (int) |

**Méthodes ajoutées par cette classe**

#### `get_process_names`

```python
get_process_names()
```

```text
get the names of the watched programs
```

Renvoie : list of str

#### `get_process`

```python
get_process(name: str)
```

```text
get a watched program
(it is the instance used by the monitor: stop the program with stop_process, else the monitor takes its end for a crash)
```

Renvoie : Process (None if the name is unknown)

#### `get_process_state`

```python
get_process_state(name: str)
```

```text
get the state of a watched program at the last check
```

Renvoie : str ("" if the name is unknown)

#### `add_process`

```python
add_process(name: str, process: Process)
```

```text
give a program to watch: if it is not in progress, the next check starts it
    - name: name chosen for the program, "homeAutomationServer" is clearer than "python3"
    - process: it must not be locked (readOnly=False), else the monitor can not start it again

(the command is never saved, because it can contain a password: give the programs again at each start of your program)
```

Renvoie : bool (False if a value is not conform, if the name is already used or if the monitor is locked)

#### `remove_process`

```python
remove_process(name: str)
```

```text
stop watching a program: the program is not stopped, it continues
```

Renvoie : bool (False if the name is unknown or if the monitor is locked)

#### `start_process`

```python
start_process(name: str)
```

```text
start a watched program which is stopped or given up: it is watched again
```

Renvoie : bool (False if the program is already in progress or if it can not be started)

#### `stop_process`

```python
stop_process(name: str, timeout: float = 10, forceStop: bool = False)
```

```text
stop a watched program: the monitor does not start it again
(forceStop: True for kill the program if it does not stop by itself, needed on Windows for the programs without window)
```

Renvoie : bool (True if the program is ended)

#### `restart_process`

```python
restart_process(name: str, timeout: float = 10, forceStop: bool = False)
```

```text
stop a watched program and start it again: its number of restarts goes back to 0
(forceStop: True for kill the program if it does not stop by itself, needed on Windows for the programs without window)
```

Renvoie : bool (True if the program is started again)

#### `check_processes`

```python
check_processes()
```

```text
check all the watched programs
(an error on a program does not prevent the check of the others)
```

Renvoie : bool (True if all is good)

#### `check_process`

```python
check_process(name: str)
```

```text
check one watched program: a program which crashed is started again
```

Renvoie : bool (True if all is good, False if the program crashed or if it is not watched)

#### `handle_ended_process`

```python
handle_ended_process(name: str)
```

```text
method used when a watched program is ended, for know if it crashed
(the end of a program started by a previous monitor has no known code: it is taken for a crash)
```

Renvoie : bool (True if the program ended normally)

#### `launch_process`

```python
launch_process(name: str)
```

```text
start a watched program which is not in progress: for the first time, or after a crash
    - for the first time, a program already in progress on the computer is found again: there are never two copies
    - after a crash, the restarts are counted: the program is given up if there are too many
```

Renvoie : bool (True if the program is in progress)

#### `find_process_again`

```python
find_process_again(name: str)
```

```text
find a watched program already in progress on the computer, started by a previous monitor
(a program already watched with another name is not taken: two copies can be wanted)
```

Renvoie : bool (True if the program is found)

#### `count_recent_restarts`

```python
count_recent_restarts(name: str)
```

```text
count the restarts of a watched program during the last period, the older ones are forgotten
```

Renvoie : int

#### `emit_process_event`

```python
emit_process_event(eventClass, name: str, process: Process, **attributes)
```

```text
create an event about a watched program and emit it
    - the name chosen for the program is in the subEvent
    - **attributes: other attributes of the event, example: exitCode=3
```

Renvoie : bool

**Méthodes de ses mères réécrites par cette classe** : `execute_check`, `get_event_classes`, `get_event_text`, `get_event_log_level`, `update`, `to_dict`, `from_dict`

## ProgrammedTaskMonitor

Fichier : [`classes/monitors/programmedTaskMonitor.py`](../../../classes/monitors/programmedTaskMonitor.py) · Hérite de : `Monitor`

```text
class which watches the tasks of a ProgrammedTaskManager and signals those which are blocked, late, or which crash each time
(it only signals: it never launches, stops or changes a task, the program or the user decides)
```

**Attributs ajoutés par cette classe**

| Attribut | Modifiable | Description |
| --- | --- | --- |
| `programmedTaskManager` | non | manager of the watched tasks, see set\_programmed\_task\_manager (ProgrammedTaskManager (None: nothing is watched)) |
| `monitorProgrammedTaskCount` | non | number of watched tasks, seen at the last check (int) |
| `monitorProblemCount` | non | number of tasks which have a problem, seen at the last check (int) |

**Méthodes ajoutées par cette classe**

#### `set_programmed_task_manager`

```python
set_programmed_task_manager(programmedTaskManager: ProgrammedTaskManager)
```

```text
give the manager of the tasks to watch, the monitor only reads them
```

Renvoie : bool (False if the monitor is locked, or if the value is not a manager)

#### `forget_checks`

```python
forget_checks()
```

```text
forget the previous checks: the problems are signaled again
```

Renvoie : None

#### `get_problems`

```python
get_problems()
```

```text
get the tasks which had a problem at the last check
```

Renvoie : dict ({name of the task: problem, see PROGRAMMED\_TASK\_PROBLEMS})

#### `get_maximum_duration`

```python
get_maximum_duration(programmedTask: ProgrammedTask)
```

```text
get the duration from which the action of a task is blocked: written again by a program which has long actions

    example:
        def get_maximum_duration(self, programmedTask):
            duration = ProgrammedTaskMonitor.get_maximum_duration(self, programmedTask)

            if programmedTask.programmedTaskAction == "saveMovies":
                duration = 6 * 3600

            return duration
```

Renvoie : int or float (in seconds)

#### `get_problem`

```python
get_problem(name: str, programmedTask: ProgrammedTask)
```

```text
method used by execute_check for get the problem of a task
```

Renvoie : str (see PROGRAMMED\_TASK\_PROBLEMS, "" if all is good)

#### `is_late`

```python
is_late(name: str, programmedTask: ProgrammedTask)
```

```text
method used by get_problem for know if a task is not launched since too long
(the duration is counted since the monitor sees it: when the computer wakes up, the manager has the time to treat the missed executions)
```

Renvoie : bool

#### `signal_problem`

```python
signal_problem(name: str, programmedTask: ProgrammedTask, problem: str)
```

```text
method used by execute_check for signal the start of a problem
```

Renvoie : bool

#### `emit_programmed_task_event`

```python
emit_programmed_task_event(eventClass, programmedTask: ProgrammedTask, subEvent: str = '', **values)
```

```text
create an event about a task and emit it
```

Renvoie : bool

**Méthodes de ses mères réécrites par cette classe** : `execute_check`, `get_event_classes`, `get_event_text`, `get_event_log_level`

## ProtocolMonitor

Fichier : [`classes/monitors/protocolMonitor.py`](../../../classes/monitors/protocolMonitor.py) · Hérite de : `Monitor`

```text
class which watches the protocols of a ProtocolManager and starts again the ones whose start failed or whose connection is lost
    (USB key removed then plugged again, server of the protocol started after the program...)
    (it never starts a disabled protocol, or a protocol stopped by the user: only the ones which wait for their hardware)

    example:
        class MyMonitor(ProtocolMonitor):
            def on_event(self, event):
                if isinstance(event, FailedReconnectProtocol):
                    print(event.targetProtocolName, "does not find its hardware")

                elif isinstance(event, ProtocolReconnected):
                    print(event.targetProtocolName, "works again")

        monitor = MyMonitor(monitorName="protocols", logFilePath="logs/protocols.log", readOnly=False)
        monitor.set_protocol_manager(protocolManager)
        monitor.start()
```

**Paramètres de création ajoutés par cette classe**

- `protocolRetryInterval: float = 10.0`
- `protocolMaxRetryInterval: float = 300.0`

**Attributs ajoutés par cette classe**

| Attribut | Modifiable | Description |
| --- | --- | --- |
| `protocolRetryInterval` | oui | duration before the second try for start again a protocol, in seconds: it is doubled after each failure (float) |
| `protocolMaxRetryInterval` | oui | longest duration between two tries, in seconds (float) |
| `protocolManager` | non | manager of the watched protocols, see set\_protocol\_manager (ProtocolManager (None: nothing is watched)) |
| `monitorProtocolCount` | non | number of protocols wanted by the user, seen at the last check (int) |
| `monitorStartedProtocolCount` | non | number of these protocols connected to their hardware, seen at the last check (int) |

**Méthodes ajoutées par cette classe**

#### `set_protocol_manager`

```python
set_protocol_manager(protocolManager: ProtocolManager)
```

```text
give the manager of the protocols to watch
```

Renvoie : bool (False if the monitor is locked, or if the value is not a manager)

#### `forget_checks`

```python
forget_checks()
```

```text
forget the previous checks and the failed tries
```

Renvoie : None

#### `try_to_start`

```python
try_to_start(protocol: Protocol)
```

```text
method used by execute_check for start again a protocol, if it is the moment for a new try
(the protocol creates its own events too: ProtocolStarted or FailedStartProtocol, given to the ProtocolManager)
```

Renvoie : bool (True if the protocol is started)

#### `get_retry_delay`

```python
get_retry_delay(protocol: Protocol, attemptsCount: int)
```

```text
get the duration before the next try, a mod can write it again: 10, 20, 40... seconds, until protocolMaxRetryInterval
```

Renvoie : float (in seconds)

#### `emit_protocol_event`

```python
emit_protocol_event(operation: str, protocol: Protocol, waiting: dict)
```

```text
create an event about a protocol and emit it: its extraData contains the number of tries and the duration of the wait

    example of extraData:
        {"attemptsCount": 3, "waitDuration": 30.2}
```

Renvoie : bool (False if on\_event failed)

**Méthodes de ses mères réécrites par cette classe** : `execute_check`, `get_event_classes`, `get_event_text`, `update`, `to_dict`, `from_dict`

## ScenarioMonitor

Fichier : [`classes/monitors/scenarioMonitor.py`](../../../classes/monitors/scenarioMonitor.py) · Hérite de : `Monitor`

```text
class which watches the scenarios of a ScenarioManager and signals those which are blocked, or which fail each time
(it only signals: it never launches, stops or changes a scenario, the program or the user decides)
```

**Attributs ajoutés par cette classe**

| Attribut | Modifiable | Description |
| --- | --- | --- |
| `scenarioManager` | non | manager of the watched scenarios, see set\_scenario\_manager (ScenarioManager (None: nothing is watched)) |
| `monitorScenarioCount` | non | number of watched scenarios, seen at the last check (int) |
| `monitorProblemCount` | non | number of scenarios which have a problem, seen at the last check (int) |

**Méthodes ajoutées par cette classe**

#### `set_scenario_manager`

```python
set_scenario_manager(scenarioManager: ScenarioManager)
```

```text
give the manager of the scenarios to watch, the monitor only reads them
```

Renvoie : bool (False if the monitor is locked, or if the value is not a manager)

#### `forget_checks`

```python
forget_checks()
```

```text
forget the previous checks: the problems are signaled again
```

Renvoie : None

#### `get_problems`

```python
get_problems()
```

```text
get the scenarios which had a problem at the last check
```

Renvoie : dict ({uuid of the scenario: problem, see SCENARIO\_PROBLEMS})

#### `get_maximum_duration`

```python
get_maximum_duration(scenario: Scenario)
```

```text
get the duration from which a scenario is blocked: its waits, and those of the scenarios that it launches, are added to the limit
(written again by a program which has long actions)

    example:
        def get_maximum_duration(self, scenario):
            duration = ScenarioMonitor.get_maximum_duration(self, scenario)

            if scenario.scenarioName == "water the garden":
                duration = duration + 3600

            return duration
```

Renvoie : int or float (in seconds)

#### `get_problem`

```python
get_problem(scenario: Scenario)
```

```text
method used by execute_check for get the problem of a scenario
```

Renvoie : str (see SCENARIO\_PROBLEMS, "" if all is good)

#### `signal_problem`

```python
signal_problem(scenario: Scenario, problem: str)
```

```text
method used by execute_check for signal the start of a problem
```

Renvoie : bool

#### `emit_scenario_event`

```python
emit_scenario_event(eventClass, scenario: Scenario, **values)
```

```text
create an event about a scenario and emit it
```

Renvoie : bool

**Méthodes de ses mères réécrites par cette classe** : `execute_check`, `get_event_classes`, `get_event_text`, `get_event_log_level`

## SystemMonitor

Fichier : [`classes/monitors/systemMonitor.py`](../../../classes/monitors/systemMonitor.py) · Hérite de : `Monitor`

```text
class which watches the computer and warns when a component has a problem, all is written in a log
(it only warns: it never stops a program and never deletes a file)
```

**Paramètres de création ajoutés par cette classe**

- `processorUsageLimit: float = 90.0`
- `processorUsageNormalLimit: float = 80.0`
- `processorOverloadDuration: float = 60.0`
- `processorTemperatureLimit: float = 75.0`
- `processorTemperatureNormalLimit: float = 70.0`
- `ramUsageLimit: float = 90.0`
- `ramUsageNormalLimit: float = 85.0`
- `ramFullLimit: float = 99.0`
- `stockageUsageLimit: float = 90.0`
- `stockageUsageNormalLimit: float = 85.0`
- `stockageFullLimit: float = 99.0`

**Attributs ajoutés par cette classe**

| Attribut | Modifiable | Description |
| --- | --- | --- |
| `processorUsageLimit` | oui | usage of the processor from which it is overloaded, in % (float (100: no alert)) |
| `processorUsageNormalLimit` | oui | usage of the processor under which the alert ends, in % (float) |
| `processorOverloadDuration` | oui | duration of the overload before the alert, in seconds: a short peak is normal (float) |
| `processorTemperatureLimit` | oui | temperature of the processor from which it is too hot, in degrees Celsius (float) |
| `processorTemperatureNormalLimit` | oui | temperature of the processor under which the alert ends, in degrees Celsius (float) |
| `ramUsageLimit` | oui | usage of the ram from which it is almost full, in % (float (100: no alert)) |
| `ramUsageNormalLimit` | oui | usage of the ram under which the alert ends, in % (float) |
| `ramFullLimit` | oui | usage of the ram from which it is full, in % (float (100: no alert)) |
| `stockageUsageLimit` | oui | usage of a stockage from which it is almost full, in % (float (100: no alert)) |
| `stockageUsageNormalLimit` | oui | usage of a stockage under which the alert ends, in % (float) |
| `stockageFullLimit` | oui | usage of a stockage from which it is full, in % (float (100: no alert)) |
| `monitorAlertCount` | non | number of alerts in progress (int) |

**Méthodes ajoutées par cette classe**

#### `get_system`

```python
get_system()
```

```text
get the last state read of the computer: a new instance at each check, the monitor never changes the previous ones
```

Renvoie : MainSystem (None if nothing was read)

#### `get_alerts`

```python
get_alerts()
```

```text
get the alerts in progress
```

Renvoie : dict ({name of the alert: event which started it})

#### `get_stockage_alert_name`

```python
get_stockage_alert_name(alertName: str, stockagePath: str)
```

```text
get the name of the alert of a stockage: each stockage has its own alerts
(alertName: STOCKAGE_USAGE_ALERT or STOCKAGE_FULL_ALERT)
```

Renvoie : str (example: "stockageUsage: /home")

#### `get_checks`

```python
get_checks()
```

```text
get the checks to do: written again by a mod for add its own check

    example:
        class MyMonitor(SystemMonitor):
            def get_checks(self):
                return [*SystemMonitor.get_checks(self), self.check_fan]
```

Renvoie : list of methods (each one returns True if all is good)

#### `read_system`

```python
read_system()
```

```text
read the state of the computer (the usage of the processor is measured during PROCESSOR_MEASURE_DURATION)
```

Renvoie : MainSystem

#### `get_component`

```python
get_component(componentKey: str)
```

```text
get a component of the last state read, the computer is read if it was never done
(componentKey: key of systemComponents, example: "processor")
```

Renvoie : SystemComponent, or list of SystemComponent for "stockages" (None if it is unknown)

#### `get_watched_stockages`

```python
get_watched_stockages()
```

```text
get the stockages to watch: written again by a mod for ignore some of them
(the stockages in read only are ignored: a cd or a system image is always full)
```

Renvoie : list of SystemStockage

#### `check_processor`

```python
check_processor()
```

```text
check the usage of the processor: the alert starts if it is overloaded during processorOverloadDuration
```

Renvoie : bool (True if there is no alert)

#### `check_temperature`

```python
check_temperature()
```

```text
check the temperature of the processor (given only by Linux, ignored on the other systems)
```

Renvoie : bool (True if there is no alert)

#### `check_ram`

```python
check_ram()
```

```text
check the usage of the ram: almost full, then full
```

Renvoie : bool (True if there is no alert)

#### `check_stockages`

```python
check_stockages()
```

```text
check the usage of all the stockages, and end the alerts of the unplugged ones
```

Renvoie : bool (True if there is no alert)

#### `check_stockage`

```python
check_stockage(stockage: SystemComponent)
```

```text
check the usage of one stockage: almost full, then full
```

Renvoie : bool (True if there is no alert)

#### `check_value`

```python
check_value(alertName: str, value: float, limit: float, normalLimit: float, duration: float = 0)
```

```text
know if a value starts or ends an alert, start_alert or end_alert must be called after
    - value: a negative value is unknown, it is ignored
    - duration: duration in seconds during which the value must be higher than the limit, 0 for start the alert immediately

    example (check of a mod):
        change = self.check_value("fan", speed, 3000, 2500)

        if change == ALERT_STARTED:
            self.start_alert("fan", Event(event="fan too fast"))
        elif change == ALERT_ENDED:
            self.end_alert("fan", Event(event="fan speed normalized"))
```

Renvoie : str (ALERT\_STARTED, ALERT\_ENDED or ALERT\_UNCHANGED)

#### `start_alert`

```python
start_alert(alertName: str, event: Event)
```

```text
start an alert and emit its event
```

Renvoie : bool (False if the alert is already in progress)

#### `end_alert`

```python
end_alert(alertName: str, event: Event = None)
```

```text
end an alert and emit its event
(event: None for end the alert without event)
```

Renvoie : bool (False if the alert is not in progress)

#### `check_component_value`

```python
check_component_value(alertName: str, component: SystemComponent, stateName: str, value: float, limit: float, normalLimit: float, startClass, endClass, subEvent: str = '', duration: float = 0)
```

```text
check a value of a component, and start or end its alert
    - stateName: name of the value, written in the event
    - startClass, endClass: classes of the events of the beginning and of the end of the alert (endClass: None for no event)
```

Renvoie : bool (True if there is no alert)

#### `end_removed_stockage_alerts`

```python
end_removed_stockage_alerts()
```

```text
end the alerts of the unplugged stockages: their usage will never be normal again
```

Renvoie : list of str (paths of these stockages)

**Méthodes de ses mères réécrites par cette classe** : `run_checks`, `execute_check`, `get_event_classes`, `get_event_text`, `get_event_log_level`, `update`, `to_dict`, `from_dict`

## UserMonitor

Fichier : [`classes/monitors/userMonitor.py`](../../../classes/monitors/userMonitor.py) · Hérite de : `Monitor`

```text
class which watches the accounts of a UserManager and signals the logins, the logouts, the repeated wrong passwords and the changes of the accounts
(it only signals: it never closes a session, and never changes or disables an account, the administrator decides)
```

**Attributs ajoutés par cette classe**

| Attribut | Modifiable | Description |
| --- | --- | --- |
| `userManager` | non | manager of the watched accounts, see set\_user\_manager (UserManager (None: nothing is watched)) |
| `monitorUserCount` | non | number of accounts, seen at the last check (int) |
| `monitorConnectedUserCount` | non | number of users who have an open session, seen at the last check (int) |

**Méthodes ajoutées par cette classe**

#### `set_user_manager`

```python
set_user_manager(userManager: UserManager)
```

```text
give the manager of the accounts to watch, the monitor only reads them
```

Renvoie : bool (False if the monitor is locked, or if the value is not a manager)

#### `forget_checks`

```python
forget_checks()
```

```text
forget the previous checks: the next one learns the accounts again, without signal them
```

Renvoie : None

#### `get_connected_users`

```python
get_connected_users()
```

```text
get the users who had an open session at the last check
```

Renvoie : list of str (their names, in the order of the alphabet)

#### `check_users`

```python
check_users()
```

```text
read the accounts and the sessions, then signal what changed since the last check
```

Renvoie : bool (False if the accounts can not be read: nothing is signaled as removed)

#### `get_open_sessions`

```python
get_open_sessions(sessions: list, users: dict)
```

```text
method used by check_users for keep the sessions which can still be used: not expired, and whose account is active
(sessions: list(UserSession), users: {name key: User})
```

Renvoie : dict ({fingerprint of the session: UserSession})

#### `signal_users_changes`

```python
signal_users_changes(oldUsers: dict, newUsers: dict)
```

```text
method used by check_users for signal the new accounts, the removed ones and the changed ones
```

Renvoie : None

#### `signal_user_changes`

```python
signal_user_changes(oldUser: User, newUser: User)
```

```text
method used by signal_users_changes for signal what changed in one account
```

Renvoie : None

#### `get_right_state`

```python
get_right_state(user: User, rightName: str)
```

```text
method used by signal_user_changes for know if an administrator changed a right for a person
```

Renvoie : str (USER\_RIGHT\_ALLOWED, USER\_RIGHT\_REFUSED or USER\_RIGHT\_DEFAULT)

#### `signal_sessions_changes`

```python
signal_sessions_changes(oldSessions: dict, newSessions: dict, users: dict)
```

```text
method used by check_users for signal the opened sessions, the closed ones, the expired ones, the locked ones and the unlocked ones
(users: {name key: User}, with the accounts removed since the last check)
```

Renvoie : None

#### `check_logins`

```python
check_logins()
```

```text
signal the repeated wrong passwords: the manager started a pause, or made it longer after a new error
```

Renvoie : bool (False if a pause is in progress)

#### `emit_user_event`

```python
emit_user_event(eventClass, user: User = None, subEvent: str = '', **values)
```

```text
create an event about a user and emit it
(user: None if the name is not the one of an account, some people write their password in place of their name)
(values: attributes which only exist in this event, for example changedUserRightName)
```

Renvoie : bool

**Méthodes de ses mères réécrites par cette classe** : `execute_check`, `get_event_classes`, `get_event_text`

## ApplicationMonitor

Fichier : [`classes/monitors/applicationMonitor.py`](../../../classes/monitors/applicationMonitor.py) · Hérite de : `ProcessMonitor`

```text
class which finds the applications of a folder, starts those which start with senna and starts again those which crash
```

**Paramètres de création ajoutés par cette classe**

- `applicationsDirectory: str = ''`

**Attributs ajoutés par cette classe**

| Attribut | Modifiable | Description |
| --- | --- | --- |
| `applicationsDirectory` | oui | folder which contains the folders of the applications, "" for search nothing (str) |

**Méthodes ajoutées par cette classe**

#### `get_application_names`

```python
get_application_names()
```

```text
get the names of the known applications, watched or not
```

Renvoie : list of str

#### `get_application`

```python
get_application(name: str)
```

```text
get a known application
(use start_application and stop_application of the monitor for start it and stop it: the monitor must know what the user wants)
```

Renvoie : Application (None if the name is unknown)

#### `get_unauthorized_applications`

```python
get_unauthorized_applications()
```

```text
get the applications to show to the user: at the last check they were not authorized, or a file changed
```

Renvoie : list of str (names of the applications)

#### `find_applications`

```python
find_applications()
```

```text
find the new applications of applicationsDirectory, and forget those whose folder does not exist anymore
(nothing of their code is executed)
```

Renvoie : list of str (names of the new applications)

#### `add_application`

```python
add_application(application: Application)
```

```text
add an application to the monitor, it can be in another folder than applicationsDirectory
(two applications can not have the same name: the second one is refused, and the refusal is an event)
```

Renvoie : bool (False if the monitor is locked, if the application is locked, or if its name is empty or already used)

#### `forget_application`

```python
forget_application(name: str)
```

```text
method used by the monitor for forget an application: it is not stopped, it continues
```

Renvoie : None

#### `authorize_application`

```python
authorize_application(name: str, applicationChecksum: str)
```

```text
keep the authorization of the user, call it only when the user accepted it
    - applicationChecksum: applicationChecksum of the application when it was shown to the user
      (the monitor reads again the changed files: the user must never authorize files that he did not see)

(if it starts with senna, the application is started at the next check)
```

Renvoie : bool (False if the monitor is locked, if the application is unknown or if its files are not those shown to the user)

#### `revoke_application_authorization`

```python
revoke_application_authorization(name: str)
```

```text
remove the authorization of an application: if it is in progress it continues, but it can not be started again
```

Renvoie : bool (False if the monitor is locked, if the application is unknown or if it was not authorized)

#### `start_application`

```python
start_application(name: str)
```

```text
start an application and watch it: it is started again if it crashes
(if it is not authorized, it will be started as soon as the user authorizes it)
```

Renvoie : bool (False if the application is unknown, not authorized, already in progress or if it can not be started)

#### `stop_application`

```python
stop_application(name: str, timeout: float = 10, forceStop: bool = False)
```

```text
ask to an application to stop: the monitor does not start it again
(forceStop: True for kill the program if it does not stop by itself)
```

Renvoie : bool (True if the application is ended)

#### `restart_application`

```python
restart_application(name: str, timeout: float = 10, forceStop: bool = False)
```

```text
stop an application and start it again: it is not stopped if its files are not authorized
(forceStop: True for kill the program if it does not stop by itself)
```

Renvoie : bool (True if the application is started again)

#### `prepare_application`

```python
prepare_application(name: str)
```

```text
method used by start_application and restart_application for check the authorization of an application and watch it
```

Renvoie : bool (False if the application can not be started: an event tells why)

#### `check_applications`

```python
check_applications()
```

```text
find and check all the applications
(an error on an application does not prevent the check of the others)
```

Renvoie : bool (False if an application waits for the authorization of the user)

#### `check_application`

```python
check_application(name: str)
```

```text
check the files and the authorization of an application, and prepare its start if it is asked
```

Renvoie : bool (True if the application is authorized, False if it is not or if the name is unknown)

#### `read_application_files`

```python
read_application_files(name: str)
```

```text
read again an application if its files changed since the last check
(the content of the files is read only if a name, a size or a date changed)
```

Renvoie : None

#### `check_application_authorization`

```python
check_application_authorization(name: str)
```

```text
know if the files of an application are the authorized ones, and signal a change with one event
(a file can be read while it is written: the application is signaled again if its content changes after the event, the authorization of the first content is refused)
```

Renvoie : bool (True if the application is authorized)

#### `set_automatic_start`

```python
set_automatic_start(isAutomatic: bool)
```

```text
choose if the monitor starts by itself the applications which start with senna, and watches those already in progress, True at the beginning
(False for a second monitor of the same folder: two monitors would start each application two times. It only watches the applications that it starts)
```

Renvoie : bool (False if the monitor is locked or if the value is not a bool)

#### `ask_authorized_application`

```python
ask_authorized_application(name: str)
```

```text
method used when the user authorizes an application for ask its start
    - it starts with senna, and it was never started by the monitor
    - or it was given up because of its crashes: the user corrected its files
```

Renvoie : None

#### `launch_asked_application`

```python
launch_asked_application(name: str)
```

```text
prepare the start of an authorized application, if it is asked: check_processes starts it just after
(an application already in progress is only watched)
```

Renvoie : bool (True if the application will be started or watched)

#### `get_application_event_classes`

```python
get_application_event_classes()
```

```text
get the event of an application which replaces the event of its program
```

Renvoie : dict ({class of the event of the program: class of the event of the application})

#### `emit_application_event`

```python
emit_application_event(eventClass, application: Application, subEvent: str = '', **attributes)
```

```text
create an event about an application and emit it
    - application: None if the application is unknown
    - **attributes: other attributes of the event, example: exitCode=3
```

Renvoie : bool

**Méthodes de ses mères réécrites par cette classe** : `remove_process`, `execute_check`, `handle_ended_process`, `launch_process`, `get_event_classes`, `get_event_text`, `get_event_log_level`, `emit_process_event`, `update`, `to_dict`, `from_dict`
