"""extra import"""
import math

"""core imports"""
from globalValues import HOME_AUTOMATION_ANSWER_LIMIT
from globalValues import HOME_AUTOMATION_SILENCE_LIMIT
from globalValues import SCENARIO_TARGET_DEVICE
from globalValues import SCENARIO_TARGET_DOMICILE
from globalValues import SCENARIO_TARGET_PLACE
from classes.homeAutomation.homeAutomationDevices.homeAutomationDevice import HomeAutomationDevice
# devices of the core: a saved device is only found again if its class is imported
from classes.homeAutomation.homeAutomationDevices.controllableDevices.controllableDevice import ControllableDevice
from classes.homeAutomation.homeAutomationDevices.controllableDevices.coverControllers.coverController import CoverController
from classes.homeAutomation.homeAutomationDevices.controllableDevices.lightControllers.ledStrip import LedStrip
from classes.homeAutomation.homeAutomationDevices.controllableDevices.lightControllers.lightBulb import LightBulb
from classes.homeAutomation.homeAutomationDevices.controllableDevices.lightControllers.lightController import LightController
from classes.homeAutomation.homeAutomationDevices.controllableDevices.lightControllers.rgbLightControllers.rgbLedStrip import RgbLedStrip
from classes.homeAutomation.homeAutomationDevices.controllableDevices.lightControllers.rgbLightControllers.rgbLightBulb import RgbLightBulb
from classes.homeAutomation.homeAutomationDevices.controllableDevices.lightControllers.rgbLightControllers.rgbLightController import RgbLightController
from classes.homeAutomation.homeAutomationDevices.controllableDevices.lockControllers.lockController import LockController
from classes.homeAutomation.homeAutomationDevices.controllableDevices.onOffControllableDevice import OnOffControllableDevice
from classes.homeAutomation.homeAutomationDevices.controllableDevices.sirenControllers.sirenController import SirenController
from classes.homeAutomation.homeAutomationDevices.controllableDevices.switches.plug import Plug
from classes.homeAutomation.homeAutomationDevices.controllableDevices.switches.relay import Relay
from classes.homeAutomation.homeAutomationDevices.controllableDevices.switches.switch import Switch
from classes.homeAutomation.homeAutomationDevices.controllableDevices.thermostatControllers.thermostatController import ThermostatController
from classes.homeAutomation.homeAutomationDevices.controllableDevices.valveControllers.valveController import ValveController
from classes.homeAutomation.homeAutomationDevices.multiDevices.multiDevice import MultiDevice
from classes.homeAutomation.homeAutomationDevices.multiDevices.multiSensor import MultiSensor
from classes.homeAutomation.homeAutomationDevices.sensors.binarySensor import BinarySensor
from classes.homeAutomation.homeAutomationDevices.sensors.buttonControllers.buttonController import ButtonController
from classes.homeAutomation.homeAutomationDevices.sensors.buttonControllers.remoteController import RemoteController
from classes.homeAutomation.homeAutomationDevices.sensors.measureSensor import MeasureSensor
from classes.homeAutomation.homeAutomationDevices.sensors.sensor import Sensor
from classes.tools.tool import *

"""basic values"""
BASIC_DESCRIPTION = "instance of home automation device tool"
BASIC_CLASS_DESCRIPTION = "class contained all basic information/functinality of a home automation device tool"

