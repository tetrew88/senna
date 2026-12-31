"""core imports"""
from globalValues import HOME_AUTOMATION_DEVICE_MANAGER
from globalValues import HOME_AUTOMATION_VALUE_ON
from globalValues import SCENARIO_COMPARISON_ANY
from globalValues import SCENARIO_COMPARISON_EQUAL
from globalValues import SCENARIO_COMPARISONS
from globalValues import SCENARIO_TARGET_DEVICE
from globalValues import SCENARIO_TARGETS
from classes.events.homeAutomationDeviceEvents.homeAutomationDeviceOperationEvents.homeAutomationDeviceButtonPressed import HomeAutomationDeviceButtonPressed
from classes.events.homeAutomationDeviceValueEvents.homeAutomationDeviceValueOperationEvents.homeAutomationDeviceValueChanged import HomeAutomationDeviceValueChanged
from classes.events.homeAutomationDeviceValueEvents.homeAutomationDeviceValueOperationEvents.homeAutomationDeviceValueConfirmed import HomeAutomationDeviceValueConfirmed
from classes.homeAutomation.homeAutomationDevices.homeAutomationDeviceValues.homeAutomationDeviceValue import HomeAutomationDeviceValue
from classes.scenarios.scenarioTriggers.scenarioTrigger import *
from classes.tools.homeAutomationTools.homeAutomationDeviceTool import HomeAutomationDeviceTool
from classes.tools.scenarioTools.scenarioTool import ScenarioTool

"""basic values"""
BASIC_DESCRIPTION = "instance of device scenario trigger"
BASIC_CLASS_DESCRIPTION = "class which describes a trigger of a scenario which looks at the devices"

