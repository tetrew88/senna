"""extra import"""
import threading
import time

"""core imports"""
from globalValues import USER_RIGHT_LAUNCH_SCENARIOS
from globalValues import USER_RIGHT_MANAGE_SCENARIOS
from globalValues import SCENARIO_STOPPED
from globalValues import SCENARIO_SUCCEEDED
from classes.scenarios.scenario import Scenario
from classes.scenarios.scenarioActions.scenarioAction import ScenarioAction
from classes.scenarios.scenarioConditions.scenarioCondition import ScenarioCondition
from classes.scenarios.scenarioTriggers.scenarioTrigger import ScenarioTrigger
from classes.storages.elementManager import *
from classes.storages.elementStorage import ElementStorage
from classes.tools.scenarioTools.scenarioTool import ScenarioTool

"""basic values"""
BASIC_DESCRIPTION = "instance of scenario manager"
BASIC_CLASS_DESCRIPTION = "class which manages the scenarios of a program (home automation, multimedia...): list, storage, executions"

class ScenarioManager(ElementManager):
    """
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

            heritage:
                MainClass
                ElementManager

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

                managerName: str
                logFilePath: str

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

                manager informations:
                    managerName: name of the manager, written in its log (str)
                    logFilePath: path of the log where the events are written, "" for write nothing (str)
                    managerIsOpen: allow to know if the manager received its storage, see open (bool) (readonly)

                scenarios informations:
                    scenariosCount: number of scenarios of the manager (int) (readonly)
                    runningScenariosCount: number of scenarios in progress (int) (readonly)
                    programManagers: managers of the program used by the actions, the triggers and the conditions, never saved, see add_program_manager (dict ({name: manager})) (readonly)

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
                    check_timeout_conformity: method used for check if a value can be the maximum duration of a wait (return: bool)
                    __init_from_dict__: method used for initialize the class from a dict, written in MainClass (return: ScenarioManager)
                    __init_from_json__: method used for initialize the class from json value, written in MainClass (return: ScenarioManager)
                    __init_from_bytes__: method used for initialize the class from bytes value, written in MainClass (return: ScenarioManager)

                opening methods:
                    open: method used for choose where the scenarios are kept, then read them (return: bool (False if the class is locked or if the storage is not ready))
                    load_scenarios: method used for read the scenarios of the storage, the ones of the manager are replaced (return: bool (False if they can not be read, or if a scenario is in progress))
                    add_program_manager: method used for give a manager of the program to the scenarios: devices, multimedia... (return: bool (False if the class is locked or if a value is not conform))
                    remove_program_manager: method used for take back a manager of the program (return: bool (False if the class is locked or if the name is unknown))

                get methods:
                    get_scenario: method used for get a scenario: it is the instance used by the manager (return: Scenario (None if the scenario is unknown))
                    get_scenarios: method used for get all the scenarios, in the order of the alphabet (return: list(Scenario))
                    get_scenarios_by_name: method used for get the scenarios which have a name, small and big letters are the same (return: list(Scenario) ([] if there is none))
                    get_running_scenarios: method used for get the scenarios in progress, in the order of the alphabet (return: list(Scenario))
                    get_failures_count: method used for get the number of executions which have failed one after the other (return: int (0: the last one has succeeded))

                scenarios methods:
                    add_scenario: method used for add a scenario and save it: the manager uses this instance (return: bool (False if the scenario is locked or not conform, if it is already known, or if it can not be saved))
                    remove_scenario: method used for remove a scenario, from the storage too (return: bool (False if the scenario is unknown or in progress, or if the storage can not be written))
                    update_scenario: method used for change the informations of a scenario and save them (return: bool (False if the scenario is unknown or in progress, if a value is bad, or if it can not be saved))
                    save_scenario: method used for save a scenario with the result of its last execution (return: bool)
                    save_scenarios: method used for save all the scenarios, for example before the end of the program (return: bool (False if at least one scenario is not saved))

                actions methods:
                    add_action: method used for add an action to a scenario and save it (return: bool)
                    remove_action: method used for remove an action of a scenario and save it (return: bool)
                    move_action: method used for change the position of an action and save the scenario (return: bool)
                    update_action: method used for change the informations of an action and save the scenario (return: bool)

                triggers methods:
                    add_trigger: method used for add a trigger to a scenario and save it (return: bool)
                    remove_trigger: method used for remove a trigger of a scenario and save it (return: bool)
                    update_trigger: method used for change the informations of a trigger and save the scenario (return: bool)

                conditions methods:
                    add_condition: method used for add a condition to a scenario and save it (return: bool)
                    remove_condition: method used for remove a condition of a scenario and save it (return: bool)
                    update_condition: method used for change the informations of a condition and save the scenario (return: bool)

                events methods:
                    treat_event: method used for give an event to the triggers of all the scenarios (return: int (number of launched scenarios))
                    get_fired_trigger: method used by treat_event for get the trigger of a scenario which accepts an event (return: ScenarioTrigger (None if there is none))
                    check_conditions: method used by treat_event for know if all the conditions of a scenario are fulfilled (return: bool)

                rights methods:
                    get_actions_rights: method used for get the rights needed by actions, with the ones of the scenarios that they launch (return: list(str))
                    get_launch_rights: method used for get the rights that a user needs for launch a scenario by hand (return: list(str) ([] if the scenario is unknown: nobody can launch it))
                    get_writing_rights: method used for get the rights that a user needs for write actions in a scenario (return: list(str))

                execution methods:
                    run_scenario: method used for launch a scenario in its own thread: it does not wait for its end (return: bool (False if the scenario is unknown or can not be launched))
                    restart_scenario: method used for launch a scenario from its first action, even if it is in progress (return: bool (False if the scenario is unknown or can not be launched))
                    stop_scenario: method used for stop a scenario in progress (return: bool (False if the scenario is unknown or not in progress))
                    stop_scenarios: method used for stop all the scenarios in progress (return: int (number of stopped scenarios))
                    wait_scenario: method used for wait for the end of a scenario (return: bool (False if it is unknown or still in progress))
                    wait_scenarios: method used for wait for the end of all the scenarios (return: bool (False if at least one is still in progress))

                methods called by the scenarios during their execution:
                    on_scenario_started: method called at the start of an execution: it creates its event (return: None)
                    on_action_started: method called before each action: it creates its event (return: None)
                    on_action_ended: method called after each action: it creates its event (return: None)
                    on_scenario_ended: method called at the end of an execution: it creates its event (return: None)

                search methods:
                    search_scenario: method used by the methods which use a scenario: a scenario not found is an event (return: Scenario (None if the manager is locked or if the scenario is unknown))
                    get_launch_refusal: method used by run_scenario for explain why a scenario can not be launched (return: str)

                storage methods:
                    apply_change: method used for do a change of a scenario then save it: the scenario does not change if something is refused (return: str (reason of the refusal, "" if the change is done))
                    save_record: method used for write a scenario in the storage, without event (return: bool)

                event methods:
                    get_event_classes: method used for get the classes of the events and of the errors created by the manager (return: dict ({operation: class}))
                    get_event_text: method used for get the text of an event written in the log, with the name of the scenario and of its part (return: str)
                    emit_scenario_event: method used for create an event about a scenario and emit it: it is written in the log and given to on_event (return: bool (False if on_event failed))
                    emit_part_event: method used for create an event about an action, a trigger or a condition of a scenario and emit it (return: bool (False if on_event failed))
                    get_changes: method used for get the old and the new values of the changed informations, without the private ones (return: dict)

                base methods:
                    __str__: method used for get the text of the class (return: str (NOT_CONFORM_TEXT if the class is not conform))
    """

    def __init__(self, managerName: str = "", logFilePath: str = "", id: int = 0, readOnly: bool = True, classType: str = "ScenarioManager", description: str = BASIC_DESCRIPTION, extraData: dict = None, classId: int = 0, classLevel: int = 0, classCode: int = 0, className: str = "ScenarioManager", isActive: bool = True, instanceVersion: int = 1, classDescription: str = BASIC_CLASS_DESCRIPTION, tags: list = None, sourceName: str = BASIC_SOURCE_NAME, timeToLive: int = 0, priority: int = 0):
        try:
            ElementManager.__init__(self,
                                           managerName=managerName,
                                           logFilePath=logFilePath,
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

            # scenarios of the manager: {uuid of the scenario: Scenario}. They are saved by the storage, never with the manager
            self._scenarios = {}

            # last record of each scenario: the informations of a disabled mod stay in it, see get_scenario_record of ScenarioTool
            self._scenarioRecords = {}

            # last thread of each scenario launched by run_scenario: {uuid of the scenario: Thread}
            self._scenarioThreads = {}

            # scenarios to start again as soon as they are stopped: {uuid of the scenario: True}, see restart_scenario
            self._restartsAsked = {}

            # executions which have failed one after the other: {uuid of the scenario: number}
            self._failuresCounts = {}

            # manager which receives the orders: never saved
            self._programManagers = {}

        except Exception as error:
            raise error

    ###static methods###
    @staticmethod
    def check_timeout_conformity(timeout):
        """
            method used for check if a value can be the maximum duration of a wait: None (no limit), or a number of seconds, 0 is accepted
            (True and False are refused: python takes them for 1 and 0)

                return:
                    bool
        """
        timeoutIsConform = False

        if timeout is None:
            timeoutIsConform = True
        elif MainClass.check_attribute_type_conformity(timeout, (int, float)) and MainClass.check_attribute_type_conformity(timeout, bool) == False:
            # TIMEOUT_MAX: longest duration that a thread can wait
            if 0 <= timeout <= threading.TIMEOUT_MAX:
                timeoutIsConform = True

        return timeoutIsConform

    ###Properties###
    @property
    def scenariosCount(self):
        return len(self._scenarios)

    @scenariosCount.setter
    def scenariosCount(self, value):
        raise PermissionError("readOnly attribute")

    @property
    def runningScenariosCount(self):
        return len(self.get_running_scenarios())

    @runningScenariosCount.setter
    def runningScenariosCount(self, value):
        raise PermissionError("readOnly attribute")

    @property
    def programManagers(self):
        # copy: a scenario in progress keeps its managers, even if they change
        return self._programManagers.copy()

    @programManagers.setter
    def programManagers(self, value):
        raise PermissionError("readOnly attribute, see add_program_manager")

    ###methods###
    """opening methods"""
    def open(self, storage: ElementStorage):
        """
            method used for choose where the scenarios are kept, then read them

                return:
                    bool (False if the class is locked or if the storage is not ready)
        """
        success = False

        with self._managerLock:
            if ElementManager.open(self, storage):
                success = self.load_scenarios()

        return success

    def load_scenarios(self):
        """
            method used for read the scenarios of the storage, the ones of the manager are replaced
                - a damaged scenario is signaled and not loaded, it stays in the storage
                - nothing is launched

                return:
                    bool (False if the scenarios can not be read, or if one is in progress: the ones of the manager do not change)
        """
        success = False

        with self._managerLock:
            if self.readOnly == False and self.managerIsOpen:
                records = self._elementStorage.read_elements()

                if self.get_running_scenarios() != []:
                    self.emit_scenario_event("failedLoad", None, "scenario in progress")

                elif records is not None:
                    success = True

                    # the replaced scenarios are not followed anymore
                    for scenario in self.get_scenarios():
                        scenario.set_scenario_manager(None)

                    self._scenarios = {}
                    self._scenarioRecords = {}
                    self._scenarioThreads = {}
                    self._failuresCounts = {}

                    for record in records:
                        scenario = ScenarioTool.build_scenario(record)

                        if scenario is not None:
                            self._scenarios[scenario.uuid] = scenario
                            self._scenarioRecords[scenario.uuid] = record
                            scenario.set_scenario_manager(self)
                        else:
                            self.emit_scenario_event("failedLoad", None, "damaged record")
                else:
                    self.emit_scenario_event("failedLoad", None, "storage not read")

        return success

    def add_program_manager(self, managerName: str, programManager: MainClass):
        """
            method used for give a manager of the program to the actions, to the triggers and to the conditions of the scenarios
            (the same name replaces the previous manager, a scenario in progress keeps the previous one)

                example:
                    manager.add_program_manager(HOME_AUTOMATION_DEVICE_MANAGER, deviceManager)

                return:
                    bool (False if the class is locked, if the name is empty or if the value is not a class of the core)
        """
        success = False

        if self.readOnly == False and self.check_attribute_type_conformity(managerName, str) and managerName != "":
            if self.check_attribute_type_conformity(programManager, MainClass):
                # new dict: the scenarios launched by the other threads never read a dict which changes
                self._programManagers = {**self._programManagers, managerName: programManager}
                success = True

        return success

    def remove_program_manager(self, managerName: str):
        """
            method used for take back a manager of the program: the actions which need it fail and say it

                return:
                    bool (False if the class is locked or if the name is unknown)
        """
        success = False

        if self.readOnly == False and managerName in self._programManagers:
            self._programManagers = {name: programManager for name, programManager in self._programManagers.items() if name != managerName}
            success = True

        return success

    """get methods"""
    def get_scenario(self, scenarioUuid: str):
        """
            method used for get a scenario: it is the instance used by the manager, it shows its state as soon as it changes
            (use the methods of the manager for change it: they create the events and save it)

                return:
                    Scenario (None if the scenario is unknown)
        """
        scenario = None

        if self.check_attribute_type_conformity(scenarioUuid, str):
            scenario = self._scenarios.get(scenarioUuid)

        return scenario

    def get_scenarios(self):
        """
            method used for get all the scenarios, in the order of the alphabet

                return:
                    list(Scenario)
        """
        # copy: another thread can add a scenario at the same time
        return ScenarioTool.sort_scenarios(list(self._scenarios.copy().values()))

    def get_scenarios_by_name(self, scenarioName: str):
        """
            method used for get the scenarios which have a name: small and big letters are the same, and two scenarios can have the same name

                return:
                    list(Scenario) ([] if there is none)
        """
        scenarios = []

        if self.check_attribute_type_conformity(scenarioName, str):
            scenarios = [scenario for scenario in self.get_scenarios() if scenario.scenarioName.casefold() == scenarioName.casefold()]

        return scenarios

    def get_running_scenarios(self):
        """
            method used for get the scenarios in progress, in the order of the alphabet

                return:
                    list(Scenario)
        """
        return [scenario for scenario in self.get_scenarios() if scenario.scenarioIsRunning]

    def get_failures_count(self, scenarioUuid: str):
        """
            method used for get the number of executions which have failed one after the other, since the start of the program

                return:
                    int (0: the last one has succeeded, or the scenario is unknown)
        """
        return self._failuresCounts.get(scenarioUuid, 0)

    """scenarios methods"""
    def add_scenario(self, scenario: Scenario):
        """
            method used for add a scenario and save it: the manager uses this instance

                return:
                    bool (False if the scenario is locked or not conform, if it is already known, or if it can not be saved)
        """
        success = False

        with self._managerLock:
            if self.readOnly == False:
                if self.check_attribute_type_conformity(scenario, Scenario) == False or scenario.check_conformity() == False:
                    self.emit_scenario_event("failedRegister", None, "scenario not conform")
                elif scenario.readOnly:
                    self.emit_scenario_event("failedRegister", scenario, "scenario locked")
                elif scenario.uuid in self._scenarios:
                    self.emit_scenario_event("alreadyExists", scenario)
                elif self.save_record(scenario) == False:
                    self.emit_scenario_event("failedRegister", scenario, "scenario not saved")
                else:
                    self._scenarios[scenario.uuid] = scenario
                    scenario.set_scenario_manager(self)
                    success = True
                    self.emit_scenario_event("registered", scenario)

        return success

    def remove_scenario(self, scenarioUuid: str):
        """
            method used for remove a scenario, from the storage too
            (the scenarios which launch it stay: this action will fail, see get_launched_scenarios_ids of ScenarioTool)

                return:
                    bool (False if the scenario is unknown or in progress, or if the storage can not be written)
        """
        success = False

        with self._managerLock:
            scenario = self.search_scenario(scenarioUuid)

            if scenario is not None:
                if scenario.scenarioIsRunning:
                    self.emit_scenario_event("failedUnregister", scenario, "scenario in progress")
                elif self.managerIsOpen and self._elementStorage.remove_element(scenarioUuid):
                    del self._scenarios[scenarioUuid]
                    self._scenarioRecords.pop(scenarioUuid, None)
                    self._scenarioThreads.pop(scenarioUuid, None)
                    self._failuresCounts.pop(scenarioUuid, None)
                    scenario.set_scenario_manager(None)
                    success = True
                    self.emit_scenario_event("unregistered", scenario)
                else:
                    self.emit_scenario_event("failedUnregister", scenario, "storage not written")

        return success

    def update_scenario(self, scenarioUuid: str, updateData: dict):
        """
            method used for change the informations of a scenario and save them, the scenario does not change if a value is bad

                example:
                    manager.update_scenario(goodNight.uuid, {"scenarioName": "good night", "isActive": False})

                return:
                    bool (False if the scenario is unknown or in progress, if a value is bad, or if the scenario can not be saved)
        """
        success = False

        with self._managerLock:
            scenario = self.search_scenario(scenarioUuid)

            if scenario is not None:
                oldAttributes = scenario.__dict__.copy()
                failure = self.apply_change(scenario, scenario.update, updateData)

                if failure == "":
                    success = True
                    self.emit_scenario_event("updated", scenario, extraData=self.get_changes(scenario, oldAttributes, updateData))
                else:
                    self.emit_scenario_event("failedUpdate", scenario, failure)

        return success

    def save_scenario(self, scenarioUuid: str):
        """
            method used for save a scenario with the result of its last execution
            (it is not saved after each execution: the memory card of a Raspberry Pi would be used too quickly)

                return:
                    bool
        """
        success = False

        with self._managerLock:
            scenario = self.search_scenario(scenarioUuid)

            if scenario is not None:
                success = self.save_record(scenario)

                if success:
                    self.emit_scenario_event("saved", scenario)
                else:
                    self.emit_scenario_event("failedSave", scenario)

        return success

    def save_scenarios(self):
        """
            method used for save all the scenarios with the result of their last execution, for example before the end of the program

                return:
                    bool (False if at least one scenario is not saved)
        """
        return all([self.save_scenario(scenario.uuid) for scenario in self.get_scenarios()])

    """actions methods"""
    def add_action(self, scenarioUuid: str, action: ScenarioAction, position: int = None):
        """
            method used for add an action to a scenario and save it
            (position: 0 for the first action, None for the end)

                return:
                    bool (False if the scenario is unknown or in progress, if the action or the position is not accepted, or if the scenario can not be saved)
        """
        success = False

        with self._managerLock:
            scenario = self.search_scenario(scenarioUuid)

            if scenario is not None:
                failure = self.apply_change(scenario, scenario.add_action, action, position)

                if failure == "":
                    success = True
                    self.emit_scenario_event("actionAdded", scenario, scenarioActionName=action.scenarioActionName)
                else:
                    self.emit_scenario_event("failedAddAction", scenario, failure)

        return success

    def remove_action(self, scenarioUuid: str, actionUuid: str):
        """
            method used for remove an action of a scenario and save it

                return:
                    bool (False if the scenario or the action is unknown, if the scenario is in progress, or if it can not be saved)
        """
        success = False

        with self._managerLock:
            scenario = self.search_scenario(scenarioUuid)

            if scenario is not None:
                action = scenario.get_action(actionUuid)

                if action is None:
                    self.emit_part_event("actionNotFound", scenario)
                else:
                    failure = self.apply_change(scenario, scenario.remove_action, actionUuid)

                    if failure == "":
                        success = True
                        self.emit_scenario_event("actionRemoved", scenario, scenarioActionName=action.scenarioActionName)
                    else:
                        self.emit_scenario_event("failedRemoveAction", scenario, failure)

        return success

    def move_action(self, scenarioUuid: str, actionUuid: str, position: int):
        """
            method used for change the position of an action, 0 for the first one, and save the scenario

                return:
                    bool (False if the scenario or the action is unknown, if the scenario is in progress, if the position does not exist, or if the scenario can not be saved)
        """
        success = False

        with self._managerLock:
            scenario = self.search_scenario(scenarioUuid)

            if scenario is not None:
                action = scenario.get_action(actionUuid)

                if action is None:
                    self.emit_part_event("actionNotFound", scenario)
                else:
                    failure = self.apply_change(scenario, scenario.move_action, actionUuid, position)

                    if failure == "":
                        success = True
                        self.emit_scenario_event("updated", scenario, "action moved", extraData={"scenarioActionName": action.scenarioActionName, "scenarioActionPosition": position})
                    else:
                        self.emit_scenario_event("failedUpdate", scenario, failure)

        return success

    def update_action(self, scenarioUuid: str, actionUuid: str, updateData: dict):
        """
            method used for change the informations of an action and save its scenario, the action does not change if a value is bad

                example:
                    manager.update_action(goodNight.uuid, wait.uuid, {"waitScenarioActionDuration": 60.0})

                return:
                    bool (False if the scenario or the action is unknown, if the scenario is in progress, if a value is bad, or if the scenario can not be saved)
        """
        success = False

        with self._managerLock:
            scenario = self.search_scenario(scenarioUuid)

            if scenario is not None:
                action = scenario.get_action(actionUuid)

                if action is None:
                    self.emit_part_event("actionNotFound", scenario)
                else:
                    oldAttributes = action.__dict__.copy()
                    failure = self.apply_change(scenario, action.update, updateData)

                    if failure == "":
                        success = True
                        self.emit_part_event("actionUpdated", scenario, action, extraData=self.get_changes(action, oldAttributes, updateData))
                    else:
                        self.emit_part_event("failedUpdateAction", scenario, action, failure)

        return success

    """triggers methods"""
    def add_trigger(self, scenarioUuid: str, trigger: ScenarioTrigger):
        """
            method used for add a trigger to a scenario and save it

                return:
                    bool (False if the scenario is unknown or in progress, if the trigger is not accepted, or if the scenario can not be saved)
        """
        success = False

        with self._managerLock:
            scenario = self.search_scenario(scenarioUuid)

            if scenario is not None:
                failure = self.apply_change(scenario, scenario.add_trigger, trigger)

                if failure == "":
                    success = True
                    self.emit_scenario_event("triggerAdded", scenario, scenarioTriggerName=trigger.scenarioTriggerName)
                else:
                    self.emit_scenario_event("failedAddTrigger", scenario, failure)

        return success

    def remove_trigger(self, scenarioUuid: str, triggerUuid: str):
        """
            method used for remove a trigger of a scenario and save it

                return:
                    bool (False if the scenario or the trigger is unknown, if the scenario is in progress, or if it can not be saved)
        """
        success = False

        with self._managerLock:
            scenario = self.search_scenario(scenarioUuid)

            if scenario is not None:
                trigger = scenario.get_trigger(triggerUuid)

                if trigger is None:
                    self.emit_part_event("triggerNotFound", scenario)
                else:
                    failure = self.apply_change(scenario, scenario.remove_trigger, triggerUuid)

                    if failure == "":
                        success = True
                        self.emit_scenario_event("triggerRemoved", scenario, scenarioTriggerName=trigger.scenarioTriggerName)
                    else:
                        self.emit_scenario_event("failedRemoveTrigger", scenario, failure)

        return success

    def update_trigger(self, scenarioUuid: str, triggerUuid: str, updateData: dict):
        """
            method used for change the informations of a trigger and save its scenario, the trigger does not change if a value is bad

                example:
                    manager.update_trigger(corridor.uuid, motion.uuid, {"deviceScenarioTriggerTargetId": otherSensor.uuid})

                return:
                    bool (False if the scenario or the trigger is unknown, if the scenario is in progress, if a value is bad, or if the scenario can not be saved)
        """
        success = False

        with self._managerLock:
            scenario = self.search_scenario(scenarioUuid)

            if scenario is not None:
                trigger = scenario.get_trigger(triggerUuid)

                if trigger is None:
                    self.emit_part_event("triggerNotFound", scenario)
                else:
                    oldAttributes = trigger.__dict__.copy()
                    failure = self.apply_change(scenario, trigger.update, updateData)

                    if failure == "":
                        success = True
                        self.emit_part_event("triggerUpdated", scenario, trigger, extraData=self.get_changes(trigger, oldAttributes, updateData))
                    else:
                        self.emit_part_event("failedUpdateTrigger", scenario, trigger, failure)

        return success

    """conditions methods"""
    def add_condition(self, scenarioUuid: str, condition: ScenarioCondition):
        """
            method used for add a condition to a scenario and save it

                return:
                    bool (False if the scenario is unknown or in progress, if the condition is not accepted, or if the scenario can not be saved)
        """
        success = False

        with self._managerLock:
            scenario = self.search_scenario(scenarioUuid)

            if scenario is not None:
                failure = self.apply_change(scenario, scenario.add_condition, condition)

                if failure == "":
                    success = True
                    self.emit_scenario_event("conditionAdded", scenario, scenarioConditionName=condition.scenarioConditionName)
                else:
                    self.emit_scenario_event("failedAddCondition", scenario, failure)

        return success

    def remove_condition(self, scenarioUuid: str, conditionUuid: str):
        """
            method used for remove a condition of a scenario and save it

                return:
                    bool (False if the scenario or the condition is unknown, if the scenario is in progress, or if it can not be saved)
        """
        success = False

        with self._managerLock:
            scenario = self.search_scenario(scenarioUuid)

            if scenario is not None:
                condition = scenario.get_condition(conditionUuid)

                if condition is None:
                    self.emit_part_event("conditionNotFound", scenario)
                else:
                    failure = self.apply_change(scenario, scenario.remove_condition, conditionUuid)

                    if failure == "":
                        success = True
                        self.emit_scenario_event("conditionRemoved", scenario, scenarioConditionName=condition.scenarioConditionName)
                    else:
                        self.emit_scenario_event("failedRemoveCondition", scenario, failure)

        return success

    def update_condition(self, scenarioUuid: str, conditionUuid: str, updateData: dict):
        """
            method used for change the informations of a condition and save its scenario, the condition does not change if a value is bad

                example:
                    manager.update_condition(corridor.uuid, night.uuid, {"timeScenarioConditionStartHour": "21:30"})

                return:
                    bool (False if the scenario or the condition is unknown, if the scenario is in progress, if a value is bad, or if the scenario can not be saved)
        """
        success = False

        with self._managerLock:
            scenario = self.search_scenario(scenarioUuid)

            if scenario is not None:
                condition = scenario.get_condition(conditionUuid)

                if condition is None:
                    self.emit_part_event("conditionNotFound", scenario)
                else:
                    oldAttributes = condition.__dict__.copy()
                    failure = self.apply_change(scenario, condition.update, updateData)

                    if failure == "":
                        success = True
                        self.emit_part_event("conditionUpdated", scenario, condition, extraData=self.get_changes(condition, oldAttributes, updateData))
                    else:
                        self.emit_part_event("failedUpdateCondition", scenario, condition, failure)

        return success

    """events methods"""
    def treat_event(self, event: Event):
        """
            method used for give an event to the triggers of all the scenarios: the program calls it in the on_event of its other managers
            (it does not wait for the end of the scenarios, and never uses the lock of the manager: see run_scenario)

                example:
                    class MyDeviceManager(HomeAutomationDeviceManager):
                        def on_event(self, event):
                            scenarioManager.treat_event(event)

                return:
                    int (number of launched scenarios)
        """
        launchedCount = 0

        if self.readOnly == False and self.check_attribute_type_conformity(event, Event):
            for scenario in self.get_scenarios():
                trigger = None

                # a scenario in progress ignores its triggers, except if they start it again
                if scenario.readOnly == False and scenario.isActive and scenario.isExpired == False:
                    if scenario.scenarioIsRunning == False or scenario.scenarioIsRestarted:
                        trigger = self.get_fired_trigger(scenario, event)

                if trigger is not None and self.check_conditions(scenario):
                    self.emit_part_event("triggerFired", scenario, trigger, event.event)

                    # two events at the same time: only a scenario which accepts it is started again
                    if scenario.scenarioIsRestarted:
                        isLaunched = self.restart_scenario(scenario.uuid)
                    else:
                        isLaunched = self.run_scenario(scenario.uuid)

                    if isLaunched:
                        launchedCount = launchedCount + 1

        return launchedCount

    def get_fired_trigger(self, scenario: Scenario, event: Event):
        """
            method used by treat_event for get the first trigger of a scenario which accepts an event
            (a trigger which crashes, in a mod, is an event: the other ones are still read)

                return:
                    ScenarioTrigger (None if there is none)
        """
        firedTrigger = None

        for trigger in scenario.scenarioTriggers:
            if trigger.isActive and firedTrigger is None:
                try:
                    if trigger.is_triggered(event, self.programManagers):
                        firedTrigger = trigger
                except Exception as error:
                    # the text of the error can contain a secret: only its name is given
                    self.emit_part_event("failedCheckTrigger", scenario, trigger, type(error).__name__)

        return firedTrigger

    def check_conditions(self, scenario: Scenario):
        """
            method used by treat_event for know if all the conditions of a scenario are fulfilled now
            (a condition which crashes, in a mod, refuses the launch)

                return:
                    bool (True if there is no condition)
        """
        conditionsAreFulfilled = True

        for condition in scenario.scenarioConditions:
            if condition.isActive and conditionsAreFulfilled:
                try:
                    if condition.is_fulfilled(scenario, self.programManagers) == False:
                        conditionsAreFulfilled = False
                        self.emit_part_event("conditionNotFulfilled", scenario, condition)
                except Exception as error:
                    # the text of the error can contain a secret: only its name is given
                    conditionsAreFulfilled = False
                    self.emit_part_event("failedCheckCondition", scenario, condition, type(error).__name__)

        return conditionsAreFulfilled

    """rights methods"""
    def get_actions_rights(self, actions: list):
        """
            method used for get the rights needed by actions, with the ones of the scenarios that they launch

                return:
                    list(str) (each right only one time)
        """
        rights = []
        waitingActions = list(actions)
        knownScenariosIds = []

        while waitingActions != []:
            action = waitingActions.pop(0)
            rights += action.get_needed_rights(self.programManagers)

            for scenarioId in action.get_launched_scenarios_ids():
                scenario = self.get_scenario(scenarioId)

                # two scenarios which launch each other: each one is read only one time
                if scenario is not None and scenarioId not in knownScenariosIds:
                    knownScenariosIds.append(scenarioId)
                    waitingActions += scenario.scenarioActions

        return list(dict.fromkeys(rights))

    def get_launch_rights(self, scenarioUuid: str):
        """
            method used for get the rights that a user needs for launch a scenario by hand: a guest can not open the garage with a scenario
            (the manager does not know the users: the program checks the rights. A trigger launches the scenario without them)

                example:
                    rights.execute(session, manager.get_launch_rights(scenarioUuid), manager.run_scenario, scenarioUuid)

                return:
                    list(str) ([] if the scenario is unknown: check_rights refuses it)
        """
        rights = []
        scenario = self.get_scenario(scenarioUuid)

        if scenario is not None:
            rights = [USER_RIGHT_LAUNCH_SCENARIOS] + self.get_actions_rights(scenario.scenarioActions)

        return rights

    def get_writing_rights(self, actions: list):
        """
            method used for get the rights that a user needs for write actions in a scenario: nobody can write what he is not allowed to do

                example:
                    rights.execute(session, manager.get_writing_rights([action]), manager.add_action, scenarioUuid, action)

                return:
                    list(str)
        """
        return [USER_RIGHT_MANAGE_SCENARIOS] + self.get_actions_rights(actions)

    """execution methods"""
    def run_scenario(self, scenarioUuid: str):
        """
            method used for launch a scenario in its own thread: it does not wait for its end, see on_event and wait_scenario
            (the lock of the manager is never used here: a scenario can be launched by the event of another manager without block the two managers)

                return:
                    bool (False if the scenario is unknown or can not be launched: locked, disabled, expired or already in progress)
        """
        success = False
        scenario = self.search_scenario(scenarioUuid)

        if scenario is not None:
            failure = self.get_launch_refusal(scenario)

            # start_execution accepts only one of the threads which launch the same scenario
            if failure == "" and scenario.start_execution(self.get_scenarios()) == False:
                failure = "scenario in progress"

            elif failure == "":
                try:
                    # daemon: the program can end without waiting for the scenario
                    scenarioThread = threading.Thread(target=scenario.execute_actions, args=(self.programManagers,), daemon=True)
                    scenarioThread.start()
                    # after the start: a thread which is not started can not be waited
                    self._scenarioThreads[scenarioUuid] = scenarioThread
                    success = True
                except Exception as error:
                    # the computer refuses a new thread: the execution is ended here
                    failure = type(error).__name__
                    scenario.stop()
                    scenario.end_execution()

            if failure != "":
                self.emit_scenario_event("failedStart", scenario, failure)

        return success

    def restart_scenario(self, scenarioUuid: str):
        """
            method used for launch a scenario from its first action: if it is in progress it is stopped before, and started again as soon as it is stopped
            (example: a new motion in the corridor, the wait before the light is turned off starts again)

                return:
                    bool (False if the scenario is unknown or can not be launched)
        """
        success = False
        scenario = self.search_scenario(scenarioUuid)

        if scenario is not None:
            # written before the stop: on_scenario_ended reads it in the thread of the scenario
            self._restartsAsked[scenarioUuid] = True

            if scenario.stop():
                success = True

            # not in progress. pop: only one of the two threads launches it, if it has just ended
            elif self._restartsAsked.pop(scenarioUuid, False):
                success = self.run_scenario(scenarioUuid)
            else:
                success = True

        return success

    def stop_scenario(self, scenarioUuid: str):
        """
            method used for stop a scenario in progress: its wait ends now, its next actions are not done (the orders already sent are not cancelled)
            (it does not wait for its end: the event ScenarioStopped is sent when it is really stopped, see wait_scenario)

                return:
                    bool (False if the scenario is unknown or not in progress)
        """
        success = False
        scenario = self.search_scenario(scenarioUuid)

        if scenario is not None:
            # the user stops it: it must not start again
            self._restartsAsked.pop(scenarioUuid, None)
            success = scenario.stop()

        return success

    def stop_scenarios(self):
        """
            method used for stop all the scenarios in progress, for example before the end of the program

                return:
                    int (number of stopped scenarios)
        """
        return len([scenario for scenario in self.get_running_scenarios() if self.stop_scenario(scenario.uuid)])

    def wait_scenario(self, scenarioUuid: str, timeout: float = None):
        """
            method used for wait for the end of a scenario launched by run_scenario, and of its events
            (timeout: maximum duration in seconds, None for wait without limit)

                return:
                    bool (False if the scenario is unknown or still in progress)
        """
        success = False
        scenario = self.get_scenario(scenarioUuid)

        if scenario is not None and self.check_timeout_conformity(timeout):
            limit = None
            waitedThread = None
            scenarioThread = self._scenarioThreads.get(scenarioUuid)

            # monotonic: clock which never goes back, even if the hour of the computer is changed
            if timeout is not None:
                limit = time.monotonic() + timeout

            # a scenario which starts again has a new thread: it is waited too
            # (called by an event of the scenario: it can not wait for its own end)
            while scenarioThread is not None and scenarioThread is not waitedThread and scenarioThread is not threading.current_thread():
                remainingDuration = None

                if limit is not None:
                    remainingDuration = max(0.0, limit - time.monotonic())

                scenarioThread.join(remainingDuration)
                waitedThread = scenarioThread
                scenarioThread = self._scenarioThreads.get(scenarioUuid)

            success = scenario.scenarioIsRunning == False

        return success

    def wait_scenarios(self, timeout: float = None):
        """
            method used for wait for the end of all the scenarios launched by run_scenario
            (timeout: maximum duration in seconds for all the scenarios, None for wait without limit)

                return:
                    bool (False if at least one scenario is still in progress)
        """
        success = False

        if self.check_timeout_conformity(timeout):
            limit = None
            success = True

            # monotonic: clock which never goes back, even if the hour of the computer is changed
            if timeout is not None:
                limit = time.monotonic() + timeout

            for scenario in self.get_scenarios():
                remainingDuration = None

                if limit is not None:
                    remainingDuration = max(0.0, limit - time.monotonic())

                if self.wait_scenario(scenario.uuid, remainingDuration) == False:
                    success = False

        return success

    """methods called by the scenarios during their execution"""
    def on_scenario_started(self, scenario: Scenario):
        """
            method called by a scenario at the start of its execution: it creates its event

                return:
                    None
        """
        self.emit_scenario_event("started", scenario)

    def on_action_started(self, scenario: Scenario, action: ScenarioAction):
        """
            method called by a scenario before each of its actions: it creates its event

                return:
                    None
        """
        self.emit_part_event("actionStarted", scenario, action)

    def on_action_ended(self, scenario: Scenario, action: ScenarioAction, failures: list, duration: float):
        """
            method called by a scenario after each of its actions: it creates its event
            (failures: [] if the action has succeeded, duration: in seconds)

                return:
                    None
        """
        if failures == []:
            self.emit_part_event("actionExecuted", scenario, action, scenarioActionDuration=duration)
        else:
            # one reason is enough for understand the log, all the failures are in the extraData
            self.emit_part_event("failedExecuteAction", scenario, action, failures[0]["reason"], extraData={"scenarioActionDuration": duration, "failures": failures})

    def on_scenario_ended(self, scenario: Scenario, state: str, failures: list, duration: float):
        """
            method called by a scenario at the end of its execution: it creates its event
                - state: succeeded, failed or stopped
                - failures: all the failures of its actions
                - duration: in seconds

                return:
                    None
        """
        if state == SCENARIO_SUCCEEDED:
            self._failuresCounts.pop(scenario.uuid, None)
            self.emit_scenario_event("executed", scenario, scenarioDuration=duration)

        # stopped by the user: it is not a failure of the scenario
        elif state == SCENARIO_STOPPED:
            self.emit_scenario_event("stopped", scenario, extraData={"scenarioDuration": duration, "failures": failures})

        else:
            self._failuresCounts[scenario.uuid] = self.get_failures_count(scenario.uuid) + 1
            self.emit_scenario_event("failedExecute", scenario, f"failures: {len(failures)}", extraData={"scenarioDuration": duration, "failures": failures})

        # see restart_scenario
        if self._restartsAsked.pop(scenario.uuid, False):
            self.run_scenario(scenario.uuid)

    """search methods"""
    def search_scenario(self, scenarioUuid: str):
        """
            method used by the methods which use a scenario: a scenario not found is an event

                return:
                    Scenario (None if the manager is locked or if the scenario is unknown)
        """
        scenario = None

        if self.readOnly == False:
            scenario = self.get_scenario(scenarioUuid)

            if scenario is None:
                self.emit_scenario_event("notFound")

        return scenario

    def get_launch_refusal(self, scenario: Scenario):
        """
            method used by run_scenario for explain why a scenario can not be launched

                return:
                    str ("" if it can be launched)
        """
        refusal = ""

        if scenario.readOnly:
            refusal = "scenario locked"
        elif scenario.isActive == False:
            refusal = "scenario disabled"
        elif scenario.isExpired:
            refusal = "scenario expired"
        elif scenario.scenarioIsRunning:
            refusal = "scenario in progress"
        elif scenario.can_run() == False:
            # can_run written again by a mod
            refusal = "scenario not ready"

        return refusal

    """storage methods"""
    def apply_change(self, scenario: Scenario, change, *values):
        """
            method used for do a change of a scenario then save it: the scenario does not change if something is refused
                - change: method which does the change and returns False if it refuses it, for example scenario.add_action
                - values: values given to this method

                return:
                    str (reason of the refusal, "" if the change is done)
        """
        refusal = ""

        # with the lock of the scenario, nobody can launch it during the change
        with scenario._scenarioLock:
            if scenario.scenarioIsRunning:
                refusal = "scenario in progress"
            else:
                # if something is refused, the scenario, its actions, its triggers and its conditions take back these values
                backups = [(changed, changed.__dict__.copy()) for changed in [scenario] + scenario.scenarioActions + scenario.scenarioTriggers + scenario.scenarioConditions]

                try:
                    if change(*values) == False or scenario.check_conformity() == False:
                        refusal = "value not conform"
                    elif self.save_record(scenario) == False:
                        refusal = "scenario not saved"
                except Exception as error:
                    # the text of the error is not given: it can contain a private value
                    refusal = type(error).__name__

                if refusal != "":
                    for changed, backup in backups:
                        changed.__dict__.update(backup)

        return refusal

    def save_record(self, scenario: Scenario):
        """
            method used for write a scenario in the storage, without event

                return:
                    bool
        """
        success = False

        if self.managerIsOpen:
            record = ScenarioTool.get_scenario_record(scenario, self._scenarioRecords.get(scenario.uuid))

            if record != {} and self._elementStorage.save_element(record):
                self._scenarioRecords[scenario.uuid] = record
                success = True

        return success

    """event methods"""
    def get_event_classes(self):
        """
            method used for get the classes of the events and of the errors created by the manager
            (imported here: these classes import Scenario and its parts)

                return:
                    dict ({operation: class})
        """
        from classes.events.scenarioEvents.scenarioStorageEvents.scenarioRegistered import ScenarioRegistered
        from classes.events.scenarioEvents.scenarioStorageEvents.scenarioUnregistered import ScenarioUnregistered
        from classes.events.scenarioEvents.scenarioStorageEvents.scenarioSaved import ScenarioSaved
        from classes.events.scenarioEvents.scenarioLifeCycleEvents.scenarioUpdated import ScenarioUpdated
        from classes.events.scenarioEvents.scenarioOperationEvents.scenarioActionAdded import ScenarioActionAdded
        from classes.events.scenarioEvents.scenarioOperationEvents.scenarioActionRemoved import ScenarioActionRemoved
        from classes.events.scenarioEvents.scenarioOperationEvents.scenarioStarted import ScenarioStarted
        from classes.events.scenarioEvents.scenarioOperationEvents.scenarioExecuted import ScenarioExecuted
        from classes.events.scenarioEvents.scenarioOperationEvents.scenarioStopped import ScenarioStopped
        from classes.events.scenarioActionEvents.scenarioActionLifeCycleEvents.scenarioActionUpdated import ScenarioActionUpdated
        from classes.events.scenarioActionEvents.scenarioActionOperationEvents.scenarioActionStarted import ScenarioActionStarted
        from classes.events.scenarioActionEvents.scenarioActionOperationEvents.scenarioActionExecuted import ScenarioActionExecuted
        from classes.events.errors.scenarioErrors.scenarioOperationErrors.scenarioAlreadyExists import ScenarioAlreadyExists
        from classes.events.errors.scenarioErrors.scenarioOperationErrors.scenarioNotFound import ScenarioNotFound
        from classes.events.errors.scenarioErrors.scenarioOperationErrors.failedStartScenario import FailedStartScenario
        from classes.events.errors.scenarioErrors.scenarioOperationErrors.failedExecuteScenario import FailedExecuteScenario
        from classes.events.errors.scenarioErrors.scenarioOperationErrors.failedAddScenarioAction import FailedAddScenarioAction
        from classes.events.errors.scenarioErrors.scenarioOperationErrors.failedRemoveScenarioAction import FailedRemoveScenarioAction
        from classes.events.errors.scenarioErrors.scenarioLifeCycleErrors.failedUpdateScenario import FailedUpdateScenario
        from classes.events.errors.scenarioErrors.scenarioStorageErrors.failedLoadScenario import FailedLoadScenario
        from classes.events.errors.scenarioErrors.scenarioStorageErrors.failedSaveScenario import FailedSaveScenario
        from classes.events.errors.scenarioErrors.scenarioStorageErrors.failedRegisterScenario import FailedRegisterScenario
        from classes.events.errors.scenarioErrors.scenarioStorageErrors.failedUnregisterScenario import FailedUnregisterScenario
        from classes.events.errors.scenarioActionErrors.scenarioActionOperationErrors.scenarioActionNotFound import ScenarioActionNotFound
        from classes.events.errors.scenarioActionErrors.scenarioActionLifeCycleErrors.failedUpdateScenarioAction import FailedUpdateScenarioAction
        from classes.events.errors.scenarioActionErrors.scenarioActionOperationErrors.failedExecuteScenarioAction import FailedExecuteScenarioAction
        from classes.events.scenarioEvents.scenarioOperationEvents.scenarioTriggerAdded import ScenarioTriggerAdded
        from classes.events.scenarioEvents.scenarioOperationEvents.scenarioTriggerRemoved import ScenarioTriggerRemoved
        from classes.events.errors.scenarioErrors.scenarioOperationErrors.failedAddScenarioTrigger import FailedAddScenarioTrigger
        from classes.events.errors.scenarioErrors.scenarioOperationErrors.failedRemoveScenarioTrigger import FailedRemoveScenarioTrigger
        from classes.events.scenarioTriggerEvents.scenarioTriggerLifeCycleEvents.scenarioTriggerUpdated import ScenarioTriggerUpdated
        from classes.events.scenarioTriggerEvents.scenarioTriggerOperationEvents.scenarioTriggerFired import ScenarioTriggerFired
        from classes.events.errors.scenarioTriggerErrors.scenarioTriggerOperationErrors.scenarioTriggerNotFound import ScenarioTriggerNotFound
        from classes.events.errors.scenarioTriggerErrors.scenarioTriggerLifeCycleErrors.failedUpdateScenarioTrigger import FailedUpdateScenarioTrigger
        from classes.events.errors.scenarioTriggerErrors.scenarioTriggerOperationErrors.failedCheckScenarioTrigger import FailedCheckScenarioTrigger
        from classes.events.scenarioEvents.scenarioOperationEvents.scenarioConditionAdded import ScenarioConditionAdded
        from classes.events.scenarioEvents.scenarioOperationEvents.scenarioConditionRemoved import ScenarioConditionRemoved
        from classes.events.errors.scenarioErrors.scenarioOperationErrors.failedAddScenarioCondition import FailedAddScenarioCondition
        from classes.events.errors.scenarioErrors.scenarioOperationErrors.failedRemoveScenarioCondition import FailedRemoveScenarioCondition
        from classes.events.scenarioConditionEvents.scenarioConditionLifeCycleEvents.scenarioConditionUpdated import ScenarioConditionUpdated
        from classes.events.scenarioConditionEvents.scenarioConditionOperationEvents.scenarioConditionNotFulfilled import ScenarioConditionNotFulfilled
        from classes.events.errors.scenarioConditionErrors.scenarioConditionOperationErrors.scenarioConditionNotFound import ScenarioConditionNotFound
        from classes.events.errors.scenarioConditionErrors.scenarioConditionLifeCycleErrors.failedUpdateScenarioCondition import FailedUpdateScenarioCondition
        from classes.events.errors.scenarioConditionErrors.scenarioConditionOperationErrors.failedCheckScenarioCondition import FailedCheckScenarioCondition

        return {
            **ElementManager.get_event_classes(self),
            "registered": ScenarioRegistered,
            "unregistered": ScenarioUnregistered,
            "saved": ScenarioSaved,
            "updated": ScenarioUpdated,
            "actionAdded": ScenarioActionAdded,
            "actionRemoved": ScenarioActionRemoved,
            "started": ScenarioStarted,
            "executed": ScenarioExecuted,
            "stopped": ScenarioStopped,
            "actionUpdated": ScenarioActionUpdated,
            "actionStarted": ScenarioActionStarted,
            "actionExecuted": ScenarioActionExecuted,
            "alreadyExists": ScenarioAlreadyExists,
            "notFound": ScenarioNotFound,
            "failedStart": FailedStartScenario,
            "failedExecute": FailedExecuteScenario,
            "failedAddAction": FailedAddScenarioAction,
            "failedRemoveAction": FailedRemoveScenarioAction,
            "failedUpdate": FailedUpdateScenario,
            "failedLoad": FailedLoadScenario,
            "failedSave": FailedSaveScenario,
            "failedRegister": FailedRegisterScenario,
            "failedUnregister": FailedUnregisterScenario,
            "actionNotFound": ScenarioActionNotFound,
            "failedUpdateAction": FailedUpdateScenarioAction,
            "failedExecuteAction": FailedExecuteScenarioAction,
            "triggerAdded": ScenarioTriggerAdded,
            "triggerRemoved": ScenarioTriggerRemoved,
            "failedAddTrigger": FailedAddScenarioTrigger,
            "failedRemoveTrigger": FailedRemoveScenarioTrigger,
            "triggerUpdated": ScenarioTriggerUpdated,
            "triggerFired": ScenarioTriggerFired,
            "triggerNotFound": ScenarioTriggerNotFound,
            "failedUpdateTrigger": FailedUpdateScenarioTrigger,
            "failedCheckTrigger": FailedCheckScenarioTrigger,
            "conditionAdded": ScenarioConditionAdded,
            "conditionRemoved": ScenarioConditionRemoved,
            "failedAddCondition": FailedAddScenarioCondition,
            "failedRemoveCondition": FailedRemoveScenarioCondition,
            "conditionUpdated": ScenarioConditionUpdated,
            "conditionNotFulfilled": ScenarioConditionNotFulfilled,
            "conditionNotFound": ScenarioConditionNotFound,
            "failedUpdateCondition": FailedUpdateScenarioCondition,
            "failedCheckCondition": FailedCheckScenarioCondition
        }

    def get_event_text(self, event: Event):
        """
            method used for get the text of an event written in the log, with the name of the scenario and of its part: action, trigger or condition
            (never the content of an order: it can be private)

                return:
                    str
        """
        text = ElementManager.get_event_text(self, event)
        # an event about an action has the name of its scenario in its extraData
        name = getattr(event, "targetScenarioName", "") or event.extraData.get("scenarioName", "")
        # the families of events do not give the same name to the name of the action, of the trigger or of the condition
        for attributeName in ("ScenarioActionName", "ScenarioTriggerName", "ScenarioConditionName"):
            partName = getattr(event, f"target{attributeName}", "") or getattr(event, f"s{attributeName[1:]}", "")

            if partName != "":
                name = f"{name}, {partName}"

        if name != "":
            text = f"{event.event}: {name}"

            if event.subEvent != "":
                text = f"{text} ({event.subEvent})"

        return text

    def emit_scenario_event(self, operation: str, scenario: Scenario = None, subEvent: str = "", extraData: dict = None, **values):
        """
            method used for create an event about a scenario and emit it: it is written in the log and given to on_event
                - scenario: None if the scenario is unknown
                - values: attributes which only exist in this event, for example scenarioDuration

                return:
                    bool (False if on_event failed)
        """
        event = self.get_event_classes()[operation](subEvent=subEvent, extraData=extraData, sourceName=self.sourceName, readOnly=False, **values)

        if scenario is not None:
            event.set_target_from_instance(scenario)

        return self.emit_event(event)

    def emit_part_event(self, operation: str, scenario: Scenario, part=None, subEvent: str = "", extraData: dict = None, **values):
        """
            method used for create an event about an action, a trigger or a condition of a scenario and emit it: the uuid and the name of the scenario are in its extraData
                - part: ScenarioAction, ScenarioTrigger or ScenarioCondition, None if it is unknown
                - values: attributes which only exist in this event, for example scenarioActionDuration

                return:
                    bool (False if on_event failed)
        """
        if extraData is None:
            extraData = {}

        extraData = {"scenarioUuid": scenario.uuid, "scenarioName": scenario.scenarioName, **extraData}
        event = self.get_event_classes()[operation](subEvent=subEvent, extraData=extraData, sourceName=self.sourceName, readOnly=False, **values)

        if part is not None:
            event.set_target_from_instance(part)

        return self.emit_event(event)

    def get_changes(self, instance, oldAttributes: dict, updateData: dict):
        """
            method used for get the old and the new values of the changed informations of a scenario or of one of its parts, for the extraData of an event
            (the hidden informations, like the content of an order, are never in it)

                example:
                    {"oldValues": {"scenarioName": "night"}, "newValues": {"scenarioName": "good night"}}

                return:
                    dict
        """
        changes = {"oldValues": {}, "newValues": {}}

        for name in updateData.keys():
            oldValue = oldAttributes.get(f"_{name}")
            newValue = instance.__dict__.get(f"_{name}")

            # only the simple values: a list or a dict can contain a private information
            if name not in instance.get_hidden_attributes_names() and self.check_attribute_type_conformity(newValue, (bool, int, float, str)) and oldValue != newValue:
                changes["oldValues"][name] = oldValue
                changes["newValues"][name] = newValue

        return changes

    """base methods"""
    def __str__(self):
        """
            method used for get the text of the class

                return:
                    str (NOT_CONFORM_TEXT if the class is not conform)
        """
        if self.check_conformity():
            return (f"{ElementManager.__str__(self)}\
                scenariosCount: {self.scenariosCount}\n\
                runningScenariosCount: {self.runningScenariosCount}\n")
        else:
            return NOT_CONFORM_TEXT