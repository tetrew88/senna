# Référence : Scénarios

> Page générée par [`docs/generateReference.py`](https://github.com/tetrew88/senna/blob/master/docs/generateReference.py) : ne pas la modifier à la main.

[Sommaire de la référence](../README.md)

Classes de cette page : [`Scenario`](#scenario) · [`ScenarioAction`](#scenarioaction) · [`ScenarioCondition`](#scenariocondition) · [`ScenarioTrigger`](#scenariotrigger) · [`LaunchScenarioAction`](#launchscenarioaction) · [`NotificationScenarioAction`](#notificationscenarioaction) · [`ProgrammedTaskScenarioTrigger`](#programmedtaskscenariotrigger) · [`ScenarioManager`](#scenariomanager) · [`ScenarioTool`](#scenariotool) · [`TimeScenarioCondition`](#timescenariocondition) · [`WaitScenarioAction`](#waitscenarioaction)

## Scenario

Fichier : [`classes/scenarios/scenario.py`](../../../classes/scenarios/scenario.py) · Hérite de : `MainClass`

```text
class which describes a scenario: actions done one after the other (turn off the lights, wait, open the shutters...)

    it is launched by hand with run: run waits for the end of the actions, use run_scenario of ScenarioManager for keep a screen fluid
    its triggers launch it alone and its conditions can refuse it, if it is in a ScenarioManager: the method run does not look at them
    an action which fails never stops the scenario: the next ones are done, and the failures are in scenarioLastFailures

    example:
        goodNight = Scenario(scenarioName="good night", readOnly=False)
        goodNight.add_action(ScenarioTool.create_brightness_action(20, SCENARIO_TARGET_DOMICILE))
        goodNight.add_action(ScenarioTool.create_wait_action(120))
        goodNight.add_action(ScenarioTool.create_turn_off_action(SCENARIO_TARGET_DOMICILE))

        goodNight.run({HOME_AUTOMATION_DEVICE_MANAGER: deviceManager})            -> True: everything was accepted
        goodNight.scenarioLastFailures          -> [{"actionUuid": "...", "actionName": "", "targetUuid": "...", "reason": "deviceNotReachable"}]

    security:
        an action can contain a private value (code of a door...): the scenarios must be saved in an encrypted file
```

**Paramètres de création ajoutés par cette classe**

- `scenarioName: str = ''`
- `scenarioActions: list = None`
- `scenarioTriggers: list = None`
- `scenarioConditions: list = None`
- `scenarioIsRestarted: bool = False`

**Attributs ajoutés par cette classe**

| Attribut | Modifiable | Description |
| --- | --- | --- |
| `scenarioName` | oui | name of the scenario, chosen by the user, "" if it is unknown (str) |
| `scenarioActions` | oui | actions of the scenario, in the order of their execution (list(ScenarioAction)) |
| `scenarioTriggers` | oui | what launches the scenario without the user, only one is enough, see treat\_event of ScenarioManager (list(ScenarioTrigger), \[\]: it is only launched by hand) |
| `scenarioConditions` | oui | what must be true when a trigger wants to launch the scenario, all of them are needed (list(ScenarioCondition), \[\]: always) |
| `scenarioIsRestarted` | oui | a trigger during the execution starts it again, for example a new motion restarts the wait before the light is turned off (bool (False: this trigger is ignored)) |
| `scenarioActionsCount` | non | number of actions of the scenario (int) |
| `scenarioState` | non | state of the scenario (str: waiting, running, succeeded, failed, stopped) |
| `scenarioExecutionsCount` | non | number of executions started (int) |
| `scenarioLastFailures` | non | failures of the last execution, or of the one in progress (list(dict)) |
| `scenarioIsRunning` | non | allow to know if the scenario is in progress in this program, never saved (bool) |
| `scenarioLastExecutionDatetime` | non | datetime of the start of the last execution, in UTC (datetime (None: never launched)) |
| `scenarioLastExecutionDatetimeIsoFormat` | non | iso text in UTC, used for save and transmit the datetime, "" if it is None (str) |
| `strScenarioLastExecutionDatetime` | non | text in the local time of the computer, "" if it is None (str) |

**Méthodes ajoutées par cette classe**

#### `get_hidden_attributes_names` *(statique)*

```python
get_hidden_attributes_names()
```

```text
get the names of the attributes which are never written in an event: the actions, the triggers and the conditions can contain a private value
```

Renvoie : list(str)

#### `get_action`

```python
get_action(actionUuid: str)
```

```text
get an action from its uuid
```

Renvoie : ScenarioAction (None if the action is unknown)

#### `add_action`

```python
add_action(action: ScenarioAction, position: int = None)
```

```text
add an action to the scenario
(position: 0 for the first action, None for the end)
```

Renvoie : bool (False if the class is locked, if the action is not conform or already there, or if the position does not exist)

#### `remove_action`

```python
remove_action(actionUuid: str)
```

```text
remove an action of the scenario
```

Renvoie : bool (False if the class is locked or if the action is unknown)

#### `move_action`

```python
move_action(actionUuid: str, position: int)
```

```text
change the position of an action, 0 for the first one
```

Renvoie : bool (False if the class is locked, if the action is unknown or if the position does not exist)

#### `get_trigger`

```python
get_trigger(triggerUuid: str)
```

```text
get a trigger from its uuid
```

Renvoie : ScenarioTrigger (None if the trigger is unknown)

#### `add_trigger`

```python
add_trigger(trigger: ScenarioTrigger)
```

```text
add a trigger to the scenario
```

Renvoie : bool (False if the class is locked, or if the trigger is not conform or already there)

#### `remove_trigger`

```python
remove_trigger(triggerUuid: str)
```

```text
remove a trigger of the scenario
```

Renvoie : bool (False if the class is locked or if the trigger is unknown)

#### `get_condition`

```python
get_condition(conditionUuid: str)
```

```text
get a condition from its uuid
```

Renvoie : ScenarioCondition (None if the condition is unknown)

#### `add_condition`

```python
add_condition(condition: ScenarioCondition)
```

```text
add a condition to the scenario
```

Renvoie : bool (False if the class is locked, or if the condition is not conform or already there)

#### `remove_condition`

```python
remove_condition(conditionUuid: str)
```

```text
remove a condition of the scenario
```

Renvoie : bool (False if the class is locked or if the condition is unknown)

#### `can_run`

```python
can_run()
```

```text
know if the scenario can be launched now
```

Renvoie : bool (False if it is locked, disabled, expired or already in progress in this program)

#### `run`

```python
run(programManagers: dict = None, knownScenarios: list = None, stopEvent: Event = None)
```

```text
do all the actions, one after the other, and wait for their end
    - programManagers: managers of the program, see add_program_manager of ScenarioManager (dict ({name: manager}, {}: there is none))
    - knownScenarios: scenarios which can be launched by a LaunchScenarioAction
    - stopEvent: only given by a LaunchScenarioAction, the two scenarios are then stopped together
(the actions are the ones of the start: a change made during the execution is used the next time)
```

Renvoie : bool (True if everything has succeeded, False if the scenario was not launched, was stopped, or if an action has failed)

#### `execute_actions`

```python
execute_actions(programManagers: dict = None)
```

```text
method used by run, and by the thread of a ScenarioManager, for do all the actions of a started execution (see start_execution), then note its end
```

Renvoie : bool (True if everything has succeeded)

#### `stop`

```python
stop()
```

```text
stop the execution in progress: the wait ends now, and the next actions are not done
(the orders already sent are not cancelled. A scenario launched by another one stops both)
```

Renvoie : bool (False if the scenario is not in progress)

#### `start_execution`

```python
start_execution(knownScenarios: list = None, stopEvent: Event = None)
```

```text
method used by run for note the start of an execution
(the lock: two threads can not launch the same scenario at the same time)
```

Renvoie : bool (False if the scenario can not be launched)

#### `run_action`

```python
run_action(action: ScenarioAction, programManagers: dict = None)
```

```text
method used by run for do one action: its failures are added to scenarioLastFailures
(an action which crashes, in a mod, is a failure: only the name of the error is kept, its message can contain a secret)
```

Renvoie : list(dict) (\[\] if the action has succeeded)

#### `end_execution`

```python
end_execution()
```

```text
method used by run for note the end of the execution, the new state depends on the stop and on the failures
```

Renvoie : bool (False if the scenario is not in progress)

#### `get_execution_duration`

```python
get_execution_duration()
```

```text
get the duration of the execution in progress
```

Renvoie : float (in seconds, 0.0 if the scenario is not in progress)

#### `on_action_ended`

```python
on_action_ended(action: ScenarioAction, failures: list)
```

```text
method called after each action: written again for follow the execution (progress on a screen, events...)
(failures: [] if the action has succeeded)
```

Renvoie : None

#### `set_scenario_manager`

```python
set_scenario_manager(scenarioManager=None)
```

```text
method used by a ScenarioManager for follow the executions of the scenario: it creates their events (None: nobody follows them anymore)
```

Renvoie : None

#### `warn_manager`

```python
warn_manager(methodName: str, *values)
```

```text
method used during an execution for call a method of the manager of the scenario, if it has one
(an error of the manager never stops the scenario)
```

Renvoie : bool (True if the manager is warned)

#### `wait`

```python
wait(duration: float)
```

```text
method used by an action for wait, in seconds: the wait ends immediately if the scenario is stopped
```

Renvoie : bool (False if the scenario is stopped)

#### `is_stop_asked`

```python
is_stop_asked()
```

```text
method used by an action for know if the scenario must stop
```

Renvoie : bool

#### `get_stop_event`

```python
get_stop_event()
```

```text
method used by an action for give the same stop to the scenario that it launches
```

Renvoie : threading.Event

#### `get_known_scenarios`

```python
get_known_scenarios()
```

```text
method used by an action for get the scenarios which can be launched, during an execution
```

Renvoie : list(Scenario)

#### `get_known_scenario`

```python
get_known_scenario(scenarioUuid: str)
```

```text
method used by an action for get a scenario which can be launched, from its uuid
```

Renvoie : Scenario (None if it is unknown)

#### `restore_actions`

```python
restore_actions(actionsData: list)
```

```text
build again the actions from their records (given by to_dict), an exception is raised if a record is bad
(the class of a mod which is disabled is replaced by its mother, its informations are kept)
```

Renvoie : bool

#### `restore_triggers`

```python
restore_triggers(triggersData: list)
```

```text
build again the triggers from their records (given by to_dict), an exception is raised if a record is bad
(the class of a mod which is disabled is replaced by its mother, its informations are kept)
```

Renvoie : bool

#### `restore_conditions`

```python
restore_conditions(conditionsData: list)
```

```text
build again the conditions from their records (given by to_dict), an exception is raised if a record is bad
(the class of a mod which is disabled is replaced by its mother, its informations are kept)
```

Renvoie : bool

#### `restore_execution_informations`

```python
restore_execution_informations(data: dict)
```

```text
restore the informations of the executions from a dict: a loaded scenario still knows its last execution
(a scenario saved during its execution stays "running" in the text, but it can be launched: nothing is in progress in this program)
```

Renvoie : bool (an exception is raised if a data is bad)

**Méthodes de ses mères réécrites par cette classe** : `get_restored_attributes_names`, `restore_informations`, `update`, `to_dict`, `from_dict`

## ScenarioAction

Fichier : [`classes/scenarios/scenarioActions/scenarioAction.py`](../../../classes/scenarios/scenarioActions/scenarioAction.py) · Hérite de : `MainClass`

```text
class mother of all the actions of the scenarios: one thing to do (turn on a light, wait...)

    the action only knows what to do, its scenario calls execute at the right moment

    daughters, one by kind of action:
        DeviceScenarioAction: gives an order to a device, to a place or to the domicile
        WaitScenarioAction: waits before the next action
        LaunchScenarioAction: launches another scenario

    a daughter only writes execute, all the rest is written here
    a daughter with its own attributes also writes its own to_dict and from_dict, like DeviceScenarioAction

    example of mod, a new action (the text is kept in extraData: no attribute to add):
        class SayScenarioAction(ScenarioAction):
            def execute(self, scenario, programManagers):
                speaker.say(self.extraData.get("text", ""))
                return []

        scenario.add_action(SayScenarioAction(scenarioActionName="good night", extraData={"text": "good night"}, readOnly=False))
```

**Paramètres de création ajoutés par cette classe**

- `scenarioActionName: str = ''`

**Attributs ajoutés par cette classe**

| Attribut | Modifiable | Description |
| --- | --- | --- |
| `scenarioActionName` | oui | name of the action, chosen by the user, "" if it is unknown (str) |

**Méthodes ajoutées par cette classe**

#### `create_failure` *(statique)*

```python
create_failure(reason: str, targetUuid: str = '')
```

```text
method used by execute for describe a failure
    - reason: short text, see the scenario values of globalValues. Never a private value: it is saved and written in the logs
    - targetUuid: uuid of the concerned element (device, scenario...), "" if there is none

    example:
        {"targetUuid": "...", "reason": "deviceNotReachable"}
```

Renvoie : dict

#### `get_hidden_attributes_names` *(statique)*

```python
get_hidden_attributes_names()
```

```text
get the names of the attributes which are never written in an event
(written again by a daughter or a mod which has a private information)
```

Renvoie : list(str)

#### `get_needed_rights`

```python
get_needed_rights(programManagers: dict)
```

```text
get the rights that a user needs for write this action in a scenario, or for launch it by hand
(written again by a daughter or a mod whose action needs a right. A scenario launched by its trigger checks nothing)
```

Renvoie : list(str) (see USER\_RIGHTS in globalValues, \[\] if no right is needed)

#### `get_launched_scenarios_ids`

```python
get_launched_scenarios_ids()
```

```text
get the scenarios launched by the action: their rights are needed too
```

Renvoie : list(str) (uuids)

#### `execute`

```python
execute(scenario, programManagers)
```

```text
do the action, written by each daughter
    - scenario: Scenario in progress, it gives wait, is_stop_asked and get_known_scenario
    - programManagers: managers of the program, see add_program_manager of ScenarioManager (dict ({name: manager}, {}: there is none))
(the mother does nothing: it takes the place of an action whose mod is disabled, the user must know that it was not done)
```

Renvoie : list(dict) (\[\] if everything has succeeded, see create\_failure)

**Méthodes de ses mères réécrites par cette classe** : `update`, `to_dict`, `from_dict`

## ScenarioCondition

Fichier : [`classes/scenarios/scenarioConditions/scenarioCondition.py`](../../../classes/scenarios/scenarioConditions/scenarioCondition.py) · Hérite de : `MainClass`

```text
class mother of all the conditions of the scenarios: what must be true when a trigger wants to launch a scenario (only at night, only if the door is closed...)

    a scenario with several conditions needs all of them
    a scenario launched by hand does not look at its conditions: the user decides

    daughters, one by kind of condition:
        TimeScenarioCondition: hours of the day and days of the week
        DeviceScenarioCondition: content of a device (lamp on, temperature...)
        PlaceScenarioCondition: temperature, humidity... or detection of a place

    a daughter only writes is_fulfilled, all the rest is written here

    example of mod, a new condition:
        class RainScenarioCondition(ScenarioCondition):
            def is_fulfilled(self, scenario, programManagers):
                return weather.is_raining()

        scenario.add_condition(RainScenarioCondition(scenarioConditionName="rain", readOnly=False))
```

**Paramètres de création ajoutés par cette classe**

- `scenarioConditionName: str = ''`

**Attributs ajoutés par cette classe**

| Attribut | Modifiable | Description |
| --- | --- | --- |
| `scenarioConditionName` | oui | name of the condition, chosen by the user, "" if it is unknown (str) |

**Méthodes ajoutées par cette classe**

#### `get_hidden_attributes_names` *(statique)*

```python
get_hidden_attributes_names()
```

```text
get the names of the attributes which are never written in an event
(written again by a daughter or a mod which has a private information)
```

Renvoie : list(str)

#### `is_fulfilled`

```python
is_fulfilled(scenario, programManagers)
```

```text
know if the scenario can be launched now, written by each daughter
    - scenario: Scenario which a trigger wants to launch
    - programManagers: managers of the program, see add_program_manager of ScenarioManager (dict ({name: manager}, {}: there is none))
(the mother always refuses: it takes the place of a condition whose mod is disabled, a door must not open because a condition is unknown)
```

Renvoie : bool

**Méthodes de ses mères réécrites par cette classe** : `update`, `to_dict`, `from_dict`

## ScenarioTrigger

Fichier : [`classes/scenarios/scenarioTriggers/scenarioTrigger.py`](../../../classes/scenarios/scenarioTriggers/scenarioTrigger.py) · Hérite de : `MainClass`

```text
class mother of all the triggers of the scenarios: what launches a scenario without the user (motion, button, hour...)

    a scenario with several triggers is launched by any of them, see treat_event of ScenarioManager

    daughters, one by kind of trigger:
        DeviceScenarioTrigger: a device changes (motion, button pressed, temperature too high...)
        PlaceScenarioTrigger: the temperature, the humidity... or a detection of a place changes
        ProgrammedTaskScenarioTrigger: a programmed task is executed (every day at 7:00...)

    a daughter only writes is_triggered, all the rest is written here

    example of mod, a new trigger:
        class UserConnectedScenarioTrigger(ScenarioTrigger):
            def is_triggered(self, event, programManagers):
                return isinstance(event, UserConnected)

        scenario.add_trigger(UserConnectedScenarioTrigger(scenarioTriggerName="somebody arrives", readOnly=False))
```

**Paramètres de création ajoutés par cette classe**

- `scenarioTriggerName: str = ''`

**Attributs ajoutés par cette classe**

| Attribut | Modifiable | Description |
| --- | --- | --- |
| `scenarioTriggerName` | oui | name of the trigger, chosen by the user, "" if it is unknown (str) |

**Méthodes ajoutées par cette classe**

#### `get_hidden_attributes_names` *(statique)*

```python
get_hidden_attributes_names()
```

```text
get the names of the attributes which are never written in an event
(written again by a daughter or a mod which has a private information)
```

Renvoie : list(str)

#### `is_triggered`

```python
is_triggered(event, programManagers)
```

```text
know if an event must launch the scenario, written by each daughter
(called for each event given to the ScenarioManager: it must be fast)
    - event: Event received by the program (device, programmed task, or event of a mod)
    - programManagers: managers of the program, see add_program_manager of ScenarioManager (dict ({name: manager}, {}: there is none))
(the mother never launches: it takes the place of a trigger whose mod is disabled)
```

Renvoie : bool

**Méthodes de ses mères réécrites par cette classe** : `update`, `to_dict`, `from_dict`

## LaunchScenarioAction

Fichier : [`classes/scenarios/scenarioActions/launchScenarioAction.py`](../../../classes/scenarios/scenarioActions/launchScenarioAction.py) · Hérite de : `ScenarioAction`

```text
class which describes the launch of another scenario by a scenario

    the next action waits for the end of the launched scenario
    a scenario in progress can not be launched a second time: two scenarios which launch each other do not turn without end

    example:
        action = LaunchScenarioAction(launchScenarioActionScenarioId=goodNight.uuid, readOnly=False)
```

**Paramètres de création ajoutés par cette classe**

- `launchScenarioActionScenarioId: str = ''`

**Attributs ajoutés par cette classe**

| Attribut | Modifiable | Description |
| --- | --- | --- |
| `launchScenarioActionScenarioId` | oui | uuid of the scenario to launch, "" if it is not chosen (str) |

**Méthodes de ses mères réécrites par cette classe** : `get_launched_scenarios_ids`, `execute`, `update`, `to_dict`, `from_dict`

## NotificationScenarioAction

Fichier : [`classes/scenarios/scenarioActions/notificationScenarioAction.py`](../../../classes/scenarios/scenarioActions/notificationScenarioAction.py) · Hérite de : `ScenarioAction`

```text
class which describes a notification sent by a scenario

    the program gives its manager to the scenarios, with the name NOTIFICATION_MANAGER: see add_program_manager of ScenarioManager
    the notification has the name of the scenario as sender
    the text is never in an event, like the one of a notification

    example:
        scenarioManager.add_program_manager(NOTIFICATION_MANAGER, notificationManager)
        action = NotificationScenarioAction(notificationScenarioActionTitle="Mouvement détecté", notificationScenarioActionText="Dans le couloir", readOnly=False)
```

**Paramètres de création ajoutés par cette classe**

- `notificationScenarioActionTitle: str = ''`
- `notificationScenarioActionText: str = ''`
- `notificationScenarioActionLevel: str = 'information'`

**Attributs ajoutés par cette classe**

| Attribut | Modifiable | Description |
| --- | --- | --- |
| `notificationScenarioActionTitle` | oui | short text of the message, nothing is sent without it (str) |
| `notificationScenarioActionText` | oui | details of the message (str) |
| `notificationScenarioActionLevel` | oui | importance of the message (str: information, good, warning, error) |

**Méthodes de ses mères réécrites par cette classe** : `get_hidden_attributes_names`, `execute`, `update`, `to_dict`, `from_dict`

## ProgrammedTaskScenarioTrigger

Fichier : [`classes/scenarios/scenarioTriggers/programmedTaskScenarioTrigger.py`](../../../classes/scenarios/scenarioTriggers/programmedTaskScenarioTrigger.py) · Hérite de : `ScenarioTrigger`

```text
class which describes a trigger of a scenario: a programmed task is executed (every day at 7:00, every 10 minutes...)

    the events of the ProgrammedTaskManager must be given to the ScenarioManager, see treat_event

    example:
        trigger = ProgrammedTaskScenarioTrigger(programmedTaskScenarioTriggerTaskName="every morning", readOnly=False)
```

**Paramètres de création ajoutés par cette classe**

- `programmedTaskScenarioTriggerTaskName: str = ''`

**Attributs ajoutés par cette classe**

| Attribut | Modifiable | Description |
| --- | --- | --- |
| `programmedTaskScenarioTriggerTaskName` | oui | name of the programmed task, "" if it is not chosen (str) |

**Méthodes de ses mères réécrites par cette classe** : `is_triggered`, `update`, `to_dict`, `from_dict`

## ScenarioManager

Fichier : [`classes/scenarios/scenarioManager.py`](../../../classes/scenarios/scenarioManager.py) · Hérite de : `ElementManager`

```text
class which manages the scenarios of a program (home automation, multimedia...): list, storage, executions

    a scenario is launched by run_scenario in its own thread: the program continues during this time, and several scenarios can be in progress together
    each execution gives its events: scenario started, each action executed or failed, then scenario executed, failed or stopped
    (a scenario launched by another one, or directly by its method run, gives them too)

    the triggers of a scenario launch it without the user, if its conditions are fulfilled: the program gives the events to treat_event
    a scenario whose own orders give an event accepted by its triggers can be launched again and again: choose a sensor or a button, not the lamp that it turns on

    each change of the list or of a scenario is saved immediately, a scenario in progress can not be changed or removed: stop it before
    the result of the executions (state, count, failures) is saved by save_scenario and save_scenarios, and with each other change:
    the memory card of a Raspberry Pi would be used too quickly

    nothing is launched when the scenarios are loaded: a scenario interrupted by the end of the program does not start again

    example:
        class MyManager(ScenarioManager):
            def on_event(self, event):
                if isinstance(event, FailedExecuteScenario):
                    print(event.targetScenarioName, event.extraData["failures"])

        storage = EncryptedElementStorage(storageName="scenarios", storagePath=EncryptedElementStorage.get_storage_path("scenarios", "scenarios.sen"))
        storage.open()

        manager = MyManager(managerName="scenarios", logFilePath="logs/scenarios.log", readOnly=False)
        manager.add_program_manager(HOME_AUTOMATION_DEVICE_MANAGER, deviceManager)
        manager.open(storage)

        manager.add_scenario(goodNight)
        manager.run_scenario(goodNight.uuid)        -> True: it is launched, its end is an event
        manager.stop_scenario(goodNight.uuid)

    security:
        the content of an order (code of a door...) is never in the log, in an event or in an error
        it is in the storage: it must be encrypted
```

**Attributs ajoutés par cette classe**

| Attribut | Modifiable | Description |
| --- | --- | --- |
| `scenariosCount` | non | number of scenarios of the manager (int) |
| `runningScenariosCount` | non | number of scenarios in progress (int) |
| `programManagers` | non | managers of the program used by the actions, the triggers and the conditions, never saved, see add\_program\_manager (dict ({name: manager})) |

**Méthodes ajoutées par cette classe**

#### `load_scenarios`

```python
load_scenarios()
```

```text
read the scenarios of the storage, the ones of the manager are replaced
    - a damaged scenario is signaled and not loaded, it stays in the storage
    - nothing is launched
```

Renvoie : bool (False if the scenarios can not be read, or if one is in progress: the ones of the manager do not change)

#### `add_program_manager`

```python
add_program_manager(managerName: str, programManager: MainClass)
```

```text
give a manager of the program to the actions, to the triggers and to the conditions of the scenarios
(the same name replaces the previous manager, a scenario in progress keeps the previous one)

    example:
        manager.add_program_manager(HOME_AUTOMATION_DEVICE_MANAGER, deviceManager)
```

Renvoie : bool (False if the class is locked, if the name is empty or if the value is not a class of the core)

#### `remove_program_manager`

```python
remove_program_manager(managerName: str)
```

```text
take back a manager of the program: the actions which need it fail and say it
```

Renvoie : bool (False if the class is locked or if the name is unknown)

#### `get_scenario`

```python
get_scenario(scenarioUuid: str)
```

```text
get a scenario: it is the instance used by the manager, it shows its state as soon as it changes
(use the methods of the manager for change it: they create the events and save it)
```

Renvoie : Scenario (None if the scenario is unknown)

#### `get_scenarios`

```python
get_scenarios()
```

```text
get all the scenarios, in the order of the alphabet
```

Renvoie : list(Scenario)

#### `get_scenarios_by_name`

```python
get_scenarios_by_name(scenarioName: str)
```

```text
get the scenarios which have a name: small and big letters are the same, and two scenarios can have the same name
```

Renvoie : list(Scenario) (\[\] if there is none)

#### `get_running_scenarios`

```python
get_running_scenarios()
```

```text
get the scenarios in progress, in the order of the alphabet
```

Renvoie : list(Scenario)

#### `get_failures_count`

```python
get_failures_count(scenarioUuid: str)
```

```text
get the number of executions which have failed one after the other, since the start of the program
```

Renvoie : int (0: the last one has succeeded, or the scenario is unknown)

#### `add_scenario`

```python
add_scenario(scenario: Scenario)
```

```text
add a scenario and save it: the manager uses this instance
```

Renvoie : bool (False if the scenario is locked or not conform, if it is already known, or if it can not be saved)

#### `remove_scenario`

```python
remove_scenario(scenarioUuid: str)
```

```text
remove a scenario, from the storage too
(the scenarios which launch it stay: this action will fail, see get_launched_scenarios_ids of ScenarioTool)
```

Renvoie : bool (False if the scenario is unknown or in progress, or if the storage can not be written)

#### `update_scenario`

```python
update_scenario(scenarioUuid: str, updateData: dict)
```

```text
change the informations of a scenario and save them, the scenario does not change if a value is bad

    example:
        manager.update_scenario(goodNight.uuid, {"scenarioName": "good night", "isActive": False})
```

Renvoie : bool (False if the scenario is unknown or in progress, if a value is bad, or if the scenario can not be saved)

#### `save_scenario`

```python
save_scenario(scenarioUuid: str)
```

```text
save a scenario with the result of its last execution
(it is not saved after each execution: the memory card of a Raspberry Pi would be used too quickly)
```

Renvoie : bool

#### `save_scenarios`

```python
save_scenarios()
```

```text
save all the scenarios with the result of their last execution, for example before the end of the program
```

Renvoie : bool (False if at least one scenario is not saved)

#### `add_action`

```python
add_action(scenarioUuid: str, action: ScenarioAction, position: int = None)
```

```text
add an action to a scenario and save it
(position: 0 for the first action, None for the end)
```

Renvoie : bool (False if the scenario is unknown or in progress, if the action or the position is not accepted, or if the scenario can not be saved)

#### `remove_action`

```python
remove_action(scenarioUuid: str, actionUuid: str)
```

```text
remove an action of a scenario and save it
```

Renvoie : bool (False if the scenario or the action is unknown, if the scenario is in progress, or if it can not be saved)

#### `move_action`

```python
move_action(scenarioUuid: str, actionUuid: str, position: int)
```

```text
change the position of an action, 0 for the first one, and save the scenario
```

Renvoie : bool (False if the scenario or the action is unknown, if the scenario is in progress, if the position does not exist, or if the scenario can not be saved)

#### `update_action`

```python
update_action(scenarioUuid: str, actionUuid: str, updateData: dict)
```

```text
change the informations of an action and save its scenario, the action does not change if a value is bad

    example:
        manager.update_action(goodNight.uuid, wait.uuid, {"waitScenarioActionDuration": 60.0})
```

Renvoie : bool (False if the scenario or the action is unknown, if the scenario is in progress, if a value is bad, or if the scenario can not be saved)

#### `add_trigger`

```python
add_trigger(scenarioUuid: str, trigger: ScenarioTrigger)
```

```text
add a trigger to a scenario and save it
```

Renvoie : bool (False if the scenario is unknown or in progress, if the trigger is not accepted, or if the scenario can not be saved)

#### `remove_trigger`

```python
remove_trigger(scenarioUuid: str, triggerUuid: str)
```

```text
remove a trigger of a scenario and save it
```

Renvoie : bool (False if the scenario or the trigger is unknown, if the scenario is in progress, or if it can not be saved)

#### `update_trigger`

```python
update_trigger(scenarioUuid: str, triggerUuid: str, updateData: dict)
```

```text
change the informations of a trigger and save its scenario, the trigger does not change if a value is bad

    example:
        manager.update_trigger(corridor.uuid, motion.uuid, {"deviceScenarioTriggerTargetId": otherSensor.uuid})
```

Renvoie : bool (False if the scenario or the trigger is unknown, if the scenario is in progress, if a value is bad, or if the scenario can not be saved)

#### `add_condition`

```python
add_condition(scenarioUuid: str, condition: ScenarioCondition)
```

```text
add a condition to a scenario and save it
```

Renvoie : bool (False if the scenario is unknown or in progress, if the condition is not accepted, or if the scenario can not be saved)

#### `remove_condition`

```python
remove_condition(scenarioUuid: str, conditionUuid: str)
```

```text
remove a condition of a scenario and save it
```

Renvoie : bool (False if the scenario or the condition is unknown, if the scenario is in progress, or if it can not be saved)

#### `update_condition`

```python
update_condition(scenarioUuid: str, conditionUuid: str, updateData: dict)
```

```text
change the informations of a condition and save its scenario, the condition does not change if a value is bad

    example:
        manager.update_condition(corridor.uuid, night.uuid, {"timeScenarioConditionStartHour": "21:30"})
```

Renvoie : bool (False if the scenario or the condition is unknown, if the scenario is in progress, if a value is bad, or if the scenario can not be saved)

#### `treat_event`

```python
treat_event(event: Event)
```

```text
give an event to the triggers of all the scenarios: the program calls it in the on_event of its other managers
(it does not wait for the end of the scenarios, and never uses the lock of the manager: see run_scenario)

    example:
        class MyDeviceManager(HomeAutomationDeviceManager):
            def on_event(self, event):
                scenarioManager.treat_event(event)
```

Renvoie : int (number of launched scenarios)

#### `get_fired_trigger`

```python
get_fired_trigger(scenario: Scenario, event: Event)
```

```text
method used by treat_event for get the first trigger of a scenario which accepts an event
(a trigger which crashes, in a mod, is an event: the other ones are still read)
```

Renvoie : ScenarioTrigger (None if there is none)

#### `check_conditions`

```python
check_conditions(scenario: Scenario)
```

```text
method used by treat_event for know if all the conditions of a scenario are fulfilled now
(a condition which crashes, in a mod, refuses the launch)
```

Renvoie : bool (True if there is no condition)

#### `get_actions_rights`

```python
get_actions_rights(actions: list)
```

```text
get the rights needed by actions, with the ones of the scenarios that they launch
```

Renvoie : list(str) (each right only one time)

#### `get_launch_rights`

```python
get_launch_rights(scenarioUuid: str)
```

```text
get the rights that a user needs for launch a scenario by hand: a guest can not open the garage with a scenario
(the manager does not know the users: the program checks the rights. A trigger launches the scenario without them)

    example:
        rights.execute(session, manager.get_launch_rights(scenarioUuid), manager.run_scenario, scenarioUuid)
```

Renvoie : list(str) (\[\] if the scenario is unknown: check\_rights refuses it)

#### `get_writing_rights`

```python
get_writing_rights(actions: list)
```

```text
get the rights that a user needs for write actions in a scenario: nobody can write what he is not allowed to do

    example:
        rights.execute(session, manager.get_writing_rights([action]), manager.add_action, scenarioUuid, action)
```

Renvoie : list(str)

#### `run_scenario`

```python
run_scenario(scenarioUuid: str)
```

```text
launch a scenario in its own thread: it does not wait for its end, see on_event and wait_scenario
(the lock of the manager is never used here: a scenario can be launched by the event of another manager without block the two managers)
```

Renvoie : bool (False if the scenario is unknown or can not be launched: locked, disabled, expired or already in progress)

#### `restart_scenario`

```python
restart_scenario(scenarioUuid: str)
```

```text
launch a scenario from its first action: if it is in progress it is stopped before, and started again as soon as it is stopped
(example: a new motion in the corridor, the wait before the light is turned off starts again)
```

Renvoie : bool (False if the scenario is unknown or can not be launched)

#### `stop_scenario`

```python
stop_scenario(scenarioUuid: str)
```

```text
stop a scenario in progress: its wait ends now, its next actions are not done (the orders already sent are not cancelled)
(it does not wait for its end: the event ScenarioStopped is sent when it is really stopped, see wait_scenario)
```

Renvoie : bool (False if the scenario is unknown or not in progress)

#### `stop_scenarios`

```python
stop_scenarios()
```

```text
stop all the scenarios in progress, for example before the end of the program
```

Renvoie : int (number of stopped scenarios)

#### `wait_scenario`

```python
wait_scenario(scenarioUuid: str, timeout: float = None)
```

```text
wait for the end of a scenario launched by run_scenario, and of its events
(timeout: maximum duration in seconds, None for wait without limit)
```

Renvoie : bool (False if the scenario is unknown or still in progress)

#### `wait_scenarios`

```python
wait_scenarios(timeout: float = None)
```

```text
wait for the end of all the scenarios launched by run_scenario
(timeout: maximum duration in seconds for all the scenarios, None for wait without limit)
```

Renvoie : bool (False if at least one scenario is still in progress)

#### `on_scenario_started`

```python
on_scenario_started(scenario: Scenario)
```

```text
method called by a scenario at the start of its execution: it creates its event
```

Renvoie : None

#### `on_action_started`

```python
on_action_started(scenario: Scenario, action: ScenarioAction)
```

```text
method called by a scenario before each of its actions: it creates its event
```

Renvoie : None

#### `on_action_ended`

```python
on_action_ended(scenario: Scenario, action: ScenarioAction, failures: list, duration: float)
```

```text
method called by a scenario after each of its actions: it creates its event
(failures: [] if the action has succeeded, duration: in seconds)
```

Renvoie : None

#### `on_scenario_ended`

```python
on_scenario_ended(scenario: Scenario, state: str, failures: list, duration: float)
```

```text
method called by a scenario at the end of its execution: it creates its event
    - state: succeeded, failed or stopped
    - failures: all the failures of its actions
    - duration: in seconds
```

Renvoie : None

#### `search_scenario`

```python
search_scenario(scenarioUuid: str)
```

```text
method used by the methods which use a scenario: a scenario not found is an event
```

Renvoie : Scenario (None if the manager is locked or if the scenario is unknown)

#### `get_launch_refusal`

```python
get_launch_refusal(scenario: Scenario)
```

```text
method used by run_scenario for explain why a scenario can not be launched
```

Renvoie : str ("" if it can be launched)

#### `apply_change`

```python
apply_change(scenario: Scenario, change, *values)
```

```text
do a change of a scenario then save it: the scenario does not change if something is refused
    - change: method which does the change and returns False if it refuses it, for example scenario.add_action
    - values: values given to this method
```

Renvoie : str (reason of the refusal, "" if the change is done)

#### `save_record`

```python
save_record(scenario: Scenario)
```

```text
write a scenario in the storage, without event
```

Renvoie : bool

#### `emit_scenario_event`

```python
emit_scenario_event(operation: str, scenario: Scenario = None, subEvent: str = '', extraData: dict = None, **values)
```

```text
create an event about a scenario and emit it: it is written in the log and given to on_event
    - scenario: None if the scenario is unknown
    - values: attributes which only exist in this event, for example scenarioDuration
```

Renvoie : bool (False if on\_event failed)

#### `emit_part_event`

```python
emit_part_event(operation: str, scenario: Scenario, part=None, subEvent: str = '', extraData: dict = None, **values)
```

```text
create an event about an action, a trigger or a condition of a scenario and emit it: the uuid and the name of the scenario are in its extraData
    - part: ScenarioAction, ScenarioTrigger or ScenarioCondition, None if it is unknown
    - values: attributes which only exist in this event, for example scenarioActionDuration
```

Renvoie : bool (False if on\_event failed)

#### `get_changes`

```python
get_changes(instance, oldAttributes: dict, updateData: dict)
```

```text
get the old and the new values of the changed informations of a scenario or of one of its parts, for the extraData of an event
(the hidden informations, like the content of an order, are never in it)

    example:
        {"oldValues": {"scenarioName": "night"}, "newValues": {"scenarioName": "good night"}}
```

Renvoie : dict

**Méthodes de ses mères réécrites par cette classe** : `open`, `get_event_classes`, `get_event_text`

## ScenarioTool

Fichier : [`classes/tools/scenarioTools/scenarioTool.py`](../../../classes/tools/scenarioTools/scenarioTool.py) · Hérite de : `Tool`

```text
class contained all basic information/functinality of a scenario tool

    (it creates the usual actions, it saves and loads the scenarios, and it answers to simple questions about them: it keeps nothing)
    (it launches nothing: see run of Scenario)

    example, the scenario "good night":
        scenario = Scenario(scenarioName="good night", readOnly=False)
        scenario.add_action(DeviceScenarioTool.create_brightness_action(20, SCENARIO_TARGET_PLACE, corridor.placeId))
        scenario.add_action(ScenarioTool.create_wait_action(120))
        scenario.add_action(DeviceScenarioTool.create_turn_off_action(SCENARIO_TARGET_DOMICILE))

        record = ScenarioTool.get_scenario_record(scenario)      # dict to save, or to send
        scenario = ScenarioTool.build_scenario(record)           # the same scenario, with its actions
```

**Méthodes ajoutées par cette classe**

#### `create_wait_action` *(statique)*

```python
create_wait_action(duration: float, actionName: str = '')
```

```text
create the action which waits before the next one, in seconds

    example:
        ScenarioTool.create_wait_action(120)
```

Renvoie : WaitScenarioAction (None if a value is not conform)

#### `create_launch_action` *(statique)*

```python
create_launch_action(scenarioUuid: str, actionName: str = '')
```

```text
create the action which launches another scenario

    example:
        ScenarioTool.create_launch_action(goodNight.uuid)
```

Renvoie : LaunchScenarioAction (None if a value is not conform)

#### `create_notification_action` *(statique)*

```python
create_notification_action(title: str, text: str = '', level: str = 'information', actionName: str = '')
```

```text
create the action which sends a notification to the users
(the program gives its NotificationManager to the ScenarioManager, see add_program_manager)

    example:
        ScenarioTool.create_notification_action("Mouvement détecté", "Dans le couloir", NOTIFICATION_LEVEL_WARNING)
```

Renvoie : NotificationScenarioAction (None if a value is not conform)

#### `create_programmed_task_trigger` *(statique)*

```python
create_programmed_task_trigger(programmedTaskName: str, triggerName: str = '')
```

```text
create a trigger on the execution of a programmed task
```

Renvoie : ProgrammedTaskScenarioTrigger (None if a value is not conform)

#### `create_time_condition` *(statique)*

```python
create_time_condition(startHour: str, endHour: str, days: list = None, conditionName: str = '')
```

```text
create a condition on the hour and on the day (days: 0 for monday to 6 for sunday, None for every day)

    example, at night:
        create_time_condition("22:00", "06:00")
```

Renvoie : TimeScenarioCondition (None if a value is not conform)

#### `get_class` *(statique)*

```python
get_class(className: str, motherClass: type)
```

```text
get a class from its name: the mother (ScenarioAction, ScenarioTrigger, ScenarioCondition or Scenario), or one of its daughters
(a daughter written by a mod is found as soon as the mod is loaded)
```

Renvoie : class (None if the name is unknown)

#### `get_classes_names` *(statique)*

```python
get_classes_names(instance, motherClass: type)
```

```text
get the name of the class of an instance, then the names of its mothers until motherClass (ScenarioAction, ScenarioTrigger, ScenarioCondition or Scenario)
(they are saved with it: if the class of a mod is not found, the first known mother is used)
```

Renvoie : list(str) (\[\] if the instance does not inherit of motherClass)

#### `get_action_record` *(statique)*

```python
get_action_record(action: ScenarioAction, lastRecord: dict = None)
```

```text
get the dict to save for an action: its data and the names of its classes
    - lastRecord: record from which it was built. If its class was unknown (mod disabled), its name and its own informations are kept
    - a content can be private (code of a door...): the record must be saved in an encrypted file
```

Renvoie : dict ({} if it is not conform)

#### `build_action` *(statique)*

```python
build_action(record: dict)
```

```text
build again an action from its record, with the first of its classes which is known
(the class of a mod which is disabled, or which fails, is replaced by its mother, which does nothing and says it)
```

Renvoie : ScenarioAction (None if the record is damaged)

#### `get_trigger_record` *(statique)*

```python
get_trigger_record(trigger: ScenarioTrigger, lastRecord: dict = None)
```

```text
get the dict to save for a trigger: its data and the names of its classes, see get_action_record
```

Renvoie : dict ({} if it is not conform)

#### `build_trigger` *(statique)*

```python
build_trigger(record: dict)
```

```text
build again a trigger from its record, with the first of its classes which is known
(the class of a mod which is disabled, or which fails, is replaced by its mother, which never launches the scenario)
```

Renvoie : ScenarioTrigger (None if the record is damaged)

#### `get_condition_record` *(statique)*

```python
get_condition_record(condition: ScenarioCondition, lastRecord: dict = None)
```

```text
get the dict to save for a condition: its data and the names of its classes, see get_action_record
```

Renvoie : dict ({} if it is not conform)

#### `build_condition` *(statique)*

```python
build_condition(record: dict)
```

```text
build again a condition from its record, with the first of its classes which is known
(the class of a mod which is disabled, or which fails, is replaced by its mother, which never accepts the launch)
```

Renvoie : ScenarioCondition (None if the record is damaged)

#### `get_part_record` *(statique)*

```python
get_part_record(part, partClass: type, prefix: str, lastRecord: dict = None)
```

```text
method used by get_action_record, get_trigger_record and get_condition_record for get the dict to save for a part of a scenario
    - partClass: ScenarioAction, ScenarioTrigger or ScenarioCondition
    - prefix: start of the names in the record, example: "action" for "actionData"
```

Renvoie : dict ({} if it is not conform)

#### `build_part` *(statique)*

```python
build_part(record: dict, partClass: type, prefix: str)
```

```text
method used by build_action, build_trigger and build_condition for build again a part of a scenario from its record, see get_part_record
```

Renvoie : ScenarioAction, ScenarioTrigger or ScenarioCondition (None if the record is damaged)

#### `get_scenario_record` *(statique)*

```python
get_scenario_record(scenario: Scenario, lastRecord: dict = None)
```

```text
get the dict to save for a scenario: its data and the names of its classes
    - lastRecord: record from which it was built. If its class was unknown (mod disabled), its name and its own informations are kept
    - a content can be private (code of a door...): the record must be saved in an encrypted file
```

Renvoie : dict ({} if it is not conform)

#### `build_scenario` *(statique)*

```python
build_scenario(record: dict)
```

```text
build again a scenario from its record, with the first of its classes which is known
(the class of a mod which is disabled, or which fails, is replaced by its mother)
```

Renvoie : Scenario (None if the record is damaged)

#### `compare_contents` *(statique)*

```python
compare_contents(content, comparison: str, awaitedContent)
```

```text
method used by the scenarios for compare a content (value of a device, title of a film...) with an awaited one
(comparison: see SCENARIO_COMPARISONS, lower and higher only accept the numbers)

    example:
        compare_contents(26.5, "higher", 25)    -> True
```

Renvoie : bool (False if the content is unknown, or if the two contents can not be compared)

#### `get_launched_scenarios_ids` *(statique)*

```python
get_launched_scenarios_ids(scenario: Scenario)
```

```text
get the uuids of the scenarios launched by the actions of a scenario (useful before the removal of a scenario)
```

Renvoie : list(str) (\[\] if there is none)

#### `have_loop` *(statique)*

```python
have_loop(scenario: Scenario, scenarios: list)
```

```text
know if a scenario ends by launching itself, directly or through the other ones
(such a scenario does not turn without end, its second launch is refused: it is only a mistake to show to the user)
```

Renvoie : bool

#### `get_waits_duration` *(statique)*

```python
get_waits_duration(scenario: Scenario, scenarios: list, knownDurations: dict = None)
```

```text
get the total duration of the waits of a scenario and of the scenarios that it launches: it never ends before
(knownDurations: only used by the method itself, for read each scenario only one time)
```

Renvoie : float (in seconds, 0.0 if there is no wait)

#### `sort_scenarios` *(statique)*

```python
sort_scenarios(scenarios: list)
```

```text
sort scenarios in the order of the alphabet, for show them
(two scenarios can have the same name: their uuid is then used, the order never changes)
```

Renvoie : list(Scenario) (the values which are not a scenario are not kept)

## TimeScenarioCondition

Fichier : [`classes/scenarios/scenarioConditions/timeScenarioCondition.py`](../../../classes/scenarios/scenarioConditions/timeScenarioCondition.py) · Hérite de : `ScenarioCondition`

```text
class which describes a condition of a scenario on the hour and on the day: only at night, only the weekend...

    the hours are in the local time of the computer, like the ones that the user reads on the clock
    the start is accepted, the end is refused. The same hour two times: all the day
    a night which ends the next day belongs to the day of its start: friday 22:00 -> 6:00 is still good on saturday at 3:00

    example, the nights of the weekend:
        condition = TimeScenarioCondition(timeScenarioConditionStartHour="22:00", timeScenarioConditionEndHour="06:00", timeScenarioConditionDays=[4, 5], readOnly=False)
```

**Paramètres de création ajoutés par cette classe**

- `timeScenarioConditionStartHour: str = '00:00'`
- `timeScenarioConditionEndHour: str = '00:00'`
- `timeScenarioConditionDays: list = None`

**Attributs ajoutés par cette classe**

| Attribut | Modifiable | Description |
| --- | --- | --- |
| `timeScenarioConditionStartHour` | oui | first accepted hour, in local time (str, example: "22:00") |
| `timeScenarioConditionEndHour` | oui | hour from which the condition is refused, in local time (str, example: "06:00") |
| `timeScenarioConditionDays` | oui | accepted days (list(int), 0: monday, 6: sunday, \[\]: never) |

**Méthodes ajoutées par cette classe**

#### `is_datetime_accepted`

```python
is_datetime_accepted(localDatetime: datetime)
```

```text
know if a datetime, in the local time of the computer, is accepted: its day and its hour
```

Renvoie : bool

**Méthodes de ses mères réécrites par cette classe** : `is_fulfilled`, `update`, `to_dict`, `from_dict`

## WaitScenarioAction

Fichier : [`classes/scenarios/scenarioActions/waitScenarioAction.py`](../../../classes/scenarios/scenarioActions/waitScenarioAction.py) · Hérite de : `ScenarioAction`

```text
class which describes a wait between two actions of a scenario

    the wait ends immediately if the scenario is stopped

    example, wait 2 minutes:
        action = WaitScenarioAction(waitScenarioActionDuration=120, readOnly=False)
```

**Paramètres de création ajoutés par cette classe**

- `waitScenarioActionDuration: float = 1.0`

**Attributs ajoutés par cette classe**

| Attribut | Modifiable | Description |
| --- | --- | --- |
| `waitScenarioActionDuration` | oui | duration of the wait, in seconds (float, 1 day maximum) |

**Méthodes de ses mères réécrites par cette classe** : `execute`, `update`, `to_dict`, `from_dict`
