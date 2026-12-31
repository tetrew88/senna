"""extra import"""
import copy
import threading
import time
from datetime import datetime

"""core imports"""
from globalValues import SCENARIO_FAILED
from globalValues import SCENARIO_FAILURE_ANSWER_NOT_CONFORM
from globalValues import SCENARIO_RUNNING
from globalValues import SCENARIO_STATES
from globalValues import SCENARIO_STOPPED
from globalValues import SCENARIO_SUCCEEDED
from globalValues import SCENARIO_WAITING
from classes.scenarios.scenarioActions.scenarioAction import ScenarioAction
from classes.scenarios.scenarioConditions.scenarioCondition import ScenarioCondition
from classes.scenarios.scenarioTriggers.scenarioTrigger import ScenarioTrigger
from classes.mainClass import *
from classes.tools.timeTools.timeTool import TimeTool

"""basic values"""
BASIC_DESCRIPTION = "instance of scenario"
BASIC_CLASS_DESCRIPTION = "class which describes a scenario: actions done one after the other, its triggers and its conditions"

class Scenario(MainClass):
    """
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

            heritage:
                MainClass

            parameters:
                id: int
                readOnly: bool
                isActive: bool
                instanceVersion: int
                classId: int
                classCode: int
                classLevel: int (0: default, 1: low, 2: medium, 3: high)
                className: str
                classDescription: str
                classType: str
                description: str
                extraData: dict
                tags: list
                sourceName: str
                timeToLive: int (in seconds, 0: immortal)
                priority: int (0: default, 1: low, 2: medium, 3: high)

                scenarioName: str
                scenarioActions: list
                scenarioTriggers: list
                scenarioConditions: list
                scenarioIsRestarted: bool

            properties:
                readOnly: allow to know if the class is locked, a locked class can not be modified (bool)

                identifications informations:
                    id: id of the element (int)
                    uuid: unique identifier of the element, created automatically (str) (readonly)
                    sourceName: identification of the source of the class (str)

                life cycle of the class:
                    timeToLive: duration of validity of the element in seconds, counted since the last modification (int (0: immortal))
                    instantiationDatetime: datetime of the creation of the class, in UTC (datetime) (readonly)
                    strInstantiationDatetime: text in the local time of the computer (str) (readonly)
                    instantiationDatetimeIsoFormat: iso text in UTC, used for save and transmit the datetime (str) (readonly)

                    update informations:
                        instanceVersion: version of the instance, increased by 1 at each modification (int)
                        lastModificationDatetime: datetime of the last modification of the class, in UTC (datetime)
                        strLastModificationDatetime: text in the local time of the computer (str) (readonly)
                        lastModificationDatetimeIsoFormat: iso text in UTC, used for save and transmit the datetime (str) (readonly)

                main class informations:
                    classType: type of class (str)
                    classId: id of the class (int)
                    classCode: code of the class (int(hexa))
                    classLevel: level of the class (int (0: default, 1: low, 2: medium, 3: high))
                    className: name of the class (str)
                    classDescription: description of the class (str)

                scenario informations:
                    scenarioName: name of the scenario, chosen by the user, "" if it is unknown (str)
                    scenarioActions: actions of the scenario, in the order of their execution (list(ScenarioAction))
                    scenarioTriggers: what launches the scenario without the user, only one is enough, see treat_event of ScenarioManager (list(ScenarioTrigger), []: it is only launched by hand)
                    scenarioConditions: what must be true when a trigger wants to launch the scenario, all of them are needed (list(ScenarioCondition), []: always)
                    scenarioIsRestarted: a trigger during the execution starts it again, for example a new motion restarts the wait before the light is turned off (bool (False: this trigger is ignored))
                    scenarioActionsCount: number of actions of the scenario (int) (readonly)

                execution informations:
                    scenarioState: state of the scenario (str: waiting, running, succeeded, failed, stopped) (readonly)
                    scenarioIsRunning: allow to know if the scenario is in progress in this program, never saved (bool) (readonly)
                    scenarioExecutionsCount: number of executions started (int) (readonly)
                    scenarioLastFailures: failures of the last execution, or of the one in progress (list(dict)) (readonly)
                    scenarioLastExecutionDatetime: datetime of the start of the last execution, in UTC (datetime (None: never launched)) (readonly)
                    scenarioLastExecutionDatetimeIsoFormat: iso text in UTC, used for save and transmit the datetime, "" if it is None (str) (readonly)
                    strScenarioLastExecutionDatetime: text in the local time of the computer, "" if it is None (str) (readonly)

                extra:
                    description: description of the element (str)
                    extraData: used for store extra data of the element, the keys must be str (dict)
                    tags: list of tag (list(str))
                    checksum: fingerprint of the content of the class, it changes if an attribute changes (str) (readonly)
                    priority: priority of the element (int (0: default, 1: low, 2: medium, 3: high))

                status informations:
                    isActive: allow to know if the element is active (bool)
                    isConform: allow to know if the class is conform, all its attributes have an awaited value (bool) (readonly)
                    isExpired: allow to know if the class is expired, its timeToLive is exceeded (bool) (readonly)

            methods:
                __init__: init of the class, raise an error if a value is not conform

                static methods:
                    check_attribute_type_conformity: method used for check if an attribute has the awaited type (return: bool)
                    check_name_conformity: method used for check if a value can be the name of a scenario (return: bool)
                    check_actions_conformity: method used for check if a value is a list of conform actions, all different (return: bool)
                    check_triggers_conformity: method used for check if a value is a list of conform triggers, all different (return: bool)
                    check_conditions_conformity: method used for check if a value is a list of conform conditions, all different (return: bool)
                    check_parts_conformity: method used for check if a value is a list of conform parts of a scenario, all different (return: bool)
                    check_last_failures_conformity: method used for check if a value can be the failures of an execution (return: bool)
                    get_restored_attributes_names: method used for get the names of the attributes which are not given to the __init__ when the class is built again (return: list(str))
                    get_hidden_attributes_names: method used for get the names of the attributes which are never written in an event (return: list(str))
                    __init_from_dict__: method used for initialize the class from a dict, written in MainClass (return: Scenario)
                    __init_from_json__: method used for initialize the class from json value, written in MainClass (return: Scenario)
                    __init_from_bytes__: method used for initialize the class from bytes value, written in MainClass (return: Scenario)

                check methods:
                    check_scenarioName_conformity: method used for check the conformity of the scenarioName attribute (return: bool)
                    check_scenarioActions_conformity: method used for check the conformity of the scenarioActions attribute (return: bool)
                    check_scenarioTriggers_conformity: method used for check the conformity of the scenarioTriggers attribute (return: bool)
                    check_scenarioConditions_conformity: method used for check the conformity of the scenarioConditions attribute (return: bool)
                    check_scenarioIsRestarted_conformity: method used for check the conformity of the scenarioIsRestarted attribute (return: bool)
                    check_execution_informations_conformity: method used for check the conformity of the informations of the executions (return: bool)
                    check_position_conformity: method used for check if a value can be the position of an action (return: bool)
                    check_attributes_conformity: method used for check the conformity of all attributes of the class (return: bool)

                actions methods:
                    get_action: method used for get an action from its uuid (return: ScenarioAction (None if the action is unknown))
                    add_action: method used for add an action, at the end or at a given position (return: bool)
                    remove_action: method used for remove an action (return: bool)
                    move_action: method used for change the position of an action (return: bool)

                triggers methods:
                    get_trigger: method used for get a trigger from its uuid (return: ScenarioTrigger (None if the trigger is unknown))
                    add_trigger: method used for add a trigger (return: bool)
                    remove_trigger: method used for remove a trigger (return: bool)

                conditions methods:
                    get_condition: method used for get a condition from its uuid (return: ScenarioCondition (None if the condition is unknown))
                    add_condition: method used for add a condition (return: bool)
                    remove_condition: method used for remove a condition (return: bool)

                execution methods:
                    can_run: method used for know if the scenario can be launched now (return: bool)
                    run: method used for do all the actions, one after the other, and wait for their end (return: bool (True if everything has succeeded))
                    execute_actions: method used by run for do the actions of a started execution (return: bool (True if everything has succeeded))
                    stop: method used for stop the execution in progress (return: bool)
                    start_execution: method used by run for note the start of an execution (return: bool)
                    run_action: method used by run for do one action, an action which crashes is a failure (return: list(dict))
                    end_execution: method used by run for note the end of the execution (return: bool)
                    get_execution_duration: method used for get the duration of the execution in progress (return: float (in seconds, 0.0 if the scenario is not in progress))
                    on_action_ended: method called after each action, written again for follow the execution (return: None)

                manager methods:
                    set_scenario_manager: method used by a ScenarioManager for follow the executions of the scenario (return: None)
                    warn_manager: method used during an execution for call a method of the manager of the scenario (return: bool)

                methods given to the actions, during an execution:
                    wait: method used for wait without block the stop of the scenario (return: bool (False if the scenario is stopped))
                    is_stop_asked: method used for know if the scenario must stop (return: bool)
                    get_stop_event: method used for give the same stop to another scenario (return: threading.Event)
                    get_known_scenarios: method used for get the scenarios which can be launched by an action (return: list(Scenario))
                    get_known_scenario: method used for get one of these scenarios from its uuid (return: Scenario (None if it is unknown))

                restore methods:
                    restore_informations: method used for restore the saved informations of the class, called by __init_from_dict__ (return: bool)
                    restore_actions: method used for build again the actions from their records (return: bool)
                    restore_triggers: method used for build again the triggers from their records (return: bool)
                    restore_conditions: method used for build again the conditions from their records (return: bool)
                    restore_execution_informations: method used for restore the informations of the executions from a dict (return: bool)

                update methods:
                    update: method used for update the class from a dict: the keys are the names of the attributes, the unknown keys are ignored (return: bool)

                trans type methods:
                    to_dict: method used for trans type the class in dict (return: dict ({} if the class is not conform))
                    from_dict: method used for set the class from dict, the class does not change if a data is bad (return: bool)

                base methods:
                    __str__: method used for get the text of the class (return: str (NOT_CONFORM_TEXT if the class is not conform))

            (the orders are only asked: scenarioLastFailures does not say if a device which accepted an order really did it, see HomeAutomationDeviceMonitor)
    """

    def __init__(self, scenarioName: str = "", scenarioActions: list = None, scenarioTriggers: list = None, scenarioConditions: list = None, scenarioIsRestarted: bool = False, id: int = 0, readOnly: bool = True, classType: str = "Scenario", description: str = BASIC_DESCRIPTION, extraData: dict = None, classId: int = 0, classLevel: int = 0, classCode: int = 0, className: str = "Scenario", isActive: bool = True, instanceVersion: int = 1, classDescription: str = BASIC_CLASS_DESCRIPTION, tags: list = None, sourceName: str = BASIC_SOURCE_NAME, timeToLive: int = 0, priority: int = 0):
        try:
            MainClass.__init__(self,
                               id=id,
                               readOnly=readOnly,
                               classType=classType,
                               description=description,
                               extraData=extraData,
                               classId=classId,
                               classLevel=classLevel,
                               classCode=classCode,
                               className=className,
                               isActive=isActive,
                               instanceVersion=instanceVersion,
                               classDescription=classDescription,
                               tags=tags,
                               sourceName=sourceName,
                               timeToLive=timeToLive,
                               priority=priority
                               )

            if scenarioActions is None:
                scenarioActions = []

            if scenarioTriggers is None:
                scenarioTriggers = []

            if scenarioConditions is None:
                scenarioConditions = []

            if scenarioName == "" or self.check_name_conformity(scenarioName):
                if self.check_actions_conformity(scenarioActions):
                    if self.check_triggers_conformity(scenarioTriggers):
                        if self.check_conditions_conformity(scenarioConditions):
                            if self.check_attribute_type_conformity(scenarioIsRestarted, bool):
                                self._scenarioName = scenarioName
                                self._scenarioActions = scenarioActions.copy()
                                self._scenarioTriggers = scenarioTriggers.copy()
                                self._scenarioConditions = scenarioConditions.copy()
                                self._scenarioIsRestarted = scenarioIsRestarted
                                self._scenarioState = SCENARIO_WAITING
                                self._scenarioExecutionsCount = 0
                                self._scenarioLastFailures = []
                                self._scenarioLastExecutionDatetime = None

                                # records of the actions, triggers and conditions when the scenario was loaded: they keep the informations of a disabled mod
                                self._actionsRecords = {}
                                self._triggersRecords = {}
                                self._conditionsRecords = {}

                                # values which only exist in the current program, never saved
                                self._isRunning = False
                                self._stopEvent = threading.Event()
                                self._knownScenarios = []
                                self._executionStart = 0.0
                                self._scenarioManager = None
                                self._scenarioLock = threading.RLock()
                            else:
                                raise TypeError("scenarioIsRestarted must be bool")
                        else:
                            raise TypeError("scenarioConditions must be list of conform conditions, all different")
                    else:
                        raise TypeError("scenarioTriggers must be list of conform triggers, all different")
                else:
                    raise TypeError("scenarioActions must be list of conform actions, all different")
            else:
                raise TypeError("scenarioName must be a short text without invisible character")

        except Exception as error:
            raise error

    ###static methods###
    @staticmethod
    def check_name_conformity(name):
        """
            method used for check if a value can be the name of a scenario: same rule as the name of an action

                return:
                    bool
        """
        return ScenarioAction.check_name_conformity(name)

    @staticmethod
    def check_actions_conformity(actions):
        """
            method used for check if a value is a list of conform actions, all different

                return:
                    bool
        """
        return Scenario.check_parts_conformity(actions, ScenarioAction)

    @staticmethod
    def check_triggers_conformity(triggers):
        """
            method used for check if a value is a list of conform triggers, all different

                return:
                    bool
        """
        return Scenario.check_parts_conformity(triggers, ScenarioTrigger)

    @staticmethod
    def check_conditions_conformity(conditions):
        """
            method used for check if a value is a list of conform conditions, all different

                return:
                    bool
        """
        return Scenario.check_parts_conformity(conditions, ScenarioCondition)

    @staticmethod
    def check_parts_conformity(parts, partClass: type):
        """
            method used for check if a value is a list of conform parts of a scenario, all different
            (partClass: ScenarioAction, ScenarioTrigger or ScenarioCondition)

                return:
                    bool
        """
        partsAreConform = False
        partsUuids = []

        if MainClass.check_attribute_type_conformity(parts, list):
            partsAreConform = True

            # only one bad part is enough for refuse the list
            for part in parts:
                if isinstance(part, partClass) and part.check_conformity() and part.uuid not in partsUuids:
                    partsUuids.append(part.uuid)
                else:
                    partsAreConform = False
                    break

        return partsAreConform

    @staticmethod
    def check_last_failures_conformity(failures):
        """
            method used for check if a value can be the failures of an execution: the ones of the actions, with the uuid and the name of the action

                return:
                    bool
        """
        failuresAreConform = False

        if MainClass.check_attribute_type_conformity(failures, list):
            failuresAreConform = True

            for failure in failures:
                if (MainClass.check_attribute_type_conformity(failure, dict) == False
                        or set(failure.keys()) != {"actionUuid", "actionName", "targetUuid", "reason"}
                        or all(MainClass.check_attribute_type_conformity(value, str) for value in failure.values()) == False):
                    failuresAreConform = False
                    break

        return failuresAreConform

    @staticmethod
    def get_restored_attributes_names():
        """
            method used for get the names of the attributes which are not given to the __init__ when the class is built again: restore_informations builds the actions, the triggers and the conditions

                return:
                    list(str)
        """
        return MainClass.get_restored_attributes_names() + ["scenarioActions", "scenarioTriggers", "scenarioConditions"]

    @staticmethod
    def get_hidden_attributes_names():
        """
            method used for get the names of the attributes which are never written in an event: the actions, the triggers and the conditions can contain a private value

                return:
                    list(str)
        """
        return ["scenarioActions", "scenarioTriggers", "scenarioConditions"]

    ###Properties###
    @property
    def scenarioName(self):
        return self._scenarioName

    @scenarioName.setter
    def scenarioName(self, value):
        if self.readOnly == False:
            if value == "" or self.check_name_conformity(value):
                self._scenarioName = value
                self.update_update_informations()
            else:
                raise TypeError("scenarioName must be a short text without invisible character")
        else:
            raise PermissionError("readOnly class")

    @property
    def scenarioActions(self):
        # locked scenario: locked copies of the actions are given, their modification would have no effect
        if self.readOnly:
            actions = copy.deepcopy(self._scenarioActions)

            for action in actions:
                action._readOnly = True

            return actions

        # copy of the list only: the actions are the ones of the scenario
        return self._scenarioActions.copy()

    @scenarioActions.setter
    def scenarioActions(self, value):
        if self.readOnly == False:
            if self.check_actions_conformity(value):
                self._scenarioActions = value.copy()
                self.update_update_informations()
            else:
                raise TypeError("scenarioActions must be list of conform actions, all different")
        else:
            raise PermissionError("readOnly class")

    @property
    def scenarioTriggers(self):
        # locked scenario: locked copies of the triggers are given, their modification would have no effect
        if self.readOnly:
            triggers = copy.deepcopy(self._scenarioTriggers)

            for trigger in triggers:
                trigger._readOnly = True

            return triggers

        # copy of the list only: the triggers are the ones of the scenario
        return self._scenarioTriggers.copy()

    @scenarioTriggers.setter
    def scenarioTriggers(self, value):
        if self.readOnly == False:
            if self.check_triggers_conformity(value):
                self._scenarioTriggers = value.copy()
                self.update_update_informations()
            else:
                raise TypeError("scenarioTriggers must be list of conform triggers, all different")
        else:
            raise PermissionError("readOnly class")

    @property
    def scenarioConditions(self):
        # locked scenario: locked copies of the conditions are given, their modification would have no effect
        if self.readOnly:
            conditions = copy.deepcopy(self._scenarioConditions)

            for condition in conditions:
                condition._readOnly = True

            return conditions

        # copy of the list only: the conditions are the ones of the scenario
        return self._scenarioConditions.copy()

    @scenarioConditions.setter
    def scenarioConditions(self, value):
        if self.readOnly == False:
            if self.check_conditions_conformity(value):
                self._scenarioConditions = value.copy()
                self.update_update_informations()
            else:
                raise TypeError("scenarioConditions must be list of conform conditions, all different")
        else:
            raise PermissionError("readOnly class")

    @property
    def scenarioIsRestarted(self):
        return self._scenarioIsRestarted

    @scenarioIsRestarted.setter
    def scenarioIsRestarted(self, value):
        if self.readOnly == False:
            if self.check_attribute_type_conformity(value, bool):
                self._scenarioIsRestarted = value
                self.update_update_informations()
            else:
                raise TypeError("scenarioIsRestarted must be bool")
        else:
            raise PermissionError("readOnly class")

    @property
    def scenarioActionsCount(self):
        return len(self._scenarioActions)

    @scenarioActionsCount.setter
    def scenarioActionsCount(self, value):
        raise PermissionError("readOnly attribute")

    @property
    def scenarioState(self):
        return self._scenarioState

    @scenarioState.setter
    def scenarioState(self, value):
        raise PermissionError("readOnly attribute")

    @property
    def scenarioExecutionsCount(self):
        return self._scenarioExecutionsCount

    @scenarioExecutionsCount.setter
    def scenarioExecutionsCount(self, value):
        raise PermissionError("readOnly attribute")

    @property
    def scenarioLastFailures(self):
        return copy.deepcopy(self._scenarioLastFailures)

    @scenarioLastFailures.setter
    def scenarioLastFailures(self, value):
        raise PermissionError("readOnly attribute")

    @property
    def scenarioIsRunning(self):
        return self._isRunning

    @scenarioIsRunning.setter
    def scenarioIsRunning(self, value):
        raise PermissionError("readOnly attribute, see run and stop")

    @property
    def scenarioLastExecutionDatetime(self):
        return self._scenarioLastExecutionDatetime

    @scenarioLastExecutionDatetime.setter
    def scenarioLastExecutionDatetime(self, value):
        raise PermissionError("readOnly attribute")

    @property
    def scenarioLastExecutionDatetimeIsoFormat(self):
        text = ""

        if self.scenarioLastExecutionDatetime is not None:
            text = self.scenarioLastExecutionDatetime.isoformat()

        return text

    @scenarioLastExecutionDatetimeIsoFormat.setter
    def scenarioLastExecutionDatetimeIsoFormat(self, value):
        raise PermissionError("readOnly attribute")

    @property
    def strScenarioLastExecutionDatetime(self):
        text = ""

        if self.scenarioLastExecutionDatetime is not None:
            text = self.get_str_datetime(self.scenarioLastExecutionDatetime)

        return text

    @strScenarioLastExecutionDatetime.setter
    def strScenarioLastExecutionDatetime(self, value):
        raise PermissionError("readOnly attribute")

    ###methods###
    """check methods"""
    def check_scenarioName_conformity(self):
        """
            method used for check the scenarioName attribute conformity

                return:
                    bool
        """
        scenarioNameIsConform = False

        if self.scenarioName == "" or self.check_name_conformity(self.scenarioName):
            scenarioNameIsConform = True

        return scenarioNameIsConform

    def check_scenarioActions_conformity(self):
        """
            method used for check the scenarioActions attribute conformity

                return:
                    bool
        """
        scenarioActionsIsConform = False

        if self.check_actions_conformity(self._scenarioActions):
            scenarioActionsIsConform = True

        return scenarioActionsIsConform

    def check_scenarioTriggers_conformity(self):
        """
            method used for check the scenarioTriggers attribute conformity

                return:
                    bool
        """
        scenarioTriggersIsConform = False

        if self.check_triggers_conformity(self._scenarioTriggers):
            scenarioTriggersIsConform = True

        return scenarioTriggersIsConform

    def check_scenarioConditions_conformity(self):
        """
            method used for check the scenarioConditions attribute conformity

                return:
                    bool
        """
        scenarioConditionsIsConform = False

        if self.check_conditions_conformity(self._scenarioConditions):
            scenarioConditionsIsConform = True

        return scenarioConditionsIsConform

    def check_scenarioIsRestarted_conformity(self):
        """
            method used for check the scenarioIsRestarted attribute conformity

                return:
                    bool
        """
        scenarioIsRestartedIsConform = False

        if self.check_attribute_type_conformity(self.scenarioIsRestarted, bool):
            scenarioIsRestartedIsConform = True

        return scenarioIsRestartedIsConform

    def check_execution_informations_conformity(self):
        """
            method used for check the conformity of the informations of the executions: state, count, failures and datetime

                return:
                    bool
        """
        informationsAreConform = False

        if self.scenarioState in SCENARIO_STATES:
            # python accepts True as the number 1: it is refused here
            if self.check_attribute_type_conformity(self.scenarioExecutionsCount, int) and self.check_attribute_type_conformity(self.scenarioExecutionsCount, bool) == False and self.scenarioExecutionsCount >= 0:
                if self.check_last_failures_conformity(self.scenarioLastFailures):
                    if self.scenarioLastExecutionDatetime is None or self.check_attribute_type_conformity(self.scenarioLastExecutionDatetime, datetime):
                        informationsAreConform = True

        return informationsAreConform

    def check_position_conformity(self, position: int, maximum: int):
        """
            method used for check if a value can be the position of an action: a number between 0 and the maximum

                return:
                    bool
        """
        positionIsConform = False

        if self.check_attribute_type_conformity(position, int) and self.check_attribute_type_conformity(position, bool) == False:
            positionIsConform = 0 <= position <= maximum

        return positionIsConform

    def check_attributes_conformity(self):
        """
            method used for check the conformity of all attributes of the class

                return:
                    bool
        """
        attributesAreConform = False

        if MainClass.check_attributes_conformity(self):
            if (self.check_scenarioName_conformity()
                    and self.check_scenarioActions_conformity()
                    and self.check_scenarioTriggers_conformity()
                    and self.check_scenarioConditions_conformity()
                    and self.check_scenarioIsRestarted_conformity()
                    and self.check_execution_informations_conformity()):
                attributesAreConform = True

        return attributesAreConform

    """actions methods"""
    def get_action(self, actionUuid: str):
        """
            method used for get an action from its uuid

                return:
                    ScenarioAction (None if the action is unknown)
        """
        foundAction = None

        for action in self.scenarioActions:
            if action.uuid == actionUuid:
                foundAction = action
                break

        return foundAction

    def add_action(self, action: ScenarioAction, position: int = None):
        """
            method used for add an action to the scenario
            (position: 0 for the first action, None for the end)

                return:
                    bool (False if the class is locked, if the action is not conform or already there, or if the position does not exist)
        """
        success = False

        if self.readOnly == False:
            if position is None:
                position = len(self._scenarioActions)

            if self.check_position_conformity(position, len(self._scenarioActions)):
                actions = self._scenarioActions.copy()
                actions.insert(position, action)

                if self.check_actions_conformity(actions):
                    self.scenarioActions = actions
                    success = True

        return success

    def remove_action(self, actionUuid: str):
        """
            method used for remove an action of the scenario

                return:
                    bool (False if the class is locked or if the action is unknown)
        """
        success = False

        if self.readOnly == False and self.get_action(actionUuid) is not None:
            self.scenarioActions = [action for action in self._scenarioActions if action.uuid != actionUuid]
            success = True

        return success

    def move_action(self, actionUuid: str, position: int):
        """
            method used for change the position of an action, 0 for the first one

                return:
                    bool (False if the class is locked, if the action is unknown or if the position does not exist)
        """
        success = False
        action = self.get_action(actionUuid)

        if self.readOnly == False and action is not None:
            if self.check_position_conformity(position, len(self._scenarioActions) - 1):
                actions = [otherAction for otherAction in self._scenarioActions if otherAction is not action]
                actions.insert(position, action)
                self.scenarioActions = actions
                success = True

        return success

    """triggers methods"""
    def get_trigger(self, triggerUuid: str):
        """
            method used for get a trigger from its uuid

                return:
                    ScenarioTrigger (None if the trigger is unknown)
        """
        foundTrigger = None

        for trigger in self.scenarioTriggers:
            if trigger.uuid == triggerUuid:
                foundTrigger = trigger
                break

        return foundTrigger

    def add_trigger(self, trigger: ScenarioTrigger):
        """
            method used for add a trigger to the scenario

                return:
                    bool (False if the class is locked, or if the trigger is not conform or already there)
        """
        success = False

        if self.readOnly == False:
            triggers = self._scenarioTriggers + [trigger]

            if self.check_triggers_conformity(triggers):
                self.scenarioTriggers = triggers
                success = True

        return success

    def remove_trigger(self, triggerUuid: str):
        """
            method used for remove a trigger of the scenario

                return:
                    bool (False if the class is locked or if the trigger is unknown)
        """
        success = False

        if self.readOnly == False and self.get_trigger(triggerUuid) is not None:
            self.scenarioTriggers = [trigger for trigger in self._scenarioTriggers if trigger.uuid != triggerUuid]
            success = True

        return success

    """conditions methods"""
    def get_condition(self, conditionUuid: str):
        """
            method used for get a condition from its uuid

                return:
                    ScenarioCondition (None if the condition is unknown)
        """
        foundCondition = None

        for condition in self.scenarioConditions:
            if condition.uuid == conditionUuid:
                foundCondition = condition
                break

        return foundCondition

    def add_condition(self, condition: ScenarioCondition):
        """
            method used for add a condition to the scenario

                return:
                    bool (False if the class is locked, or if the condition is not conform or already there)
        """
        success = False

        if self.readOnly == False:
            conditions = self._scenarioConditions + [condition]

            if self.check_conditions_conformity(conditions):
                self.scenarioConditions = conditions
                success = True

        return success

    def remove_condition(self, conditionUuid: str):
        """
            method used for remove a condition of the scenario

                return:
                    bool (False if the class is locked or if the condition is unknown)
        """
        success = False

        if self.readOnly == False and self.get_condition(conditionUuid) is not None:
            self.scenarioConditions = [condition for condition in self._scenarioConditions if condition.uuid != conditionUuid]
            success = True

        return success

    """execution methods"""
    def can_run(self):
        """
            method used for know if the scenario can be launched now

                return:
                    bool (False if it is locked, disabled, expired or already in progress in this program)
        """
        return self.readOnly == False and self.isActive and self.isExpired == False and self._isRunning == False

    def run(self, programManagers: dict = None, knownScenarios: list = None, stopEvent: threading.Event = None):
        """
            method used for do all the actions, one after the other, and wait for their end
                - programManagers: managers of the program, see add_program_manager of ScenarioManager (dict ({name: manager}, {}: there is none))
                - knownScenarios: scenarios which can be launched by a LaunchScenarioAction
                - stopEvent: only given by a LaunchScenarioAction, the two scenarios are then stopped together
            (the actions are the ones of the start: a change made during the execution is used the next time)

                return:
                    bool (True if everything has succeeded, False if the scenario was not launched, was stopped, or if an action has failed)
        """
        success = False

        if self.start_execution(knownScenarios, stopEvent):
            success = self.execute_actions(programManagers)

        return success

    def execute_actions(self, programManagers: dict = None):
        """
            method used by run, and by the thread of a ScenarioManager, for do all the actions of a started execution (see start_execution), then note its end

                return:
                    bool (True if everything has succeeded)
        """
        if programManagers is None:
            programManagers = {}

        success = False

        if self._isRunning:
            try:
                for action in self._scenarioActions.copy():
                    if self.is_stop_asked():
                        break

                    if action.isActive:
                        self.warn_manager("on_action_started", action)
                        actionStart = time.monotonic()
                        failures = self.run_action(action, programManagers)
                        actionDuration = time.monotonic() - actionStart

                        try:
                            self.on_action_ended(action, failures)
                        except Exception as error:
                            # an error in the on_action_ended of a mod never stops the scenario
                            pass

                        self.warn_manager("on_action_ended", action, failures, actionDuration)
            finally:
                self.end_execution()

            success = self.scenarioState == SCENARIO_SUCCEEDED

        return success

    def stop(self):
        """
            method used for stop the execution in progress: the wait ends now, and the next actions are not done
            (the orders already sent are not cancelled. A scenario launched by another one stops both)

                return:
                    bool (False if the scenario is not in progress)
        """
        success = False

        with self._scenarioLock:
            if self._isRunning:
                self._stopEvent.set()
                success = True

        return success

    def start_execution(self, knownScenarios: list = None, stopEvent: threading.Event = None):
        """
            method used by run for note the start of an execution
            (the lock: two threads can not launch the same scenario at the same time)

                return:
                    bool (False if the scenario can not be launched)
        """
        success = False

        with self._scenarioLock:
            if self.can_run():
                if knownScenarios is None:
                    knownScenarios = []

                if stopEvent is None:
                    stopEvent = threading.Event()

                self._isRunning = True
                self._executionStart = time.monotonic()
                self._stopEvent = stopEvent
                self._knownScenarios = knownScenarios
                self._scenarioState = SCENARIO_RUNNING
                self._scenarioExecutionsCount = self._scenarioExecutionsCount + 1
                self._scenarioLastFailures = []
                self._scenarioLastExecutionDatetime = TimeTool.get_current_utc_datetime()
                self.update_update_informations()
                success = True

        # after the lock: the program which receives the event can use the scenario
        if success:
            self.warn_manager("on_scenario_started")

        return success

    def run_action(self, action: ScenarioAction, programManagers: dict = None):
        """
            method used by run for do one action: its failures are added to scenarioLastFailures
            (an action which crashes, in a mod, is a failure: only the name of the error is kept, its message can contain a secret)

                return:
                    list(dict) ([] if the action has succeeded)
        """
        failures = []

        try:
            answer = action.execute(self, programManagers)

            if action.check_failures_conformity(answer) == False:
                answer = [action.create_failure(SCENARIO_FAILURE_ANSWER_NOT_CONFORM)]
        except Exception as error:
            answer = [action.create_failure(type(error).__name__)]

        for failure in answer:
            failures.append({"actionUuid": action.uuid, "actionName": action.scenarioActionName, **failure})

        self._scenarioLastFailures = self._scenarioLastFailures + failures

        return copy.deepcopy(failures)

    def end_execution(self):
        """
            method used by run for note the end of the execution, the new state depends on the stop and on the failures

                return:
                    bool (False if the scenario is not in progress)
        """
        success = False

        with self._scenarioLock:
            if self._isRunning:
                duration = self.get_execution_duration()

                if self.is_stop_asked():
                    self._scenarioState = SCENARIO_STOPPED
                elif self._scenarioLastFailures != []:
                    self._scenarioState = SCENARIO_FAILED
                else:
                    self._scenarioState = SCENARIO_SUCCEEDED

                # copies: the scenario can be launched again before the end of the events
                state = self._scenarioState
                failures = self.scenarioLastFailures

                self._isRunning = False
                self._knownScenarios = []
                self.update_update_informations()
                success = True

        # after the lock: the program which receives the event can use the scenario
        if success:
            self.warn_manager("on_scenario_ended", state, failures, duration)

        return success

    def get_execution_duration(self):
        """
            method used for get the duration of the execution in progress

                return:
                    float (in seconds, 0.0 if the scenario is not in progress)
        """
        duration = 0.0

        if self._isRunning:
            # monotonic: clock which never goes back, even if the hour of the computer is changed
            duration = time.monotonic() - self._executionStart

        return duration

    def on_action_ended(self, action: ScenarioAction, failures: list):
        """
            method called after each action: written again for follow the execution (progress on a screen, events...)
            (failures: [] if the action has succeeded)

                return:
                    None
        """
        pass

    """manager methods"""
    def set_scenario_manager(self, scenarioManager=None):
        """
            method used by a ScenarioManager for follow the executions of the scenario: it creates their events (None: nobody follows them anymore)

                return:
                    None
        """
        self._scenarioManager = scenarioManager

    def warn_manager(self, methodName: str, *values):
        """
            method used during an execution for call a method of the manager of the scenario, if it has one
            (an error of the manager never stops the scenario)

                return:
                    bool (True if the manager is warned)
        """
        success = False
        # copy: the manager can be removed by another thread
        scenarioManager = self._scenarioManager

        if scenarioManager is not None:
            try:
                getattr(scenarioManager, methodName)(self, *values)
                success = True
            except Exception as error:
                success = False

        return success

    """methods given to the actions"""
    def wait(self, duration: float):
        """
            method used by an action for wait, in seconds: the wait ends immediately if the scenario is stopped

                return:
                    bool (False if the scenario is stopped)
        """
        return self._stopEvent.wait(duration) == False

    def is_stop_asked(self):
        """
            method used by an action for know if the scenario must stop

                return:
                    bool
        """
        return self._stopEvent.is_set()

    def get_stop_event(self):
        """
            method used by an action for give the same stop to the scenario that it launches

                return:
                    threading.Event
        """
        return self._stopEvent

    def get_known_scenarios(self):
        """
            method used by an action for get the scenarios which can be launched, during an execution

                return:
                    list(Scenario)
        """
        return self._knownScenarios

    def get_known_scenario(self, scenarioUuid: str):
        """
            method used by an action for get a scenario which can be launched, from its uuid

                return:
                    Scenario (None if it is unknown)
        """
        foundScenario = None

        for scenario in self._knownScenarios:
            if scenario.uuid == scenarioUuid:
                foundScenario = scenario
                break

        return foundScenario

    """restore methods"""
    def restore_informations(self, data: dict):
        """
            method used for restore the saved informations of the class, called by __init_from_dict__ after the creation of the class

                return:
                    bool
        """
        # get: a scenario saved before the triggers and the conditions does not have them
        return (self.restore_actions(data["scenarioActions"])
                and self.restore_triggers(data.get("scenarioTriggers", []))
                and self.restore_conditions(data.get("scenarioConditions", []))
                and self.restore_execution_informations(data))

    def restore_actions(self, actionsData: list):
        """
            method used for build again the actions from their records (given by to_dict), an exception is raised if a record is bad
            (the class of a mod which is disabled is replaced by its mother, its informations are kept)

                return:
                    bool
        """
        # imported here: the tool imports all the classes of actions and the class Scenario
        from classes.tools.scenarioTools.scenarioTool import ScenarioTool

        if self.check_attribute_type_conformity(actionsData, list) == False:
            raise TypeError("scenarioActions must be list")

        # None: damaged record, the list is then refused
        actions = [ScenarioTool.build_action(actionData) for actionData in actionsData]

        if self.check_actions_conformity(actions) == False:
            raise TypeError("scenarioActions must be list of conform actions, all different")

        self._scenarioActions = actions
        self._actionsRecords = {actionData["uuid"]: actionData for actionData in actionsData}

        return True

    def restore_triggers(self, triggersData: list):
        """
            method used for build again the triggers from their records (given by to_dict), an exception is raised if a record is bad
            (the class of a mod which is disabled is replaced by its mother, its informations are kept)

                return:
                    bool
        """
        # imported here: the tool imports all the classes of triggers and the class Scenario
        from classes.tools.scenarioTools.scenarioTool import ScenarioTool

        if self.check_attribute_type_conformity(triggersData, list) == False:
            raise TypeError("scenarioTriggers must be list")

        # None: damaged record, the list is then refused
        triggers = [ScenarioTool.build_trigger(triggerData) for triggerData in triggersData]

        if self.check_triggers_conformity(triggers) == False:
            raise TypeError("scenarioTriggers must be list of conform triggers, all different")

        self._scenarioTriggers = triggers
        self._triggersRecords = {triggerData["uuid"]: triggerData for triggerData in triggersData}

        return True

    def restore_conditions(self, conditionsData: list):
        """
            method used for build again the conditions from their records (given by to_dict), an exception is raised if a record is bad
            (the class of a mod which is disabled is replaced by its mother, its informations are kept)

                return:
                    bool
        """
        # imported here: the tool imports all the classes of conditions and the class Scenario
        from classes.tools.scenarioTools.scenarioTool import ScenarioTool

        if self.check_attribute_type_conformity(conditionsData, list) == False:
            raise TypeError("scenarioConditions must be list")

        # None: damaged record, the list is then refused
        conditions = [ScenarioTool.build_condition(conditionData) for conditionData in conditionsData]

        if self.check_conditions_conformity(conditions) == False:
            raise TypeError("scenarioConditions must be list of conform conditions, all different")

        self._scenarioConditions = conditions
        self._conditionsRecords = {conditionData["uuid"]: conditionData for conditionData in conditionsData}

        return True

    def restore_execution_informations(self, data: dict):
        """
            method used for restore the informations of the executions from a dict: a loaded scenario still knows its last execution
            (a scenario saved during its execution stays "running" in the text, but it can be launched: nothing is in progress in this program)

                return:
                    bool (an exception is raised if a data is bad)
        """
        lastExecutionDatetime = None

        # "": there is no datetime
        if data["scenarioLastExecutionDatetimeIsoFormat"] != "":
            lastExecutionDatetime = self.get_utc_datetime_from_iso_format(data["scenarioLastExecutionDatetimeIsoFormat"])

        self._scenarioState = data["scenarioState"]
        self._scenarioExecutionsCount = data["scenarioExecutionsCount"]
        self._scenarioLastFailures = copy.deepcopy(data["scenarioLastFailures"])
        self._scenarioLastExecutionDatetime = lastExecutionDatetime

        if self.check_execution_informations_conformity() == False:
            raise TypeError("the informations of the executions are not conform")

        return True

    """update methods"""
    def update(self, updateData: dict):
        """
            method used for update the class from a dict: the keys are the names of the attributes, the unknown keys are ignored

                return:
                    bool
        """
        success = False

        if self.readOnly == False:
            if self.check_attribute_type_conformity(updateData, dict):
                for key in updateData.keys():
                    if key == "scenarioName":
                        self.scenarioName = updateData[key]
                        success = True

                    elif key == "scenarioActions":
                        self.scenarioActions = updateData[key]
                        success = True

                    elif key == "scenarioTriggers":
                        self.scenarioTriggers = updateData[key]
                        success = True

                    elif key == "scenarioConditions":
                        self.scenarioConditions = updateData[key]
                        success = True

                    elif key == "scenarioIsRestarted":
                        self.scenarioIsRestarted = updateData[key]
                        success = True

                    else:
                        pass

                # the mother updates its own attributes
                if MainClass.update(self, updateData):
                    success = True

        return success

    """trans type methods"""
    def to_dict(self, excludeChecksum: bool = False):
        """
            method used for trans type the class in dict, each action is written with the names of its classes

                return:
                    dict ({} if the class is not conform, or if an action can not be written: nothing is lost by a bad save)
        """
        # imported here: the tool imports all the classes of actions and the class Scenario
        from classes.tools.scenarioTools.scenarioTool import ScenarioTool

        superData = False
        data = {}

        if self.check_conformity():
            superData = MainClass.to_dict(self, excludeChecksum)

            actionsData = [ScenarioTool.get_action_record(action, self._actionsRecords.get(action.uuid)) for action in self._scenarioActions]
            triggersData = [ScenarioTool.get_trigger_record(trigger, self._triggersRecords.get(trigger.uuid)) for trigger in self._scenarioTriggers]
            conditionsData = [ScenarioTool.get_condition_record(condition, self._conditionsRecords.get(condition.uuid)) for condition in self._scenarioConditions]

            if self.check_attribute_type_conformity(superData, dict) and {} not in actionsData + triggersData + conditionsData:
                data = {
                    'scenarioName': self.scenarioName,
                    'scenarioActions': actionsData,
                    'scenarioTriggers': triggersData,
                    'scenarioConditions': conditionsData,
                    'scenarioIsRestarted': self.scenarioIsRestarted,
                    'scenarioState': self.scenarioState,
                    'scenarioExecutionsCount': self.scenarioExecutionsCount,
                    'scenarioLastFailures': self.scenarioLastFailures,
                    'scenarioLastExecutionDatetimeIsoFormat': self.scenarioLastExecutionDatetimeIsoFormat
                }

                # add the attributes of the mother
                data.update(superData)

        return data

    def from_dict(self, data: dict):
        """
            method used for set the class from dict, the class does not change if a data is bad

                return:
                    bool
        """
        success = False

        if self.check_attribute_type_conformity(data, dict):
            if self.readOnly == False and self._isRunning == False:
                # if a data is bad, the class takes back these values
                backup = self.__dict__.copy()

                try:
                    self.scenarioName = data['scenarioName']
                    self.scenarioIsRestarted = data.get('scenarioIsRestarted', False)

                    if MainClass.from_dict(self, data):
                        self.restore_actions(data['scenarioActions'])
                        self.restore_triggers(data.get('scenarioTriggers', []))
                        self.restore_conditions(data.get('scenarioConditions', []))
                        self.restore_execution_informations(data)
                        success = True

                except Exception as error:
                    success = False

                if not success:
                    self.__dict__.update(backup)

        return success

    """base methods"""
    def __str__(self):
        """
            method used for get the text of the class, only the names of the actions, of the triggers and of the conditions are written

                return:
                    str (NOT_CONFORM_TEXT if the class is not conform)
        """
        if self.check_conformity():
            return (f"{MainClass.__str__(self)}\
                scenarioName: {self.scenarioName}\n\
                scenarioActions: {[action.scenarioActionName for action in self._scenarioActions]}\n\
                scenarioTriggers: {[trigger.scenarioTriggerName for trigger in self._scenarioTriggers]}\n\
                scenarioConditions: {[condition.scenarioConditionName for condition in self._scenarioConditions]}\n\
                scenarioIsRestarted: {self.scenarioIsRestarted}\n\
                scenarioState: {self.scenarioState}\n\
                scenarioExecutionsCount: {self.scenarioExecutionsCount}\n\
                scenarioLastFailures: {self.scenarioLastFailures}\n\
                scenarioLastExecutionDatetimeIsoFormat: {self.scenarioLastExecutionDatetimeIsoFormat}\n")
        else:
            return NOT_CONFORM_TEXT