class HomeAutomationDeviceTool(Tool):
    """
        class contained all basic information/functinality of a home automation device tool

            (it answers to simple questions about the devices: it keeps nothing, and it does not know the devices of the domicile, see HomeAutomationDeviceManager)
            (it is also useful to the programs which receive devices from another computer)

            example:
                record = HomeAutomationDeviceTool.get_device_record(lamp)       # dict to save, or to send
                lamp = HomeAutomationDeviceTool.build_device(record)            # the same lamp, in its own class

                HomeAutomationDeviceTool.find_devices(devices, {"homeAutomationDeviceRole": HOME_AUTOMATION_ROLE_LIGHTING, "homeAutomationDevicePlaceId": kitchen.placeId})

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
                    check_filters_conformity: method used for check if a value can be the filters of find_devices (return: bool)
                    have_same_address: method used for know if two devices are the same real device: same program, same protocol and same address (return: bool (False if an address is unknown))
                    get_device_class: method used for get a class of device from its name: HomeAutomationDevice, or one of its daughters (return: class (None if the name is unknown))
                    get_device_classes_names: method used for get the name of the class of a device, then the names of its mothers until HomeAutomationDevice (return: list(str) ([] if it is not a device))
                    get_device_record: method used for get the dict to save for a device: its data and the names of its classes (return: dict ({} if the device is not conform))
                    build_device: method used for build again a device from its record, with the first of its classes which is known (return: HomeAutomationDevice (None if the record is damaged))
                    get_device_parts: method used for get the parts of a device (return: list(HomeAutomationDevice) ([] if it is not a MultiDevice))
                    get_silence_limit: method used for get the duration without sign which is normal for a device: a device which sleeps speaks less often (return: float (in seconds, math.inf: no limit))
                    find_devices: method used for get the devices which have the awaited values (return: list(HomeAutomationDevice) ([] if there is none, or if the filters are not conform))
                    is_device_in_target: method used by the scenarios for know if a device is in a target: a device, a place or the domicile (return: bool)
                    sort_devices: method used for sort devices in the order of the alphabet, for show them (return: list(HomeAutomationDevice))
                    __init_from_dict__: method used for initialize the class from a dict, written in MainClass (return: HomeAutomationDeviceTool)
                    __init_from_json__: method used for initialize the class from json value, written in MainClass (return: HomeAutomationDeviceTool)
                    __init_from_bytes__: method used for initialize the class from bytes value, written in MainClass (return: HomeAutomationDeviceTool)
    """

    def __init__(self, toolId: int = 1, toolType: str = "homeAutomationDeviceTool", toolName: str = "HomeAutomationDeviceTool", toolVersion: str = "1.0.0", toolConfig: dict = None, id: int = 0, readOnly: bool = True, classType: str = "HomeAutomationDeviceTool", description: str = BASIC_DESCRIPTION, extraData: dict = None, classId: int = 0, classLevel: int = 0, classCode: int = 0, className: str = "HomeAutomationDeviceTool", isActive: bool = True, instanceVersion: int = 1, classDescription: str = BASIC_CLASS_DESCRIPTION, tags: list = None, sourceName: str = BASIC_SOURCE_NAME, timeToLive: int = 0, priority: int = 0):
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
    """check methods"""
    @staticmethod
    def check_filters_conformity(filters: dict):
        """
            method used for check if a value can be the filters of find_devices: {name of the attribute: awaited value}

                return:
                    bool
        """
        filtersAreConform = False

        if HomeAutomationDeviceTool.check_attribute_type_conformity(filters, dict):
            filtersAreConform = all(HomeAutomationDeviceTool.check_attribute_type_conformity(name, str) for name in filters.keys())

        return filtersAreConform

    @staticmethod
    def have_same_address(firstDevice: HomeAutomationDevice, secondDevice: HomeAutomationDevice):
        """
            method used for know if two devices are the same real device: same program, same protocol and same address
            (two programs can both use the address 17 of their own computer)

                return:
                    bool (False if an address is unknown)
        """
        addressIsTheSame = False

        if (HomeAutomationDeviceTool.check_attribute_type_conformity(firstDevice, HomeAutomationDevice)
                and HomeAutomationDeviceTool.check_attribute_type_conformity(secondDevice, HomeAutomationDevice)):
            if firstDevice.homeAutomationDeviceAddress != "":
                addressIsTheSame = (firstDevice.homeAutomationDeviceAddress == secondDevice.homeAutomationDeviceAddress
                                    and firstDevice.homeAutomationDeviceProtocolName == secondDevice.homeAutomationDeviceProtocolName
                                    and firstDevice.homeAutomationDeviceEngineName == secondDevice.homeAutomationDeviceEngineName)

        return addressIsTheSame

    """class methods"""
    @staticmethod
    def get_device_class(deviceClassName: str):
        """
            method used for get a class of device from its name: HomeAutomationDevice, or one of its daughters
            (a daughter written by a mod is found as soon as the mod is loaded)

                return:
                    class (None if the name is unknown)
        """
        deviceClass = None
        classesToSearch = [HomeAutomationDevice]

        while classesToSearch != [] and deviceClass is None:
            currentClass = classesToSearch.pop(0)

            if currentClass.__name__ == deviceClassName:
                deviceClass = currentClass
            else:
                # __subclasses__: gives the direct daughters of a class, their own daughters are searched after
                classesToSearch = classesToSearch + currentClass.__subclasses__()

        return deviceClass

    @staticmethod
    def get_device_classes_names(device: HomeAutomationDevice):
        """
            method used for get the name of the class of a device, then the names of its mothers until HomeAutomationDevice
            (they are saved with the device: if the class of a mod is not found, the device is loaded with the first known mother)

                return:
                    list(str) ([] if it is not a device)
        """
        classesNames = []

        if HomeAutomationDeviceTool.check_attribute_type_conformity(device, HomeAutomationDevice):
            # __mro__: the class, then its mother, then the mother of its mother...
            for currentClass in type(device).__mro__:
                if issubclass(currentClass, HomeAutomationDevice):
                    classesNames.append(currentClass.__name__)

        return classesNames

    """record methods"""
    @staticmethod
    def get_device_record(device: HomeAutomationDevice, lastRecord: dict = None, keepRequests: bool = False):
        """
            method used for get the dict to save for a device: its data and the names of its classes
                - lastRecord: record from which the device was built. If its class was unknown (mod disabled), its name and its own informations are kept
                - the contents asked are not in the record: an old order must not open a door after a restart (keepRequests: only used for a copy of the device)
                - the address and the secret contents are in the record: it must be saved in an encrypted file

                return:
                    dict ({} if the device is not conform)
        """
        record = {}

        try:
            classesNames = HomeAutomationDeviceTool.get_device_classes_names(device)

            if classesNames != []:
                deviceData = device.to_dict()

                if deviceData != {}:
                    if keepRequests == False:
                        # the parts of a MultiDevice have their own values
                        savedDevices = [deviceData] + [partRecord["deviceData"] for partRecord in deviceData.get("multiDeviceParts", [])]

                        for savedDevice in savedDevices:
                            for savedValue in savedDevice["homeAutomationDeviceValues"]:
                                savedValue["valueData"]["homeAutomationDeviceValueRequested"] = None

                    # device of a mod loaded with a mother of its class: nothing of the mod is lost
                    if lastRecord is not None and classesNames[0] in lastRecord["deviceClassesNames"][1:]:
                        classesNames = lastRecord["deviceClassesNames"].copy()
                        deviceData = {**lastRecord["deviceData"], **deviceData}

                    record = {
                        "uuid": device.uuid,
                        "deviceClassesNames": classesNames,
                        "deviceData": deviceData
                    }
        except Exception as error:
            # damaged lastRecord, or error in the to_dict of a mod
            record = {}

        return record

    @staticmethod
    def build_device(record: dict):
        """
            method used for build again a device from its record, with the first of its classes which is known
                - the class of a mod which is disabled, or which fails, is replaced by its mother: a mod must not prevent the device from being loaded
                - the device is not reachable: it did not answer since the record

                return:
                    HomeAutomationDevice (None if the record is damaged)
        """
        device = None

        try:
            # copy: the record of the caller does not change
            deviceData = {**record["deviceData"], "homeAutomationDeviceIsReachable": False}

            for className in record["deviceClassesNames"]:
                deviceClass = HomeAutomationDeviceTool.get_device_class(className)

                if deviceClass is not None and device is None:
                    try:
                        device = deviceClass.__init_from_dict__(deviceData)
                    except Exception as error:
                        device = None

            # another uuid: the record is mixed with the one of another device
            if device is not None and device.uuid != record["uuid"]:
                device = None
        except Exception as error:
            device = None

        return device

    """parts methods"""
    @staticmethod
    def get_device_parts(device: HomeAutomationDevice):
        """
            method used for get the parts of a device

                return:
                    list(HomeAutomationDevice) ([] if it is not a MultiDevice)
        """
        parts = []

        if HomeAutomationDeviceTool.check_attribute_type_conformity(device, MultiDevice):
            parts = device.multiDeviceParts

        return parts

    @staticmethod
    def get_silence_limit(device: HomeAutomationDevice, silenceLimit: float = HOME_AUTOMATION_SILENCE_LIMIT, answerLimit: float = HOME_AUTOMATION_ANSWER_LIMIT):
        """
            method used for get the duration without sign which is normal for a device
            (silenceLimit: duration of a device which does not sleep, answerLimit: duration given to a device for answer. A part has no limit of its own: give its MultiDevice)

                return:
                    float (in seconds, math.inf: no limit)
        """
        parts = HomeAutomationDeviceTool.get_device_parts(device)

        # a device which only has buttons sleeps between two uses: its silence is normal
        if isinstance(device, ButtonController) or (parts != [] and all(isinstance(part, ButtonController) for part in parts)):
            silenceLimit = math.inf

        protocolDevice = device.homeAutomationDeviceProtocolDevice

        if protocolDevice is not None:
            if protocolDevice.only_wakes_up_when_used():
                silenceLimit = math.inf

            # two wake ups missed: the device has a problem
            elif protocolDevice.wakes_up_alone():
                silenceLimit = max(silenceLimit, 2 * protocolDevice.protocolDeviceWakeUpInterval + answerLimit)

        return silenceLimit

    """list methods"""
    @staticmethod
    def find_devices(devices: list, filters: dict):
        """
            method used for get the devices which have the awaited values
            (filters: {name of the attribute: awaited value}, the attributes of the daughters and of the mods can be used too)

                example:
                    find_devices(devices, {"homeAutomationDeviceRole": "lighting", "homeAutomationDeviceIsReachable": True})

                return:
                    list(HomeAutomationDevice) ([] if there is none, or if the filters are not conform)
        """
        foundDevices = []

        if HomeAutomationDeviceTool.check_attribute_type_conformity(devices, list) and HomeAutomationDeviceTool.check_filters_conformity(filters):
            for device in devices:
                try:
                    # a device without the attribute raises an error: it is not one of the searched devices
                    if all(getattr(device, name) == filters[name] for name in filters.keys()):
                        foundDevices.append(device)
                except Exception as error:
                    pass

        return foundDevices

    @staticmethod
    def is_device_in_target(device: HomeAutomationDevice, targetType: str, targetId: str, role: str = ""):
        """
            method used by the scenarios for know if a device is in a target
                - targetType: device, place or domicile, see SCENARIO_TARGETS
                - targetId: uuid of the device, id of the place or id of the domicile, "" with domicile for all the devices
                - role: role of the devices, "" for all the roles, ignored if the target is a device

                return:
                    bool
        """
        deviceIsInTarget = False

        if HomeAutomationDeviceTool.check_attribute_type_conformity(device, HomeAutomationDevice):
            if targetType == SCENARIO_TARGET_DEVICE:
                deviceIsInTarget = device.uuid == targetId

            elif role == "" or device.has_role(role):
                if targetType == SCENARIO_TARGET_PLACE:
                    # "": the devices without place are not a place
                    deviceIsInTarget = targetId != "" and device.homeAutomationDevicePlaceId == targetId

                elif targetType == SCENARIO_TARGET_DOMICILE:
                    deviceIsInTarget = targetId == "" or device.homeAutomationDeviceDomicileId == targetId

        return deviceIsInTarget

    @staticmethod
    def sort_devices(devices: list):
        """
            method used for sort devices in the order of the alphabet, for show them
            (two devices can have the same name: their uuid is then used, the order never changes)

                return:
                    list(HomeAutomationDevice) (the values which are not a device are not kept)
        """
        sortedDevices = []

        if HomeAutomationDeviceTool.check_attribute_type_conformity(devices, list):
            sortedDevices = [device for device in devices if HomeAutomationDeviceTool.check_attribute_type_conformity(device, HomeAutomationDevice)]
            # casefold: "Lamp" and "lamp" are side by side
            sortedDevices.sort(key=lambda device: (device.homeAutomationDeviceName.casefold(), device.uuid))

        return sortedDevices
