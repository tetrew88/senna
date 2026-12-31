"""core imports"""
from globalValues import HOME_AUTOMATION_ROLE_LIGHTING
from globalValues import HOME_AUTOMATION_VALUE_BRIGHTNESS
from globalValues import HOME_AUTOMATION_VALUE_COLOR
from globalValues import HOME_AUTOMATION_VALUE_ON
from globalValues import MAX_LIGHT_BRIGHTNESS
from globalValues import MIN_LIGHT_BRIGHTNESS
from globalValues import SCENARIO_RUNNING
from globalValues import SCENARIO_STOPPED
from classes.homeAutomation.homeAutomationDevices.homeAutomationDeviceValues.homeAutomationDeviceColorValue import HomeAutomationDeviceColorValue
from classes.homeAutomation.homeAutomationDevices.homeAutomationDeviceValues.homeAutomationDeviceNumberValue import HomeAutomationDeviceNumberValue
from classes.homeAutomation.scenarios.scenario import Scenario
# actions of the core: a saved action is only found again if its class is imported
from classes.homeAutomation.scenarios.scenarioActions.deviceScenarioAction import DeviceScenarioAction
from classes.homeAutomation.scenarios.scenarioActions.launchScenarioAction import LaunchScenarioAction
from classes.homeAutomation.scenarios.scenarioActions.scenarioAction import ScenarioAction
from classes.homeAutomation.scenarios.scenarioActions.waitScenarioAction import WaitScenarioAction
from classes.tools.tool import *

"""basic values"""
BASIC_DESCRIPTION = "instance of scenario tool"
BASIC_CLASS_DESCRIPTION = "class contained all basic information/functinality of a scenario tool"

