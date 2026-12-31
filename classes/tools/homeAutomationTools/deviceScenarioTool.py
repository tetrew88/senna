"""core imports"""
from globalValues import HOME_AUTOMATION_ROLE_LIGHTING
from globalValues import HOME_AUTOMATION_VALUE_BRIGHTNESS
from globalValues import HOME_AUTOMATION_VALUE_COLOR
from globalValues import HOME_AUTOMATION_VALUE_DETECTED
from globalValues import HOME_AUTOMATION_VALUE_ON
from globalValues import MAX_LIGHT_BRIGHTNESS
from globalValues import MIN_LIGHT_BRIGHTNESS
from globalValues import SCENARIO_COMPARISON_EQUAL
from globalValues import SCENARIO_COMPARISON_HIGHER
from globalValues import SCENARIO_COMPARISON_LOWER
from globalValues import SCENARIO_PLACE_GAP
from globalValues import SCENARIO_TARGET_DEVICE
from classes.homeAutomation.homeAutomationDevices.homeAutomationDeviceValues.homeAutomationDeviceColorValue import HomeAutomationDeviceColorValue
from classes.homeAutomation.homeAutomationDevices.homeAutomationDeviceValues.homeAutomationDeviceNumberValue import HomeAutomationDeviceNumberValue
from classes.homeAutomation.scenarios.scenarioActions.deviceScenarioAction import DeviceScenarioAction
from classes.homeAutomation.scenarios.scenarioConditions.deviceScenarioCondition import DeviceScenarioCondition
from classes.homeAutomation.scenarios.scenarioConditions.placeScenarioCondition import PlaceScenarioCondition
from classes.homeAutomation.scenarios.scenarioTriggers.deviceScenarioTrigger import DeviceScenarioTrigger
from classes.homeAutomation.scenarios.scenarioTriggers.placeScenarioTrigger import PlaceScenarioTrigger
from classes.tools.scenarioTools.scenarioTool import *

"""basic values"""
BASIC_DESCRIPTION = "instance of device scenario tool"
BASIC_CLASS_DESCRIPTION = "class contained all basic information/functionality of a device scenario tool"

