"""core imports"""
from globalValues import HOME_AUTOMATION_ROLES_RIGHTS
from globalValues import USER_RIGHT_CONTROL_DEVICES
from globalValues import USER_RIGHTS_OF_CONTROL
from globalValues import HOME_AUTOMATION_DEVICE_MANAGER
from globalValues import HOME_AUTOMATION_ROLE_LIGHTING
from globalValues import HOME_AUTOMATION_VALUE_ON
from globalValues import SCENARIO_FAILURE_DEVICE_NOT_FOUND
from globalValues import SCENARIO_FAILURE_DEVICE_NOT_REACHABLE
from globalValues import SCENARIO_FAILURE_NO_DEVICE_MANAGER
from globalValues import SCENARIO_FAILURE_ORDER_REFUSED
from globalValues import SCENARIO_TARGET_DEVICE
from globalValues import SCENARIO_TARGET_DOMICILE
from globalValues import SCENARIO_TARGET_PLACE
from globalValues import SCENARIO_TARGETS
from classes.homeAutomation.homeAutomationDevices.homeAutomationDevice import HomeAutomationDevice
from classes.homeAutomation.homeAutomationDevices.homeAutomationDeviceValues.homeAutomationDeviceValue import HomeAutomationDeviceValue
from classes.scenarios.scenarioActions.scenarioAction import *

"""basic values"""
BASIC_DESCRIPTION = "instance of device scenario action"
BASIC_CLASS_DESCRIPTION = "class which describes an order given to a device, to a place or to the domicile by a scenario"