class ScenarioTool(Tool):
    """
        class contained all basic information/functinality of a scenario tool

            (it creates the usual actions, it saves and loads the scenarios, and it answers to simple questions about them: it keeps nothing)
            (it launches nothing: see run of Scenario)

            example, the scenario "good night":
                scenario = Scenario(scenarioName="good night", readOnly=False)
                scenario.add_action(ScenarioTool.create_brightness_action(20, SCENARIO_TARGET_PLACE, corridor.placeId))
                scenario.add_action(ScenarioTool.create_wait_action(120))
                scenario.add_action(ScenarioTool.create_turn_off_action(SCENARIO_TARGET_DOMICILE))

                record = ScenarioTool.get_scenario_record(scenario)      # dict to save, or to send
                scenario = ScenarioTool.build_scenario(record)           # the same scenario, with its actions

            heritage:
                MainClass
                Tool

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

                toolId: int
                toolType: str
                toolName: str
                toolVersion: str
                toolConfig: dict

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

                tool informations:
                    toolId: id of the tool (int)
                    toolType: category/type of the tool (str)
                    toolName: name of the tool (str)
                    toolVersion: version of the tool (str)
                    toolConfig: configuration dictionary of the tool (dict)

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
                    create_device_action: method used for create the action which gives an order to a device, to a place or to the domicile (return: DeviceScenarioAction (None if a value is not conform))
                    create_turn_on_action: method used for create the action which turns on (return: DeviceScenarioAction (None if a value is not conform))
                    create_turn_off_action: method used for create the action which turns off (return: DeviceScenarioAction (None if a value is not conform))
                    create_brightness_action: method used for create the action which changes the brightness (return: DeviceScenarioAction (None if a value is not conform))
                    create_color_action: method used for create the action which changes the color (return: DeviceScenarioAction (None if a value is not conform))
                    create_wait_action: method used for create the action which waits (return: WaitScenarioAction (None if the duration is not conform))
                    create_launch_action: method used for create the action which launches another scenario (return: LaunchScenarioAction (None if the uuid is not conform))
                    get_class: method used for get a class from its name: a mother, or one of its daughters (return: class (None if the name is unknown))
                    get_classes_names: method used for get the name of the class of an instance, then the names of its mothers (return: list(str))
                    get_action_record: method used for get the dict to save for an action: its data and the names of its classes (return: dict ({} if the action is not conform))
                    build_action: method used for build again an action from its record, with the first of its classes which is known (return: ScenarioAction (None if the record is damaged))
                    get_scenario_record: method used for get the dict to save for a scenario: its data and the names of its classes (return: dict ({} if the scenario is not conform))
                    build_scenario: method used for build again a scenario from its record, with the first of its classes which is known (return: Scenario (None if the record is damaged))
                    get_launched_scenarios_ids: method used for get the uuids of the scenarios launched by the actions of a scenario (return: list(str))
                    have_loop: method used for know if a scenario ends by launching itself, directly or through the other ones (return: bool)
                    get_waits_duration: method used for get the total duration of the waits of a scenario and of the scenarios that it launches (return: float (in seconds))
                    sort_scenarios: method used for sort scenarios in the order of the alphabet, for show them (return: list(Scenario))
                    __init_from_dict__: method used for initialize the class from a dict, written in MainClass (return: ScenarioTool)
                    __init_from_json__: method used for initialize the class from json value, written in MainClass (return: ScenarioTool)
                    __init_from_bytes__: method used for initialize the class from bytes value, written in MainClass (return: ScenarioTool)
    """

    def __init__(self, toolId: int = 1, toolType: str = "scenarioTool", toolName: str = "ScenarioTool", toolVersion: str = "1.0.0", toolConfig: dict = None, id: int = 0, readOnly: bool = True, classType: str = "ScenarioTool", description: str = BASIC_DESCRIPTION, extraData: dict = None, classId: int = 0, classLevel: int = 0, classCode: int = 0, className: str = "ScenarioTool", isActive: bool = True, instanceVersion: int = 1, classDescription: str = BASIC_CLASS_DESCRIPTION, tags: list = None, sourceName: str = BASIC_SOURCE_NAME, timeToLive: int = 0, priority: int = 0):
        try:
            Tool.__init__(self,
                          toolId=toolId,
                          toolType=toolType,
                          toolName=toolName,
                          toolVersion=toolVersion,
                          toolConfig=toolConfig,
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
        except Exception as error:
            raise error

    ###static methods###
    """creation methods"""
    @staticmethod
    def create_device_action(key: str, content, targetType: str, targetId: str = "", role: str = HOME_AUTOMATION_ROLE_LIGHTING, actionName: str = ""):
        """
            method used for create the action which gives an order to a device, to a place or to the domicile

                example:
                    ScenarioTool.create_device_action("open", True, SCENARIO_TARGET_DEVICE, gate.uuid)

                return:
                    DeviceScenarioAction (None if a value is not conform)
        """
        action = None

        try:
            action = DeviceScenarioAction(deviceScenarioActionTargetType=targetType, deviceScenarioActionTargetId=targetId, deviceScenarioActionRole=role, deviceScenarioActionValueKey=key, deviceScenarioActionValueContent=content, scenarioActionName=actionName, readOnly=False)
        except Exception as error:
            action = None

        return action

    @staticmethod
    def create_turn_on_action(targetType: str, targetId: str = "", role: str = HOME_AUTOMATION_ROLE_LIGHTING, actionName: str = ""):
        """
            method used for create the action which turns on a device, or by default the lights of a place or of the domicile

                example:
                    ScenarioTool.create_turn_on_action(SCENARIO_TARGET_PLACE, kitchen.placeId)

                return:
                    DeviceScenarioAction (None if a value is not conform)
        """
        return ScenarioTool.create_device_action(HOME_AUTOMATION_VALUE_ON, True, targetType, targetId, role, actionName)

    @staticmethod
    def create_turn_off_action(targetType: str, targetId: str = "", role: str = HOME_AUTOMATION_ROLE_LIGHTING, actionName: str = ""):
        """
            method used for create the action which turns off a device, or by default the lights of a place or of the domicile

                example:
                    ScenarioTool.create_turn_off_action(SCENARIO_TARGET_DOMICILE)

                return:
                    DeviceScenarioAction (None if a value is not conform)
        """
        return ScenarioTool.create_device_action(HOME_AUTOMATION_VALUE_ON, False, targetType, targetId, role, actionName)

    @staticmethod
    def create_brightness_action(brightness: float, targetType: str, targetId: str = "", role: str = HOME_AUTOMATION_ROLE_LIGHTING, actionName: str = ""):
        """
            method used for create the action which changes the brightness of the lights, in % (0 to 100)

                example:
                    ScenarioTool.create_brightness_action(20, SCENARIO_TARGET_PLACE, corridor.placeId)

                return:
                    DeviceScenarioAction (None if a value is not conform)
        """
        action = None

        if HomeAutomationDeviceNumberValue.check_value_type_conformity(brightness) and MIN_LIGHT_BRIGHTNESS <= brightness <= MAX_LIGHT_BRIGHTNESS:
            action = ScenarioTool.create_device_action(HOME_AUTOMATION_VALUE_BRIGHTNESS, brightness, targetType, targetId, role, actionName)

        return action

    @staticmethod
    def create_color_action(color: str, targetType: str, targetId: str = "", role: str = HOME_AUTOMATION_ROLE_LIGHTING, actionName: str = ""):
        """
            method used for create the action which changes the color of the lights

                example:
                    ScenarioTool.create_color_action("#ff8800", SCENARIO_TARGET_DEVICE, ledStrip.uuid)

                return:
                    DeviceScenarioAction (None if a value is not conform)
        """
        action = None

        if HomeAutomationDeviceColorValue.check_value_type_conformity(color):
            action = ScenarioTool.create_device_action(HOME_AUTOMATION_VALUE_COLOR, color, targetType, targetId, role, actionName)

        return action

    @staticmethod
    def create_wait_action(duration: float, actionName: str = ""):
        """
            method used for create the action which waits before the next one, in seconds

                example:
                    ScenarioTool.create_wait_action(120)

                return:
                    WaitScenarioAction (None if a value is not conform)
        """
        action = None

        try:
            action = WaitScenarioAction(waitScenarioActionDuration=duration, scenarioActionName=actionName, readOnly=False)
        except Exception as error:
            action = None

        return action

    @staticmethod
    def create_launch_action(scenarioUuid: str, actionName: str = ""):
        """
            method used for create the action which launches another scenario

                example:
                    ScenarioTool.create_launch_action(goodNight.uuid)

                return:
                    LaunchScenarioAction (None if a value is not conform)
        """
        action = None

        try:
            action = LaunchScenarioAction(launchScenarioActionScenarioId=scenarioUuid, scenarioActionName=actionName, readOnly=False)
        except Exception as error:
            action = None

        return action

    """class methods"""
    @staticmethod
    def get_class(className: str, motherClass: type):
        """
            method used for get a class from its name: the mother (ScenarioAction or Scenario), or one of its daughters
            (a daughter written by a mod is found as soon as the mod is loaded)

                return:
                    class (None if the name is unknown)
        """
        foundClass = None
        classesToSearch = [motherClass]

        while classesToSearch != [] and foundClass is None:
            currentClass = classesToSearch.pop(0)

            if currentClass.__name__ == className:
                foundClass = currentClass
            else:
                # __subclasses__: gives the direct daughters of a class, their own daughters are searched after
                classesToSearch = classesToSearch + currentClass.__subclasses__()

        return foundClass

    @staticmethod
    def get_classes_names(instance, motherClass: type):
        """
            method used for get the name of the class of an instance, then the names of its mothers until motherClass (ScenarioAction or Scenario)
            (they are saved with it: if the class of a mod is not found, the first known mother is used)

                return:
                    list(str) ([] if the instance does not inherit of motherClass)
        """
        classesNames = []

        if ScenarioTool.check_attribute_type_conformity(instance, motherClass):
            # __mro__: the class, then its mother, then the mother of its mother...
            for currentClass in type(instance).__mro__:
                if issubclass(currentClass, motherClass):
                    classesNames.append(currentClass.__name__)

        return classesNames

    """record methods"""
    @staticmethod
    def get_action_record(action: ScenarioAction, lastRecord: dict = None):
        """
            method used for get the dict to save for an action: its data and the names of its classes
                - lastRecord: record from which it was built. If its class was unknown (mod disabled), its name and its own informations are kept
                - a content can be private (code of a door...): the record must be saved in an encrypted file

                return:
                    dict ({} if it is not conform)
        """
        record = {}

        try:
            classesNames = ScenarioTool.get_classes_names(action, ScenarioAction)

            if classesNames != []:
                actionData = action.to_dict()

                if actionData != {}:
                    # class of a mod loaded with one of its mothers: nothing of the mod is lost
                    if lastRecord is not None and classesNames[0] in lastRecord["actionClassesNames"][1:]:
                        classesNames = lastRecord["actionClassesNames"].copy()
                        actionData = {**lastRecord["actionData"], **actionData}

                    record = {
                        "uuid": action.uuid,
                        "actionClassesNames": classesNames,
                        "actionData": actionData
                    }
        except Exception as error:
            # damaged lastRecord, or error in the to_dict of a mod
            record = {}

        return record

    @staticmethod
    def build_action(record: dict):
        """
            method used for build again an action from its record, with the first of its classes which is known
            (the class of a mod which is disabled, or which fails, is replaced by its mother, which does nothing and says it)

                return:
                    ScenarioAction (None if the record is damaged)
        """
        action = None

        try:
            # copy: the record of the caller does not change
            actionData = {**record["actionData"]}

            for className in record["actionClassesNames"]:
                actionClass = ScenarioTool.get_class(className, ScenarioAction)

                if actionClass is not None and action is None:
                    try:
                        action = actionClass.__init_from_dict__(actionData)
                    except Exception as error:
                        action = None

            # another uuid: the record is mixed with another one
            if action is not None and action.uuid != record["uuid"]:
                action = None
        except Exception as error:
            action = None

        return action

    @staticmethod
    def get_scenario_record(scenario: Scenario, lastRecord: dict = None):
        """
            method used for get the dict to save for a scenario: its data and the names of its classes
                - lastRecord: record from which it was built. If its class was unknown (mod disabled), its name and its own informations are kept
                - a content can be private (code of a door...): the record must be saved in an encrypted file

                return:
                    dict ({} if it is not conform)
        """
        record = {}

        try:
            classesNames = ScenarioTool.get_classes_names(scenario, Scenario)

            if classesNames != []:
                scenarioData = scenario.to_dict()

                if scenarioData != {}:
                    # class of a mod loaded with one of its mothers: nothing of the mod is lost
                    if lastRecord is not None and classesNames[0] in lastRecord["scenarioClassesNames"][1:]:
                        classesNames = lastRecord["scenarioClassesNames"].copy()
                        scenarioData = {**lastRecord["scenarioData"], **scenarioData}

                    record = {
                        "uuid": scenario.uuid,
                        "scenarioClassesNames": classesNames,
                        "scenarioData": scenarioData
                    }
        except Exception as error:
            # damaged lastRecord, or error in the to_dict of a mod
            record = {}

        return record

    @staticmethod
    def build_scenario(record: dict):
        """
            method used for build again a scenario from its record, with the first of its classes which is known
            (the class of a mod which is disabled, or which fails, is replaced by its mother)

                return:
                    Scenario (None if the record is damaged)
        """
        scenario = None

        try:
            # copy: the record of the caller does not change
            scenarioData = {**record["scenarioData"]}

            # the program was stopped during the execution: nothing is in progress anymore
            if scenarioData["scenarioState"] == SCENARIO_RUNNING:
                scenarioData["scenarioState"] = SCENARIO_STOPPED

            for className in record["scenarioClassesNames"]:
                scenarioClass = ScenarioTool.get_class(className, Scenario)

                if scenarioClass is not None and scenario is None:
                    try:
                        scenario = scenarioClass.__init_from_dict__(scenarioData)
                    except Exception as error:
                        scenario = None

            # another uuid: the record is mixed with another one
            if scenario is not None and scenario.uuid != record["uuid"]:
                scenario = None
        except Exception as error:
            scenario = None

        return scenario

    """list methods"""
    @staticmethod
    def get_launched_scenarios_ids(scenario: Scenario):
        """
            method used for get the uuids of the scenarios launched by the actions of a scenario (useful before the removal of a scenario)

                return:
                    list(str) ([] if there is none)
        """
        scenariosIds = []

        if ScenarioTool.check_attribute_type_conformity(scenario, Scenario):
            for action in scenario.scenarioActions:
                if isinstance(action, LaunchScenarioAction) and action.launchScenarioActionScenarioId not in ["", *scenariosIds]:
                    scenariosIds.append(action.launchScenarioActionScenarioId)

        return scenariosIds

    @staticmethod
    def have_loop(scenario: Scenario, scenarios: list):
        """
            method used for know if a scenario ends by launching itself, directly or through the other ones
            (such a scenario does not turn without end, its second launch is refused: it is only a mistake to show to the user)

                return:
                    bool
        """
        loopIsFound = False

        if ScenarioTool.check_attribute_type_conformity(scenario, Scenario) and ScenarioTool.check_attribute_type_conformity(scenarios, list):
            knownScenarios = {knownScenario.uuid: knownScenario for knownScenario in scenarios if ScenarioTool.check_attribute_type_conformity(knownScenario, Scenario)}
            idsToRead = ScenarioTool.get_launched_scenarios_ids(scenario)
            readIds = []

            while idsToRead != [] and loopIsFound == False:
                currentId = idsToRead.pop(0)

                if currentId == scenario.uuid:
                    loopIsFound = True
                elif currentId not in readIds:
                    # each scenario is only read one time: a loop between the other ones does not block the search
                    readIds.append(currentId)
                    idsToRead = idsToRead + ScenarioTool.get_launched_scenarios_ids(knownScenarios.get(currentId))

        return loopIsFound

    @staticmethod
    def get_waits_duration(scenario: Scenario, scenarios: list, knownDurations: dict = None):
        """
            method used for get the total duration of the waits of a scenario and of the scenarios that it launches: it never ends before
            (knownDurations: only used by the method itself, for read each scenario only one time)

                return:
                    float (in seconds, 0.0 if there is no wait)
        """
        duration = 0.0

        if knownDurations is None:
            knownDurations = {}

        if ScenarioTool.check_attribute_type_conformity(scenario, Scenario) and ScenarioTool.check_attribute_type_conformity(scenarios, list):
            # written before the search: a scenario which launches itself is refused, it adds nothing
            knownDurations[scenario.uuid] = 0.0

            for action in scenario.scenarioActions:
                if action.isActive and isinstance(action, WaitScenarioAction):
                    duration = duration + action.waitScenarioActionDuration

                elif action.isActive and isinstance(action, LaunchScenarioAction):
                    launchedId = action.launchScenarioActionScenarioId

                    if launchedId not in knownDurations:
                        for launchedScenario in scenarios:
                            if ScenarioTool.check_attribute_type_conformity(launchedScenario, Scenario) and launchedScenario.uuid == launchedId:
                                ScenarioTool.get_waits_duration(launchedScenario, scenarios, knownDurations)

                    duration = duration + knownDurations.get(launchedId, 0.0)

            knownDurations[scenario.uuid] = duration

        return duration

    @staticmethod
    def sort_scenarios(scenarios: list):
        """
            method used for sort scenarios in the order of the alphabet, for show them
            (two scenarios can have the same name: their uuid is then used, the order never changes)

                return:
                    list(Scenario) (the values which are not a scenario are not kept)
        """
        sortedScenarios = []

        if ScenarioTool.check_attribute_type_conformity(scenarios, list):
            sortedScenarios = [scenario for scenario in scenarios if ScenarioTool.check_attribute_type_conformity(scenario, Scenario)]
            # casefold: "Night" and "night" are side by side
            sortedScenarios.sort(key=lambda scenario: (scenario.scenarioName.casefold(), scenario.uuid))

        return sortedScenarios