class DeviceScenarioTrigger(ScenarioTrigger):
    """
        class which describes a trigger of a scenario: a device changes (motion detected, button pressed, temperature too high, door opened...)

            the scenario is launched when the content BECOMES the awaited one: a temperature which goes from 26 to 27 does not launch again "higher than 25"
            (a button is different: each press launches the scenario)

            a content which is secret never launches a scenario: it is not in the events

            example, a motion in the corridor:
                trigger = DeviceScenarioTrigger(deviceScenarioTriggerTargetType="place", deviceScenarioTriggerTargetId=corridor.placeId, deviceScenarioTriggerValueKey="detected", readOnly=False)

            example, a short press on the first button of a remote control:
                trigger = DeviceScenarioTrigger(deviceScenarioTriggerTargetId=remote.uuid, deviceScenarioTriggerValueKey="button1", deviceScenarioTriggerValueContent="shortPress", readOnly=False)

            heritage:
                MainClass
                ScenarioTrigger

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

                scenarioTriggerName: str

                deviceScenarioTriggerTargetType: str
                deviceScenarioTriggerTargetId: str
                deviceScenarioTriggerRole: str
                deviceScenarioTriggerValueKey: str
                deviceScenarioTriggerComparison: str
                deviceScenarioTriggerValueContent: any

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

                scenario trigger informations:
                    scenarioTriggerName: name of the trigger, chosen by the user, "" if it is unknown (str)

                device informations:
                    deviceScenarioTriggerTargetType: what is watched (str: device, place, domicile)
                    deviceScenarioTriggerTargetId: uuid of the device, id of the place or id of the domicile, "" with domicile for all the devices of the manager (str)
                    deviceScenarioTriggerRole: role of the watched devices, "" for all the roles, ignored if the target is a device (str)
                    deviceScenarioTriggerValueKey: key of the watched value (str, example: "on", "detected", "measure", "button1")
                    deviceScenarioTriggerComparison: comparison between the content of the device and the awaited one (str: any, equal, different, lower, higher)
                    deviceScenarioTriggerValueContent: awaited content, ignored with any (bool, int, float or str)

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
                    get_hidden_attributes_names: method used for get the names of the attributes which are never written in an event (return: list(str))
                    __init_from_dict__: method used for initialize the class from a dict, written in MainClass (return: DeviceScenarioTrigger)
                    __init_from_json__: method used for initialize the class from json value, written in MainClass (return: DeviceScenarioTrigger)
                    __init_from_bytes__: method used for initialize the class from bytes value, written in MainClass (return: DeviceScenarioTrigger)

                check methods:
                    check_deviceScenarioTriggerTargetType_conformity: method used for check the conformity of the deviceScenarioTriggerTargetType attribute (return: bool)
                    check_deviceScenarioTriggerTargetId_conformity: method used for check the conformity of the deviceScenarioTriggerTargetId attribute (return: bool)
                    check_deviceScenarioTriggerRole_conformity: method used for check the conformity of the deviceScenarioTriggerRole attribute (return: bool)
                    check_deviceScenarioTriggerValueKey_conformity: method used for check the conformity of the deviceScenarioTriggerValueKey attribute (return: bool)
                    check_deviceScenarioTriggerComparison_conformity: method used for check the conformity of the deviceScenarioTriggerComparison attribute (return: bool)
                    check_deviceScenarioTriggerValueContent_conformity: method used for check the conformity of the deviceScenarioTriggerValueContent attribute (return: bool)
                    check_attributes_conformity: method used for check the conformity of all attributes of the class (return: bool)

                trigger methods:
                    is_triggered: method used for know if the event of a device must launch the scenario (return: bool)
                    is_target: method used for know if a device is watched (return: bool)

                update methods:
                    update: method used for update the class from a dict: the keys are the names of the attributes, the unknown keys are ignored (return: bool)

                trans type methods:
                    to_dict: method used for trans type the class in dict (return: dict ({} if the class is not conform))
                    from_dict: method used for set the class from dict, the class does not change if a data is bad (return: bool)

                base methods:
                    __str__: method used for get the text of the class (return: str (NOT_CONFORM_TEXT if the class is not conform))
    """

    def __init__(self, deviceScenarioTriggerTargetType: str = SCENARIO_TARGET_DEVICE, deviceScenarioTriggerTargetId: str = "", deviceScenarioTriggerRole: str = "", deviceScenarioTriggerValueKey: str = HOME_AUTOMATION_VALUE_ON, deviceScenarioTriggerComparison: str = SCENARIO_COMPARISON_EQUAL, deviceScenarioTriggerValueContent = True, scenarioTriggerName: str = "", id: int = 0, readOnly: bool = True, classType: str = "DeviceScenarioTrigger", description: str = BASIC_DESCRIPTION, extraData: dict = None, classId: int = 0, classLevel: int = 0, classCode: int = 0, className: str = "DeviceScenarioTrigger", isActive: bool = True, instanceVersion: int = 1, classDescription: str = BASIC_CLASS_DESCRIPTION, tags: list = None, sourceName: str = BASIC_SOURCE_NAME, timeToLive: int = 0, priority: int = 0):
        try:
            ScenarioTrigger.__init__(self,
                                     scenarioTriggerName=scenarioTriggerName,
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

            if deviceScenarioTriggerTargetType in SCENARIO_TARGETS:
                if deviceScenarioTriggerTargetId == "" or self.check_name_conformity(deviceScenarioTriggerTargetId):
                    if deviceScenarioTriggerRole == "" or self.check_name_conformity(deviceScenarioTriggerRole):
                        if HomeAutomationDeviceValue.check_key_conformity(deviceScenarioTriggerValueKey):
                            if deviceScenarioTriggerComparison in SCENARIO_COMPARISONS:
                                if HomeAutomationDeviceValue.check_value_type_conformity(deviceScenarioTriggerValueContent):
                                    self._deviceScenarioTriggerTargetType = deviceScenarioTriggerTargetType
                                    self._deviceScenarioTriggerTargetId = deviceScenarioTriggerTargetId
                                    self._deviceScenarioTriggerRole = deviceScenarioTriggerRole
                                    self._deviceScenarioTriggerValueKey = deviceScenarioTriggerValueKey
                                    self._deviceScenarioTriggerComparison = deviceScenarioTriggerComparison
                                    self._deviceScenarioTriggerValueContent = deviceScenarioTriggerValueContent
                                else:
                                    raise TypeError("deviceScenarioTriggerValueContent must be a bool, a number or a short text")
                            else:
                                raise TypeError("deviceScenarioTriggerComparison must be any, equal, different, lower or higher")
                        else:
                            raise TypeError("deviceScenarioTriggerValueKey must be the key of a value of a device")
                    else:
                        raise TypeError("deviceScenarioTriggerRole must be a short text without invisible character")
                else:
                    raise TypeError("deviceScenarioTriggerTargetId must be a short text without invisible character")
            else:
                raise TypeError("deviceScenarioTriggerTargetType must be device, place or domicile")

        except Exception as error:
            raise error

    ###static methods###
    @staticmethod
    def get_hidden_attributes_names():
        """
            method used for get the names of the attributes which are never written in an event: the content can be private

                return:
                    list(str)
        """
        return ScenarioTrigger.get_hidden_attributes_names() + ["deviceScenarioTriggerValueContent"]

    ###Properties###
    @property
    def deviceScenarioTriggerTargetType(self):
        return self._deviceScenarioTriggerTargetType

    @deviceScenarioTriggerTargetType.setter
    def deviceScenarioTriggerTargetType(self, value):
        if self.readOnly == False:
            if value in SCENARIO_TARGETS:
                self._deviceScenarioTriggerTargetType = value
                self.update_update_informations()
            else:
                raise TypeError("deviceScenarioTriggerTargetType must be device, place or domicile")
        else:
            raise PermissionError("readOnly class")

    @property
    def deviceScenarioTriggerTargetId(self):
        return self._deviceScenarioTriggerTargetId

    @deviceScenarioTriggerTargetId.setter
    def deviceScenarioTriggerTargetId(self, value):
        if self.readOnly == False:
            if value == "" or self.check_name_conformity(value):
                self._deviceScenarioTriggerTargetId = value
                self.update_update_informations()
            else:
                raise TypeError("deviceScenarioTriggerTargetId must be a short text without invisible character")
        else:
            raise PermissionError("readOnly class")

    @property
    def deviceScenarioTriggerRole(self):
        return self._deviceScenarioTriggerRole

    @deviceScenarioTriggerRole.setter
    def deviceScenarioTriggerRole(self, value):
        if self.readOnly == False:
            if value == "" or self.check_name_conformity(value):
                self._deviceScenarioTriggerRole = value
                self.update_update_informations()
            else:
                raise TypeError("deviceScenarioTriggerRole must be a short text without invisible character")
        else:
            raise PermissionError("readOnly class")

    @property
    def deviceScenarioTriggerValueKey(self):
        return self._deviceScenarioTriggerValueKey

    @deviceScenarioTriggerValueKey.setter
    def deviceScenarioTriggerValueKey(self, value):
        if self.readOnly == False:
            if HomeAutomationDeviceValue.check_key_conformity(value):
                self._deviceScenarioTriggerValueKey = value
                self.update_update_informations()
            else:
                raise TypeError("deviceScenarioTriggerValueKey must be the key of a value of a device")
        else:
            raise PermissionError("readOnly class")

    @property
    def deviceScenarioTriggerComparison(self):
        return self._deviceScenarioTriggerComparison

    @deviceScenarioTriggerComparison.setter
    def deviceScenarioTriggerComparison(self, value):
        if self.readOnly == False:
            if value in SCENARIO_COMPARISONS:
                self._deviceScenarioTriggerComparison = value
                self.update_update_informations()
            else:
                raise TypeError("deviceScenarioTriggerComparison must be any, equal, different, lower or higher")
        else:
            raise PermissionError("readOnly class")

    @property
    def deviceScenarioTriggerValueContent(self):
        return self._deviceScenarioTriggerValueContent

    @deviceScenarioTriggerValueContent.setter
    def deviceScenarioTriggerValueContent(self, value):
        if self.readOnly == False:
            if HomeAutomationDeviceValue.check_value_type_conformity(value):
                self._deviceScenarioTriggerValueContent = value
                self.update_update_informations()
            else:
                raise TypeError("deviceScenarioTriggerValueContent must be a bool, a number or a short text")
        else:
            raise PermissionError("readOnly class")

    ###methods###
    """check methods"""
    def check_deviceScenarioTriggerTargetType_conformity(self):
        """
            method used for check the deviceScenarioTriggerTargetType attribute conformity

                return:
                    bool
        """
        deviceScenarioTriggerTargetTypeIsConform = False

        if self.deviceScenarioTriggerTargetType in SCENARIO_TARGETS:
            deviceScenarioTriggerTargetTypeIsConform = True

        return deviceScenarioTriggerTargetTypeIsConform

    def check_deviceScenarioTriggerTargetId_conformity(self):
        """
            method used for check the deviceScenarioTriggerTargetId attribute conformity

                return:
                    bool
        """
        deviceScenarioTriggerTargetIdIsConform = False

        if self.deviceScenarioTriggerTargetId == "" or self.check_name_conformity(self.deviceScenarioTriggerTargetId):
            deviceScenarioTriggerTargetIdIsConform = True

        return deviceScenarioTriggerTargetIdIsConform

    def check_deviceScenarioTriggerRole_conformity(self):
        """
            method used for check the deviceScenarioTriggerRole attribute conformity

                return:
                    bool
        """
        deviceScenarioTriggerRoleIsConform = False

        if self.deviceScenarioTriggerRole == "" or self.check_name_conformity(self.deviceScenarioTriggerRole):
            deviceScenarioTriggerRoleIsConform = True

        return deviceScenarioTriggerRoleIsConform

    def check_deviceScenarioTriggerValueKey_conformity(self):
        """
            method used for check the deviceScenarioTriggerValueKey attribute conformity

                return:
                    bool
        """
        deviceScenarioTriggerValueKeyIsConform = False

        if HomeAutomationDeviceValue.check_key_conformity(self.deviceScenarioTriggerValueKey):
            deviceScenarioTriggerValueKeyIsConform = True

        return deviceScenarioTriggerValueKeyIsConform

    def check_deviceScenarioTriggerComparison_conformity(self):
        """
            method used for check the deviceScenarioTriggerComparison attribute conformity

                return:
                    bool
        """
        deviceScenarioTriggerComparisonIsConform = False

        if self.deviceScenarioTriggerComparison in SCENARIO_COMPARISONS:
            deviceScenarioTriggerComparisonIsConform = True

        return deviceScenarioTriggerComparisonIsConform

    def check_deviceScenarioTriggerValueContent_conformity(self):
        """
            method used for check the deviceScenarioTriggerValueContent attribute conformity

                return:
                    bool
        """
        deviceScenarioTriggerValueContentIsConform = False

        if HomeAutomationDeviceValue.check_value_type_conformity(self.deviceScenarioTriggerValueContent):
            deviceScenarioTriggerValueContentIsConform = True

        return deviceScenarioTriggerValueContentIsConform

    def check_attributes_conformity(self):
        """
            method used for check the conformity of all attributes of the class

                return:
                    bool
        """
        attributesAreConform = False

        if ScenarioTrigger.check_attributes_conformity(self):
            if (self.check_deviceScenarioTriggerTargetType_conformity()
                    and self.check_deviceScenarioTriggerTargetId_conformity()
                    and self.check_deviceScenarioTriggerRole_conformity()
                    and self.check_deviceScenarioTriggerValueKey_conformity()
                    and self.check_deviceScenarioTriggerComparison_conformity()
                    and self.check_deviceScenarioTriggerValueContent_conformity()):
                attributesAreConform = True

        return attributesAreConform

    """trigger methods"""
    def is_triggered(self, event, programManagers):
        """
            method used for know if the event of a device must launch the scenario

                return:
                    bool
        """
        deviceManager = programManagers.get(HOME_AUTOMATION_DEVICE_MANAGER)
        triggered = False

        if deviceManager is not None:
            if isinstance(event, HomeAutomationDeviceButtonPressed):
                # the event of a button contains its gesture
                if event.homeAutomationDeviceValueKey == self.deviceScenarioTriggerValueKey and self.is_target(deviceManager.get_device(event.targetClassUuid)):
                    triggered = ScenarioTool.compare_contents(event.subEvent, self.deviceScenarioTriggerComparison, self.deviceScenarioTriggerValueContent)

            elif isinstance(event, (HomeAutomationDeviceValueChanged, HomeAutomationDeviceValueConfirmed)):
                if event.targetHomeAutomationDeviceValueKey == self.deviceScenarioTriggerValueKey and event.newValue is not None:
                    device = deviceManager.get_device(event.targetHomeAutomationDeviceUuid)

                    # a button also gives HomeAutomationDeviceButtonPressed: it must not launch the scenario twice
                    if self.is_target(device) and device.is_momentary_value(self.deviceScenarioTriggerValueKey) == False:
                        triggered = ScenarioTool.compare_contents(event.newValue, self.deviceScenarioTriggerComparison, self.deviceScenarioTriggerValueContent)

                        # the content was already the awaited one: nothing new
                        if self.deviceScenarioTriggerComparison == SCENARIO_COMPARISON_ANY:
                            triggered = event.newValue != event.oldValue
                        elif triggered and event.oldValue is not None:
                            triggered = ScenarioTool.compare_contents(event.oldValue, self.deviceScenarioTriggerComparison, self.deviceScenarioTriggerValueContent) == False

        return triggered

    def is_target(self, device):
        """
            method used for know if a device is watched

                return:
                    bool (False if the device is None)
        """
        return HomeAutomationDeviceTool.is_device_in_target(device, self.deviceScenarioTriggerTargetType, self.deviceScenarioTriggerTargetId, self.deviceScenarioTriggerRole)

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
                    if key == "deviceScenarioTriggerTargetType":
                        self.deviceScenarioTriggerTargetType = updateData[key]
                        success = True

                    elif key == "deviceScenarioTriggerTargetId":
                        self.deviceScenarioTriggerTargetId = updateData[key]
                        success = True

                    elif key == "deviceScenarioTriggerRole":
                        self.deviceScenarioTriggerRole = updateData[key]
                        success = True

                    elif key == "deviceScenarioTriggerValueKey":
                        self.deviceScenarioTriggerValueKey = updateData[key]
                        success = True

                    elif key == "deviceScenarioTriggerComparison":
                        self.deviceScenarioTriggerComparison = updateData[key]
                        success = True

                    elif key == "deviceScenarioTriggerValueContent":
                        self.deviceScenarioTriggerValueContent = updateData[key]
                        success = True

                    else:
                        pass

                # the mother updates its own attributes
                if ScenarioTrigger.update(self, updateData):
                    success = True

        return success

    """trans type methods"""
    def to_dict(self, excludeChecksum: bool = False):
        """
            method used for trans type the class in dict

                return:
                    dict ({} if the class is not conform)
        """
        superData = False
        data = {}

        if self.check_conformity():
            superData = ScenarioTrigger.to_dict(self, excludeChecksum)

            if self.check_attribute_type_conformity(superData, dict):
                data = {
                    'deviceScenarioTriggerTargetType': self.deviceScenarioTriggerTargetType,
                    'deviceScenarioTriggerTargetId': self.deviceScenarioTriggerTargetId,
                    'deviceScenarioTriggerRole': self.deviceScenarioTriggerRole,
                    'deviceScenarioTriggerValueKey': self.deviceScenarioTriggerValueKey,
                    'deviceScenarioTriggerComparison': self.deviceScenarioTriggerComparison,
                    'deviceScenarioTriggerValueContent': self.deviceScenarioTriggerValueContent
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
            if self.readOnly == False:
                # if a data is bad, the class takes back these values
                backup = self.__dict__.copy()

                try:
                    self.deviceScenarioTriggerTargetType = data['deviceScenarioTriggerTargetType']
                    self.deviceScenarioTriggerTargetId = data['deviceScenarioTriggerTargetId']
                    self.deviceScenarioTriggerRole = data['deviceScenarioTriggerRole']
                    self.deviceScenarioTriggerValueKey = data['deviceScenarioTriggerValueKey']
                    self.deviceScenarioTriggerComparison = data['deviceScenarioTriggerComparison']
                    self.deviceScenarioTriggerValueContent = data['deviceScenarioTriggerValueContent']

                    if ScenarioTrigger.from_dict(self, data):
                        success = True

                except Exception as error:
                    success = False

                if not success:
                    self.__dict__.update(backup)

        return success

    """base methods"""
    def __str__(self):
        """
            method used for get the text of the class

                return:
                    str (NOT_CONFORM_TEXT if the class is not conform)
        """
        if self.check_conformity():
            return (f"{ScenarioTrigger.__str__(self)}\
                deviceScenarioTriggerTargetType: {self.deviceScenarioTriggerTargetType}\n\
                deviceScenarioTriggerTargetId: {self.deviceScenarioTriggerTargetId}\n\
                deviceScenarioTriggerRole: {self.deviceScenarioTriggerRole}\n\
                deviceScenarioTriggerValueKey: {self.deviceScenarioTriggerValueKey}\n\
                deviceScenarioTriggerComparison: {self.deviceScenarioTriggerComparison}\n\
                deviceScenarioTriggerValueContent: {self.deviceScenarioTriggerValueContent}\n")
        else:
            return NOT_CONFORM_TEXT