class DeviceScenarioAction(ScenarioAction):
    """
        class which describes an order given by a scenario: turn on, turn off, change the brightness or the color...

            the order is asked to the HomeAutomationDeviceManager, like an order of the user
            if a device does not answer, the other devices of the target still receive the order

            a place or the domicile: only the devices of the chosen role which have the value receive the order, the disabled ones are ignored
            (by default only the lights: "turn off everything" must not cut the fridge, and "turn on everything" must not open the doors)

            example, all the lights of the kitchen at 20 %:
                action = DeviceScenarioAction(deviceScenarioActionTargetType="place", deviceScenarioActionTargetId=kitchen.placeId, deviceScenarioActionValueKey="brightness", deviceScenarioActionValueContent=20, readOnly=False)

            security:
                the content can be private (code of a door...): it is never in the text of the class, in a failure or in an event
                it is in to_dict: the scenarios must be saved in an encrypted file

            heritage:
                MainClass
                ScenarioAction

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

                scenarioActionName: str

                deviceScenarioActionTargetType: str
                deviceScenarioActionTargetId: str
                deviceScenarioActionRole: str
                deviceScenarioActionValueKey: str
                deviceScenarioActionValueContent: any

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

                scenario action informations:
                    scenarioActionName: name of the action, chosen by the user, "" if it is unknown (str)

                order informations:
                    deviceScenarioActionTargetType: what receives the order (str: device, place, domicile)
                    deviceScenarioActionTargetId: uuid of the device, id of the place or id of the domicile, "" with domicile for all the devices of the manager (str)
                    deviceScenarioActionRole: role of the devices which receive the order, "" for all the roles, ignored if the target is a device (str)
                    deviceScenarioActionValueKey: key of the value to change (str, example: "on", "brightness", "color")
                    deviceScenarioActionValueContent: content asked (bool, int, float or str)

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
                    __init_from_dict__: method used for initialize the class from a dict, written in MainClass (return: DeviceScenarioAction)
                    __init_from_json__: method used for initialize the class from json value, written in MainClass (return: DeviceScenarioAction)
                    __init_from_bytes__: method used for initialize the class from bytes value, written in MainClass (return: DeviceScenarioAction)

                check methods:
                    check_deviceScenarioActionTargetType_conformity: method used for check the conformity of the deviceScenarioActionTargetType attribute (return: bool)
                    check_deviceScenarioActionTargetId_conformity: method used for check the conformity of the deviceScenarioActionTargetId attribute (return: bool)
                    check_deviceScenarioActionRole_conformity: method used for check the conformity of the deviceScenarioActionRole attribute (return: bool)
                    check_deviceScenarioActionValueKey_conformity: method used for check the conformity of the deviceScenarioActionValueKey attribute (return: bool)
                    check_deviceScenarioActionValueContent_conformity: method used for check the conformity of the deviceScenarioActionValueContent attribute (return: bool)
                    check_attributes_conformity: method used for check the conformity of all attributes of the class (return: bool)

                target methods:
                    is_target: method used for know if a device of a place or of the domicile must receive the order (return: bool)
                    get_target_devices: method used for get the devices which must receive the order (return: list(HomeAutomationDevice))

                rights methods:
                    get_needed_rights: method used for get the rights that a user needs for write or launch this action by hand: the ones of its devices (return: list(str))

                execution methods:
                    execute: method used for give the order to each device (return: list(dict) ([] if all the orders are accepted))

                update methods:
                    update: method used for update the class from a dict: the keys are the names of the attributes, the unknown keys are ignored (return: bool)

                trans type methods:
                    to_dict: method used for trans type the class in dict (return: dict ({} if the class is not conform))
                    from_dict: method used for set the class from dict, the class does not change if a data is bad (return: bool)

                base methods:
                    __str__: method used for get the text of the class (return: str (NOT_CONFORM_TEXT if the class is not conform))
    """

    def __init__(self, deviceScenarioActionTargetType: str = SCENARIO_TARGET_DEVICE, deviceScenarioActionTargetId: str = "", deviceScenarioActionRole: str = HOME_AUTOMATION_ROLE_LIGHTING, deviceScenarioActionValueKey: str = HOME_AUTOMATION_VALUE_ON, deviceScenarioActionValueContent = True, scenarioActionName: str = "", id: int = 0, readOnly: bool = True, classType: str = "DeviceScenarioAction", description: str = BASIC_DESCRIPTION, extraData: dict = None, classId: int = 0, classLevel: int = 0, classCode: int = 0, className: str = "DeviceScenarioAction", isActive: bool = True, instanceVersion: int = 1, classDescription: str = BASIC_CLASS_DESCRIPTION, tags: list = None, sourceName: str = BASIC_SOURCE_NAME, timeToLive: int = 0, priority: int = 0):
        try:
            ScenarioAction.__init__(self,
                                    scenarioActionName=scenarioActionName,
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

            if deviceScenarioActionTargetType in SCENARIO_TARGETS:
                if deviceScenarioActionTargetId == "" or self.check_name_conformity(deviceScenarioActionTargetId):
                    if deviceScenarioActionRole == "" or self.check_name_conformity(deviceScenarioActionRole):
                        if HomeAutomationDeviceValue.check_key_conformity(deviceScenarioActionValueKey):
                            if HomeAutomationDeviceValue.check_value_type_conformity(deviceScenarioActionValueContent):
                                self._deviceScenarioActionTargetType = deviceScenarioActionTargetType
                                self._deviceScenarioActionTargetId = deviceScenarioActionTargetId
                                self._deviceScenarioActionRole = deviceScenarioActionRole
                                self._deviceScenarioActionValueKey = deviceScenarioActionValueKey
                                self._deviceScenarioActionValueContent = deviceScenarioActionValueContent
                            else:
                                raise TypeError("deviceScenarioActionValueContent must be a bool, a number or a short text")
                        else:
                            raise TypeError("deviceScenarioActionValueKey must be the key of a value of a device")
                    else:
                        raise TypeError("deviceScenarioActionRole must be a short text without invisible character")
                else:
                    raise TypeError("deviceScenarioActionTargetId must be a short text without invisible character")
            else:
                raise TypeError("deviceScenarioActionTargetType must be device, place or domicile")

        except Exception as error:
            raise error

    ###static methods###
    @staticmethod
    def get_hidden_attributes_names():
        """
            method used for get the names of the attributes which are never written in an event: the content can be the code of a door

                return:
                    list(str)
        """
        return ScenarioAction.get_hidden_attributes_names() + ["deviceScenarioActionValueContent"]

    ###Properties###
    @property
    def deviceScenarioActionTargetType(self):
        return self._deviceScenarioActionTargetType

    @deviceScenarioActionTargetType.setter
    def deviceScenarioActionTargetType(self, value):
        if self.readOnly == False:
            if value in SCENARIO_TARGETS:
                self._deviceScenarioActionTargetType = value
                self.update_update_informations()
            else:
                raise TypeError("deviceScenarioActionTargetType must be device, place or domicile")
        else:
            raise PermissionError("readOnly class")

    @property
    def deviceScenarioActionTargetId(self):
        return self._deviceScenarioActionTargetId

    @deviceScenarioActionTargetId.setter
    def deviceScenarioActionTargetId(self, value):
        if self.readOnly == False:
            if value == "" or self.check_name_conformity(value):
                self._deviceScenarioActionTargetId = value
                self.update_update_informations()
            else:
                raise TypeError("deviceScenarioActionTargetId must be a short text without invisible character")
        else:
            raise PermissionError("readOnly class")

    @property
    def deviceScenarioActionRole(self):
        return self._deviceScenarioActionRole

    @deviceScenarioActionRole.setter
    def deviceScenarioActionRole(self, value):
        if self.readOnly == False:
            if value == "" or self.check_name_conformity(value):
                self._deviceScenarioActionRole = value
                self.update_update_informations()
            else:
                raise TypeError("deviceScenarioActionRole must be a short text without invisible character")
        else:
            raise PermissionError("readOnly class")

    @property
    def deviceScenarioActionValueKey(self):
        return self._deviceScenarioActionValueKey

    @deviceScenarioActionValueKey.setter
    def deviceScenarioActionValueKey(self, value):
        if self.readOnly == False:
            if HomeAutomationDeviceValue.check_key_conformity(value):
                self._deviceScenarioActionValueKey = value
                self.update_update_informations()
            else:
                raise TypeError("deviceScenarioActionValueKey must be the key of a value of a device")
        else:
            raise PermissionError("readOnly class")

    @property
    def deviceScenarioActionValueContent(self):
        return self._deviceScenarioActionValueContent

    @deviceScenarioActionValueContent.setter
    def deviceScenarioActionValueContent(self, value):
        if self.readOnly == False:
            if HomeAutomationDeviceValue.check_value_type_conformity(value):
                self._deviceScenarioActionValueContent = value
                self.update_update_informations()
            else:
                raise TypeError("deviceScenarioActionValueContent must be a bool, a number or a short text")
        else:
            raise PermissionError("readOnly class")

    ###methods###
    """check methods"""
    def check_deviceScenarioActionTargetType_conformity(self):
        """
            method used for check the deviceScenarioActionTargetType attribute conformity

                return:
                    bool
        """
        deviceScenarioActionTargetTypeIsConform = False

        if self.deviceScenarioActionTargetType in SCENARIO_TARGETS:
            deviceScenarioActionTargetTypeIsConform = True

        return deviceScenarioActionTargetTypeIsConform

    def check_deviceScenarioActionTargetId_conformity(self):
        """
            method used for check the deviceScenarioActionTargetId attribute conformity

                return:
                    bool
        """
        deviceScenarioActionTargetIdIsConform = False

        if self.deviceScenarioActionTargetId == "" or self.check_name_conformity(self.deviceScenarioActionTargetId):
            deviceScenarioActionTargetIdIsConform = True

        return deviceScenarioActionTargetIdIsConform

    def check_deviceScenarioActionRole_conformity(self):
        """
            method used for check the deviceScenarioActionRole attribute conformity

                return:
                    bool
        """
        deviceScenarioActionRoleIsConform = False

        if self.deviceScenarioActionRole == "" or self.check_name_conformity(self.deviceScenarioActionRole):
            deviceScenarioActionRoleIsConform = True

        return deviceScenarioActionRoleIsConform

    def check_deviceScenarioActionValueKey_conformity(self):
        """
            method used for check the deviceScenarioActionValueKey attribute conformity

                return:
                    bool
        """
        deviceScenarioActionValueKeyIsConform = False

        if HomeAutomationDeviceValue.check_key_conformity(self.deviceScenarioActionValueKey):
            deviceScenarioActionValueKeyIsConform = True

        return deviceScenarioActionValueKeyIsConform

    def check_deviceScenarioActionValueContent_conformity(self):
        """
            method used for check the deviceScenarioActionValueContent attribute conformity

                return:
                    bool
        """
        deviceScenarioActionValueContentIsConform = False

        if HomeAutomationDeviceValue.check_value_type_conformity(self.deviceScenarioActionValueContent):
            deviceScenarioActionValueContentIsConform = True

        return deviceScenarioActionValueContentIsConform

    def check_attributes_conformity(self):
        """
            method used for check the conformity of all attributes of the class

                return:
                    bool
        """
        attributesAreConform = False

        if ScenarioAction.check_attributes_conformity(self):
            if (self.check_deviceScenarioActionTargetType_conformity()
                    and self.check_deviceScenarioActionTargetId_conformity()
                    and self.check_deviceScenarioActionRole_conformity()
                    and self.check_deviceScenarioActionValueKey_conformity()
                    and self.check_deviceScenarioActionValueContent_conformity()):
                attributesAreConform = True

        return attributesAreConform

    """target methods"""
    def is_target(self, device: HomeAutomationDevice):
        """
            method used for know if a device of a place or of the domicile must receive the order: good place, good role, and a value which can be changed

                return:
                    bool
        """
        deviceIsTarget = False
        value = device.get_value(self.deviceScenarioActionValueKey)

        if value is not None and value.homeAutomationDeviceValueIsWritable:
            if self.deviceScenarioActionRole == "" or device.has_role(self.deviceScenarioActionRole):
                if self.deviceScenarioActionTargetType == SCENARIO_TARGET_PLACE:
                    # "": the devices without place are not a place
                    deviceIsTarget = self.deviceScenarioActionTargetId != "" and device.homeAutomationDevicePlaceId == self.deviceScenarioActionTargetId

                elif self.deviceScenarioActionTargetType == SCENARIO_TARGET_DOMICILE:
                    deviceIsTarget = self.deviceScenarioActionTargetId == "" or device.homeAutomationDeviceDomicileId == self.deviceScenarioActionTargetId

        return deviceIsTarget

    def get_target_devices(self, deviceManager):
        """
            method used for get the devices which must receive the order, now: a lamp added in the kitchen is found without change of the scenario

                return:
                    list(HomeAutomationDevice) ([] if there is none)
        """
        devices = []

        if self.deviceScenarioActionTargetType == SCENARIO_TARGET_DEVICE:
            device = deviceManager.get_device(self.deviceScenarioActionTargetId)

            if device is not None:
                devices.append(device)
        else:
            for device in deviceManager.get_devices_and_parts():
                if self.is_target(device) and deviceManager.is_device_active(device):
                    devices.append(device)

        return devices

    """rights methods"""
    def get_needed_rights(self, programManagers: dict):
        """
            method used for get the rights that a user needs for write or launch this action by hand: the ones of its devices
            (place or domicile: a device can be added later, the right of the role is needed too. Without role, the order can touch everything: it needs all the rights of control)

                return:
                    list(str) (all the rights of control if the device is unknown: nobody can know what it does)
        """
        deviceManager = programManagers.get(HOME_AUTOMATION_DEVICE_MANAGER)
        rights = []

        if deviceManager is not None:
            rights = [device.get_control_right() for device in self.get_target_devices(deviceManager)]

        if self.deviceScenarioActionTargetType != SCENARIO_TARGET_DEVICE and self.deviceScenarioActionRole != "":
            rights.append(HOME_AUTOMATION_ROLES_RIGHTS.get(self.deviceScenarioActionRole, USER_RIGHT_CONTROL_DEVICES))
        elif self.deviceScenarioActionTargetType != SCENARIO_TARGET_DEVICE or rights == []:
            rights += USER_RIGHTS_OF_CONTROL

        # dict: each right only one time, in the same order
        return list(dict.fromkeys(rights))

    """execution methods"""
    def execute(self, scenario, programManagers):
        """
            method used for give the order to each device: a device which refuses it does not stop the other ones
            (the manager creates the events of each order: accepted, refused, device which does not answer...)

                return:
                    list(dict) ([] if all the orders are accepted)
        """
        deviceManager = programManagers.get(HOME_AUTOMATION_DEVICE_MANAGER)
        failures = []

        if deviceManager is None:
            failures.append(self.create_failure(SCENARIO_FAILURE_NO_DEVICE_MANAGER))
        else:
            devices = self.get_target_devices(deviceManager)

            if devices == []:
                failures.append(self.create_failure(SCENARIO_FAILURE_DEVICE_NOT_FOUND))

            for device in devices:
                if scenario.is_stop_asked():
                    break

                if deviceManager.request_value(device.uuid, self.deviceScenarioActionValueKey, self.deviceScenarioActionValueContent) == False:
                    reason = SCENARIO_FAILURE_ORDER_REFUSED

                    if device.homeAutomationDeviceIsReachable == False:
                        reason = SCENARIO_FAILURE_DEVICE_NOT_REACHABLE

                    failures.append(self.create_failure(reason, device.uuid))

        return failures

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
                    if key == "deviceScenarioActionTargetType":
                        self.deviceScenarioActionTargetType = updateData[key]
                        success = True

                    elif key == "deviceScenarioActionTargetId":
                        self.deviceScenarioActionTargetId = updateData[key]
                        success = True

                    elif key == "deviceScenarioActionRole":
                        self.deviceScenarioActionRole = updateData[key]
                        success = True

                    elif key == "deviceScenarioActionValueKey":
                        self.deviceScenarioActionValueKey = updateData[key]
                        success = True

                    elif key == "deviceScenarioActionValueContent":
                        self.deviceScenarioActionValueContent = updateData[key]
                        success = True

                    else:
                        pass

                # the mother updates its own attributes
                if ScenarioAction.update(self, updateData):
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
            superData = ScenarioAction.to_dict(self, excludeChecksum)

            if self.check_attribute_type_conformity(superData, dict):
                data = {
                    'deviceScenarioActionTargetType': self.deviceScenarioActionTargetType,
                    'deviceScenarioActionTargetId': self.deviceScenarioActionTargetId,
                    'deviceScenarioActionRole': self.deviceScenarioActionRole,
                    'deviceScenarioActionValueKey': self.deviceScenarioActionValueKey,
                    'deviceScenarioActionValueContent': self.deviceScenarioActionValueContent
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
                    self.deviceScenarioActionTargetType = data['deviceScenarioActionTargetType']
                    self.deviceScenarioActionTargetId = data['deviceScenarioActionTargetId']
                    self.deviceScenarioActionRole = data['deviceScenarioActionRole']
                    self.deviceScenarioActionValueKey = data['deviceScenarioActionValueKey']
                    self.deviceScenarioActionValueContent = data['deviceScenarioActionValueContent']

                    if ScenarioAction.from_dict(self, data):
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
            (the content is not written: it can be private)

                return:
                    str (NOT_CONFORM_TEXT if the class is not conform)
        """
        if self.check_conformity():
            return (f"{ScenarioAction.__str__(self)}\
                deviceScenarioActionTargetType: {self.deviceScenarioActionTargetType}\n\
                deviceScenarioActionTargetId: {self.deviceScenarioActionTargetId}\n\
                deviceScenarioActionRole: {self.deviceScenarioActionRole}\n\
                deviceScenarioActionValueKey: {self.deviceScenarioActionValueKey}\n")
        else:
            return NOT_CONFORM_TEXT