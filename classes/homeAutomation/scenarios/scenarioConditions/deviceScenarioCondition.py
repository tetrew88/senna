"""core imports"""
from globalValues import HOME_AUTOMATION_DEVICE_MANAGER
from globalValues import HOME_AUTOMATION_VALUE_ON
from globalValues import SCENARIO_COMPARISON_EQUAL
from globalValues import SCENARIO_CONDITION_COMPARISONS
from globalValues import SCENARIO_TARGET_DEVICE
from globalValues import SCENARIO_TARGETS
from classes.homeAutomation.homeAutomationDevices.homeAutomationDeviceValues.homeAutomationDeviceValue import HomeAutomationDeviceValue
from classes.scenarios.scenarioConditions.scenarioCondition import *
from classes.tools.homeAutomationTools.homeAutomationDeviceTool import HomeAutomationDeviceTool
from classes.tools.scenarioTools.scenarioTool import ScenarioTool

"""basic values"""
BASIC_DESCRIPTION = "instance of device scenario condition"
BASIC_CLASS_DESCRIPTION = "class which describes a condition of a scenario which looks at the devices"

class DeviceScenarioCondition(ScenarioCondition):
    """
        class which describes a condition of a scenario on the devices: lamp off, door closed, temperature lower than 18...

            with a place or the domicile, only one device with the good content is enough
            a device which does not answer, or which is disabled, is ignored: its last content can be false now

            example, only if it is cold in the living room:
                condition = DeviceScenarioCondition(deviceScenarioConditionTargetId=thermometer.uuid, deviceScenarioConditionValueKey="measure", deviceScenarioConditionComparison="lower", deviceScenarioConditionValueContent=18, readOnly=False)

            heritage:
                MainClass
                ScenarioCondition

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

                scenarioConditionName: str

                deviceScenarioConditionTargetType: str
                deviceScenarioConditionTargetId: str
                deviceScenarioConditionRole: str
                deviceScenarioConditionValueKey: str
                deviceScenarioConditionComparison: str
                deviceScenarioConditionValueContent: any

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

                scenario condition informations:
                    scenarioConditionName: name of the condition, chosen by the user, "" if it is unknown (str)

                device informations:
                    deviceScenarioConditionTargetType: what is watched (str: device, place, domicile)
                    deviceScenarioConditionTargetId: uuid of the device, id of the place or id of the domicile, "" with domicile for all the devices of the manager (str)
                    deviceScenarioConditionRole: role of the watched devices, "" for all the roles, ignored if the target is a device (str)
                    deviceScenarioConditionValueKey: key of the watched value (str, example: "on", "detected", "measure", "button1")
                    deviceScenarioConditionComparison: comparison between the content of the device and the awaited one (str: equal, different, lower, higher)
                    deviceScenarioConditionValueContent: awaited content (bool, int, float or str)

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
                    __init_from_dict__: method used for initialize the class from a dict, written in MainClass (return: DeviceScenarioCondition)
                    __init_from_json__: method used for initialize the class from json value, written in MainClass (return: DeviceScenarioCondition)
                    __init_from_bytes__: method used for initialize the class from bytes value, written in MainClass (return: DeviceScenarioCondition)

                check methods:
                    check_deviceScenarioConditionTargetType_conformity: method used for check the conformity of the deviceScenarioConditionTargetType attribute (return: bool)
                    check_deviceScenarioConditionTargetId_conformity: method used for check the conformity of the deviceScenarioConditionTargetId attribute (return: bool)
                    check_deviceScenarioConditionRole_conformity: method used for check the conformity of the deviceScenarioConditionRole attribute (return: bool)
                    check_deviceScenarioConditionValueKey_conformity: method used for check the conformity of the deviceScenarioConditionValueKey attribute (return: bool)
                    check_deviceScenarioConditionComparison_conformity: method used for check the conformity of the deviceScenarioConditionComparison attribute (return: bool)
                    check_deviceScenarioConditionValueContent_conformity: method used for check the conformity of the deviceScenarioConditionValueContent attribute (return: bool)
                    check_attributes_conformity: method used for check the conformity of all attributes of the class (return: bool)

                condition methods:
                    is_fulfilled: method used for know if a watched device has the awaited content now (return: bool)

                update methods:
                    update: method used for update the class from a dict: the keys are the names of the attributes, the unknown keys are ignored (return: bool)

                trans type methods:
                    to_dict: method used for trans type the class in dict (return: dict ({} if the class is not conform))
                    from_dict: method used for set the class from dict, the class does not change if a data is bad (return: bool)

                base methods:
                    __str__: method used for get the text of the class (return: str (NOT_CONFORM_TEXT if the class is not conform))
    """

    def __init__(self, deviceScenarioConditionTargetType: str = SCENARIO_TARGET_DEVICE, deviceScenarioConditionTargetId: str = "", deviceScenarioConditionRole: str = "", deviceScenarioConditionValueKey: str = HOME_AUTOMATION_VALUE_ON, deviceScenarioConditionComparison: str = SCENARIO_COMPARISON_EQUAL, deviceScenarioConditionValueContent = True, scenarioConditionName: str = "", id: int = 0, readOnly: bool = True, classType: str = "DeviceScenarioCondition", description: str = BASIC_DESCRIPTION, extraData: dict = None, classId: int = 0, classLevel: int = 0, classCode: int = 0, className: str = "DeviceScenarioCondition", isActive: bool = True, instanceVersion: int = 1, classDescription: str = BASIC_CLASS_DESCRIPTION, tags: list = None, sourceName: str = BASIC_SOURCE_NAME, timeToLive: int = 0, priority: int = 0):
        try:
            ScenarioCondition.__init__(self,
                                       scenarioConditionName=scenarioConditionName,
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

            if deviceScenarioConditionTargetType in SCENARIO_TARGETS:
                if deviceScenarioConditionTargetId == "" or self.check_name_conformity(deviceScenarioConditionTargetId):
                    if deviceScenarioConditionRole == "" or self.check_name_conformity(deviceScenarioConditionRole):
                        if HomeAutomationDeviceValue.check_key_conformity(deviceScenarioConditionValueKey):
                            if deviceScenarioConditionComparison in SCENARIO_CONDITION_COMPARISONS:
                                if HomeAutomationDeviceValue.check_value_type_conformity(deviceScenarioConditionValueContent):
                                    self._deviceScenarioConditionTargetType = deviceScenarioConditionTargetType
                                    self._deviceScenarioConditionTargetId = deviceScenarioConditionTargetId
                                    self._deviceScenarioConditionRole = deviceScenarioConditionRole
                                    self._deviceScenarioConditionValueKey = deviceScenarioConditionValueKey
                                    self._deviceScenarioConditionComparison = deviceScenarioConditionComparison
                                    self._deviceScenarioConditionValueContent = deviceScenarioConditionValueContent
                                else:
                                    raise TypeError("deviceScenarioConditionValueContent must be a bool, a number or a short text")
                            else:
                                raise TypeError("deviceScenarioConditionComparison must be equal, different, lower or higher")
                        else:
                            raise TypeError("deviceScenarioConditionValueKey must be the key of a value of a device")
                    else:
                        raise TypeError("deviceScenarioConditionRole must be a short text without invisible character")
                else:
                    raise TypeError("deviceScenarioConditionTargetId must be a short text without invisible character")
            else:
                raise TypeError("deviceScenarioConditionTargetType must be device, place or domicile")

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
        return ScenarioCondition.get_hidden_attributes_names() + ["deviceScenarioConditionValueContent"]

    ###Properties###
    @property
    def deviceScenarioConditionTargetType(self):
        return self._deviceScenarioConditionTargetType

    @deviceScenarioConditionTargetType.setter
    def deviceScenarioConditionTargetType(self, value):
        if self.readOnly == False:
            if value in SCENARIO_TARGETS:
                self._deviceScenarioConditionTargetType = value
                self.update_update_informations()
            else:
                raise TypeError("deviceScenarioConditionTargetType must be device, place or domicile")
        else:
            raise PermissionError("readOnly class")

    @property
    def deviceScenarioConditionTargetId(self):
        return self._deviceScenarioConditionTargetId

    @deviceScenarioConditionTargetId.setter
    def deviceScenarioConditionTargetId(self, value):
        if self.readOnly == False:
            if value == "" or self.check_name_conformity(value):
                self._deviceScenarioConditionTargetId = value
                self.update_update_informations()
            else:
                raise TypeError("deviceScenarioConditionTargetId must be a short text without invisible character")
        else:
            raise PermissionError("readOnly class")

    @property
    def deviceScenarioConditionRole(self):
        return self._deviceScenarioConditionRole

    @deviceScenarioConditionRole.setter
    def deviceScenarioConditionRole(self, value):
        if self.readOnly == False:
            if value == "" or self.check_name_conformity(value):
                self._deviceScenarioConditionRole = value
                self.update_update_informations()
            else:
                raise TypeError("deviceScenarioConditionRole must be a short text without invisible character")
        else:
            raise PermissionError("readOnly class")

    @property
    def deviceScenarioConditionValueKey(self):
        return self._deviceScenarioConditionValueKey

    @deviceScenarioConditionValueKey.setter
    def deviceScenarioConditionValueKey(self, value):
        if self.readOnly == False:
            if HomeAutomationDeviceValue.check_key_conformity(value):
                self._deviceScenarioConditionValueKey = value
                self.update_update_informations()
            else:
                raise TypeError("deviceScenarioConditionValueKey must be the key of a value of a device")
        else:
            raise PermissionError("readOnly class")

    @property
    def deviceScenarioConditionComparison(self):
        return self._deviceScenarioConditionComparison

    @deviceScenarioConditionComparison.setter
    def deviceScenarioConditionComparison(self, value):
        if self.readOnly == False:
            if value in SCENARIO_CONDITION_COMPARISONS:
                self._deviceScenarioConditionComparison = value
                self.update_update_informations()
            else:
                raise TypeError("deviceScenarioConditionComparison must be equal, different, lower or higher")
        else:
            raise PermissionError("readOnly class")

    @property
    def deviceScenarioConditionValueContent(self):
        return self._deviceScenarioConditionValueContent

    @deviceScenarioConditionValueContent.setter
    def deviceScenarioConditionValueContent(self, value):
        if self.readOnly == False:
            if HomeAutomationDeviceValue.check_value_type_conformity(value):
                self._deviceScenarioConditionValueContent = value
                self.update_update_informations()
            else:
                raise TypeError("deviceScenarioConditionValueContent must be a bool, a number or a short text")
        else:
            raise PermissionError("readOnly class")

    ###methods###
    """check methods"""
    def check_deviceScenarioConditionTargetType_conformity(self):
        """
            method used for check the deviceScenarioConditionTargetType attribute conformity

                return:
                    bool
        """
        deviceScenarioConditionTargetTypeIsConform = False

        if self.deviceScenarioConditionTargetType in SCENARIO_TARGETS:
            deviceScenarioConditionTargetTypeIsConform = True

        return deviceScenarioConditionTargetTypeIsConform

    def check_deviceScenarioConditionTargetId_conformity(self):
        """
            method used for check the deviceScenarioConditionTargetId attribute conformity

                return:
                    bool
        """
        deviceScenarioConditionTargetIdIsConform = False

        if self.deviceScenarioConditionTargetId == "" or self.check_name_conformity(self.deviceScenarioConditionTargetId):
            deviceScenarioConditionTargetIdIsConform = True

        return deviceScenarioConditionTargetIdIsConform

    def check_deviceScenarioConditionRole_conformity(self):
        """
            method used for check the deviceScenarioConditionRole attribute conformity

                return:
                    bool
        """
        deviceScenarioConditionRoleIsConform = False

        if self.deviceScenarioConditionRole == "" or self.check_name_conformity(self.deviceScenarioConditionRole):
            deviceScenarioConditionRoleIsConform = True

        return deviceScenarioConditionRoleIsConform

    def check_deviceScenarioConditionValueKey_conformity(self):
        """
            method used for check the deviceScenarioConditionValueKey attribute conformity

                return:
                    bool
        """
        deviceScenarioConditionValueKeyIsConform = False

        if HomeAutomationDeviceValue.check_key_conformity(self.deviceScenarioConditionValueKey):
            deviceScenarioConditionValueKeyIsConform = True

        return deviceScenarioConditionValueKeyIsConform

    def check_deviceScenarioConditionComparison_conformity(self):
        """
            method used for check the deviceScenarioConditionComparison attribute conformity

                return:
                    bool
        """
        deviceScenarioConditionComparisonIsConform = False

        if self.deviceScenarioConditionComparison in SCENARIO_CONDITION_COMPARISONS:
            deviceScenarioConditionComparisonIsConform = True

        return deviceScenarioConditionComparisonIsConform

    def check_deviceScenarioConditionValueContent_conformity(self):
        """
            method used for check the deviceScenarioConditionValueContent attribute conformity

                return:
                    bool
        """
        deviceScenarioConditionValueContentIsConform = False

        if HomeAutomationDeviceValue.check_value_type_conformity(self.deviceScenarioConditionValueContent):
            deviceScenarioConditionValueContentIsConform = True

        return deviceScenarioConditionValueContentIsConform

    def check_attributes_conformity(self):
        """
            method used for check the conformity of all attributes of the class

                return:
                    bool
        """
        attributesAreConform = False

        if ScenarioCondition.check_attributes_conformity(self):
            if (self.check_deviceScenarioConditionTargetType_conformity()
                    and self.check_deviceScenarioConditionTargetId_conformity()
                    and self.check_deviceScenarioConditionRole_conformity()
                    and self.check_deviceScenarioConditionValueKey_conformity()
                    and self.check_deviceScenarioConditionComparison_conformity()
                    and self.check_deviceScenarioConditionValueContent_conformity()):
                attributesAreConform = True

        return attributesAreConform

    """condition methods"""
    def is_fulfilled(self, scenario, programManagers):
        """
            method used for know if a watched device has the awaited content now

                return:
                    bool (False if no device answers)
        """
        deviceManager = programManagers.get(HOME_AUTOMATION_DEVICE_MANAGER)
        conditionIsFulfilled = False

        if deviceManager is not None:
            for device in deviceManager.get_devices_and_parts():
                if HomeAutomationDeviceTool.is_device_in_target(device, self.deviceScenarioConditionTargetType, self.deviceScenarioConditionTargetId, self.deviceScenarioConditionRole):
                    value = device.get_value(self.deviceScenarioConditionValueKey)

                    if value is not None and device.homeAutomationDeviceIsReachable and deviceManager.is_device_active(device):
                        if ScenarioTool.compare_contents(value.homeAutomationDeviceValueConfirmed, self.deviceScenarioConditionComparison, self.deviceScenarioConditionValueContent):
                            conditionIsFulfilled = True
                            break

        return conditionIsFulfilled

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
                    if key == "deviceScenarioConditionTargetType":
                        self.deviceScenarioConditionTargetType = updateData[key]
                        success = True

                    elif key == "deviceScenarioConditionTargetId":
                        self.deviceScenarioConditionTargetId = updateData[key]
                        success = True

                    elif key == "deviceScenarioConditionRole":
                        self.deviceScenarioConditionRole = updateData[key]
                        success = True

                    elif key == "deviceScenarioConditionValueKey":
                        self.deviceScenarioConditionValueKey = updateData[key]
                        success = True

                    elif key == "deviceScenarioConditionComparison":
                        self.deviceScenarioConditionComparison = updateData[key]
                        success = True

                    elif key == "deviceScenarioConditionValueContent":
                        self.deviceScenarioConditionValueContent = updateData[key]
                        success = True

                    else:
                        pass

                # the mother updates its own attributes
                if ScenarioCondition.update(self, updateData):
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
            superData = ScenarioCondition.to_dict(self, excludeChecksum)

            if self.check_attribute_type_conformity(superData, dict):
                data = {
                    'deviceScenarioConditionTargetType': self.deviceScenarioConditionTargetType,
                    'deviceScenarioConditionTargetId': self.deviceScenarioConditionTargetId,
                    'deviceScenarioConditionRole': self.deviceScenarioConditionRole,
                    'deviceScenarioConditionValueKey': self.deviceScenarioConditionValueKey,
                    'deviceScenarioConditionComparison': self.deviceScenarioConditionComparison,
                    'deviceScenarioConditionValueContent': self.deviceScenarioConditionValueContent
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
                    self.deviceScenarioConditionTargetType = data['deviceScenarioConditionTargetType']
                    self.deviceScenarioConditionTargetId = data['deviceScenarioConditionTargetId']
                    self.deviceScenarioConditionRole = data['deviceScenarioConditionRole']
                    self.deviceScenarioConditionValueKey = data['deviceScenarioConditionValueKey']
                    self.deviceScenarioConditionComparison = data['deviceScenarioConditionComparison']
                    self.deviceScenarioConditionValueContent = data['deviceScenarioConditionValueContent']

                    if ScenarioCondition.from_dict(self, data):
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
            return (f"{ScenarioCondition.__str__(self)}\
                deviceScenarioConditionTargetType: {self.deviceScenarioConditionTargetType}\n\
                deviceScenarioConditionTargetId: {self.deviceScenarioConditionTargetId}\n\
                deviceScenarioConditionRole: {self.deviceScenarioConditionRole}\n\
                deviceScenarioConditionValueKey: {self.deviceScenarioConditionValueKey}\n\
                deviceScenarioConditionComparison: {self.deviceScenarioConditionComparison}\n\
                deviceScenarioConditionValueContent: {self.deviceScenarioConditionValueContent}\n")
        else:
            return NOT_CONFORM_TEXT