class DeviceScenarioTool(ScenarioTool):
    """
        class contained all basic information/functionality of a device scenario tool

            (it creates the usual actions, triggers and conditions about the devices of the home, and it has all the methods of ScenarioTool)
            (a program which uses the devices must import it, or one of its actions: a saved action is only found again if its class is imported)

            example, the scenario "good night":
                scenario = Scenario(scenarioName="good night", readOnly=False)
                scenario.add_action(DeviceScenarioTool.create_brightness_action(20, SCENARIO_TARGET_PLACE, corridor.placeId))
                scenario.add_action(DeviceScenarioTool.create_wait_action(120))
                scenario.add_action(DeviceScenarioTool.create_turn_off_action(SCENARIO_TARGET_DOMICILE))

            heritage:
                MainClass
                Tool
                ScenarioTool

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
                    create_device_trigger: method used for create a trigger on the content of a device, of a place or of the domicile (return: DeviceScenarioTrigger (None if a value is not conform))
                    create_motion_trigger: method used for create a trigger on the start of a detection (return: DeviceScenarioTrigger (None if a value is not conform))
                    create_button_trigger: method used for create a trigger on a button of a remote control (return: DeviceScenarioTrigger (None if a value is not conform))
                    create_place_trigger: method used for create a trigger on the temperature, the humidity... or on a detection of a place (return: PlaceScenarioTrigger (None if a value is not conform))
                    create_place_gap_triggers: method used for create the two triggers around the wanted temperature, humidity... of a place (return: dict ({"lower": PlaceScenarioTrigger, "higher": PlaceScenarioTrigger}, {} if a value is not conform))
                    create_device_condition: method used for create a condition on the content of a device, of a place or of the domicile (return: DeviceScenarioCondition (None if a value is not conform))
                    create_place_condition: method used for create a condition on the temperature, the humidity... or on a detection of a place (return: PlaceScenarioCondition (None if a value is not conform))
                    (the other methods are written in ScenarioTool)
                    __init_from_dict__: method used for initialize the class from a dict, written in MainClass (return: DeviceScenarioTool)
                    __init_from_json__: method used for initialize the class from json value, written in MainClass (return: DeviceScenarioTool)
                    __init_from_bytes__: method used for initialize the class from bytes value, written in MainClass (return: DeviceScenarioTool)
    """

    def __init__(self, toolId: int = 1, toolType: str = "deviceScenarioTool", toolName: str = "DeviceScenarioTool", toolVersion: str = "1.0.0", toolConfig: dict = None, id: int = 0, readOnly: bool = True, classType: str = "DeviceScenarioTool", description: str = BASIC_DESCRIPTION, extraData: dict = None, classId: int = 0, classLevel: int = 0, classCode: int = 0, className: str = "DeviceScenarioTool", isActive: bool = True, instanceVersion: int = 1, classDescription: str = BASIC_CLASS_DESCRIPTION, tags: list = None, sourceName: str = BASIC_SOURCE_NAME, timeToLive: int = 0, priority: int = 0):
        try:
            ScenarioTool.__init__(self,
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
    """actions methods"""
    @staticmethod
    def create_device_action(key: str, content, targetType: str, targetId: str = "", role: str = HOME_AUTOMATION_ROLE_LIGHTING, actionName: str = ""):
        """
            method used for create the action which gives an order to a device, to a place or to the domicile

                example:
                    DeviceScenarioTool.create_device_action("open", True, SCENARIO_TARGET_DEVICE, gate.uuid)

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
                    DeviceScenarioTool.create_turn_on_action(SCENARIO_TARGET_PLACE, kitchen.placeId)

                return:
                    DeviceScenarioAction (None if a value is not conform)
        """
        return DeviceScenarioTool.create_device_action(HOME_AUTOMATION_VALUE_ON, True, targetType, targetId, role, actionName)

    @staticmethod
    def create_turn_off_action(targetType: str, targetId: str = "", role: str = HOME_AUTOMATION_ROLE_LIGHTING, actionName: str = ""):
        """
            method used for create the action which turns off a device, or by default the lights of a place or of the domicile

                example:
                    DeviceScenarioTool.create_turn_off_action(SCENARIO_TARGET_DOMICILE)

                return:
                    DeviceScenarioAction (None if a value is not conform)
        """
        return DeviceScenarioTool.create_device_action(HOME_AUTOMATION_VALUE_ON, False, targetType, targetId, role, actionName)

    @staticmethod
    def create_brightness_action(brightness: float, targetType: str, targetId: str = "", role: str = HOME_AUTOMATION_ROLE_LIGHTING, actionName: str = ""):
        """
            method used for create the action which changes the brightness of the lights, in % (0 to 100)

                example:
                    DeviceScenarioTool.create_brightness_action(20, SCENARIO_TARGET_PLACE, corridor.placeId)

                return:
                    DeviceScenarioAction (None if a value is not conform)
        """
        action = None

        if HomeAutomationDeviceNumberValue.check_value_type_conformity(brightness) and MIN_LIGHT_BRIGHTNESS <= brightness <= MAX_LIGHT_BRIGHTNESS:
            action = DeviceScenarioTool.create_device_action(HOME_AUTOMATION_VALUE_BRIGHTNESS, brightness, targetType, targetId, role, actionName)

        return action

    @staticmethod
    def create_color_action(color: str, targetType: str, targetId: str = "", role: str = HOME_AUTOMATION_ROLE_LIGHTING, actionName: str = ""):
        """
            method used for create the action which changes the color of the lights

                example:
                    DeviceScenarioTool.create_color_action("#ff8800", SCENARIO_TARGET_DEVICE, ledStrip.uuid)

                return:
                    DeviceScenarioAction (None if a value is not conform)
        """
        action = None

        if HomeAutomationDeviceColorValue.check_value_type_conformity(color):
            action = DeviceScenarioTool.create_device_action(HOME_AUTOMATION_VALUE_COLOR, color, targetType, targetId, role, actionName)

        return action

    """triggers methods"""
    @staticmethod
    def create_device_trigger(key: str, content, targetType: str, targetId: str = "", role: str = "", comparison: str = SCENARIO_COMPARISON_EQUAL, triggerName: str = ""):
        """
            method used for create a trigger on the content of a device, of the devices of a place or of the domicile

                example, too hot in the living room:
                    create_device_trigger("measure", 25, "device", thermometer.uuid, comparison="higher")

                return:
                    DeviceScenarioTrigger (None if a value is not conform)
        """
        trigger = None

        try:
            trigger = DeviceScenarioTrigger(deviceScenarioTriggerTargetType=targetType, deviceScenarioTriggerTargetId=targetId, deviceScenarioTriggerRole=role, deviceScenarioTriggerValueKey=key,
                                            deviceScenarioTriggerComparison=comparison, deviceScenarioTriggerValueContent=content, scenarioTriggerName=triggerName, readOnly=False)
        except Exception as error:
            trigger = None

        return trigger

    @staticmethod
    def create_motion_trigger(targetType: str, targetId: str = "", role: str = "", triggerName: str = ""):
        """
            method used for create a trigger on the start of a detection: motion, door opened... (role: for choose the kind of sensor)

                return:
                    DeviceScenarioTrigger (None if a value is not conform)
        """
        return DeviceScenarioTool.create_device_trigger(HOME_AUTOMATION_VALUE_DETECTED, True, targetType, targetId, role, triggerName=triggerName)

    @staticmethod
    def create_button_trigger(deviceUuid: str, buttonKey: str, gesture: str, triggerName: str = ""):
        """
            method used for create a trigger on a button of a remote control (gesture: see BUTTON_GESTURES)

                example:
                    create_button_trigger(remote.uuid, "button1", BUTTON_SHORT_PRESS)

                return:
                    DeviceScenarioTrigger (None if a value is not conform)
        """
        return DeviceScenarioTool.create_device_trigger(buttonKey, gesture, SCENARIO_TARGET_DEVICE, deviceUuid, triggerName=triggerName)

    @staticmethod
    def create_place_trigger(placeId: str, valueType: str, comparison: str, content, triggerName: str = ""):
        """
            method used for create a trigger on the temperature, the humidity... or on a detection of a place

                example, too cold in the living room:
                    create_place_trigger(livingRoom.placeId, MEASURE_SENSOR_TEMPERATURE, "lower", 19)

                return:
                    PlaceScenarioTrigger (None if a value is not conform)
        """
        trigger = None

        try:
            trigger = PlaceScenarioTrigger(placeScenarioTriggerPlaceId=placeId, placeScenarioTriggerValueType=valueType, placeScenarioTriggerComparison=comparison, placeScenarioTriggerValueContent=content, scenarioTriggerName=triggerName, readOnly=False)
        except Exception as error:
            trigger = None

        return trigger

    @staticmethod
    def create_place_gap_triggers(placeId: str, valueType: str, wantedValue: float, gap: float = SCENARIO_PLACE_GAP):
        """
            method used for create the two triggers around the wanted temperature, humidity... of a place: one for each scenario
            (gap: distance between the wanted value and each trigger)

                example, a heating wanted at 20: turned on under 19, turned off over 21:
                    triggers = create_place_gap_triggers(livingRoom.placeId, MEASURE_SENSOR_TEMPERATURE, 20)
                    turnOnHeating.add_trigger(triggers["lower"])
                    turnOffHeating.add_trigger(triggers["higher"])

                return:
                    dict ({"lower": PlaceScenarioTrigger, "higher": PlaceScenarioTrigger}, {} if a value is not conform)
        """
        triggers = {}

        # a gap of 0 would launch the two scenarios all the time
        if HomeAutomationDeviceNumberValue.check_value_type_conformity(wantedValue) and HomeAutomationDeviceNumberValue.check_value_type_conformity(gap) and gap > 0:
            lowerTrigger = DeviceScenarioTool.create_place_trigger(placeId, valueType, SCENARIO_COMPARISON_LOWER, wantedValue - gap)
            higherTrigger = DeviceScenarioTool.create_place_trigger(placeId, valueType, SCENARIO_COMPARISON_HIGHER, wantedValue + gap)

            if lowerTrigger is not None and higherTrigger is not None:
                triggers = {SCENARIO_COMPARISON_LOWER: lowerTrigger, SCENARIO_COMPARISON_HIGHER: higherTrigger}

        return triggers

    """conditions methods"""
    @staticmethod
    def create_device_condition(key: str, content, targetType: str, targetId: str = "", role: str = "", comparison: str = SCENARIO_COMPARISON_EQUAL, conditionName: str = ""):
        """
            method used for create a condition on the content of a device, of the devices of a place or of the domicile

                return:
                    DeviceScenarioCondition (None if a value is not conform)
        """
        condition = None

        try:
            condition = DeviceScenarioCondition(deviceScenarioConditionTargetType=targetType, deviceScenarioConditionTargetId=targetId, deviceScenarioConditionRole=role, deviceScenarioConditionValueKey=key,
                                                deviceScenarioConditionComparison=comparison, deviceScenarioConditionValueContent=content, scenarioConditionName=conditionName, readOnly=False)
        except Exception as error:
            condition = None

        return condition

    @staticmethod
    def create_place_condition(placeId: str, valueType: str, comparison: str, content, conditionName: str = ""):
        """
            method used for create a condition on the temperature, the humidity... or on a detection of a place

                example, only if the window is closed:
                    create_place_condition(livingRoom.placeId, BINARY_SENSOR_WINDOW, "equal", False)

                return:
                    PlaceScenarioCondition (None if a value is not conform)
        """
        condition = None

        try:
            condition = PlaceScenarioCondition(placeScenarioConditionPlaceId=placeId, placeScenarioConditionValueType=valueType, placeScenarioConditionComparison=comparison, placeScenarioConditionValueContent=content, scenarioConditionName=conditionName, readOnly=False)
        except Exception as error:
            condition = None

        return condition