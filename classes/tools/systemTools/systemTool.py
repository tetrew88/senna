"""extra import"""
import ctypes
import platform
import re
import socket
import uuid

import psutil

"""core imports"""
from globalValues import INPUT_DEVICES_FILE_PATH
from globalValues import LINUX_LETTERS_KEYS
from globalValues import NETWORK_TEST_ADDRESS
from globalValues import NETWORK_TEST_PORT
from globalValues import EMPTY_MAC_ADDRESS
from globalValues import MODEL_FILE_PATH
from globalValues import WINDOWS_TABLET_METRIC
from globalValues import WINDOWS_TOUCH_METRIC
from classes.tools.systemTools.systemComponentTools.operatingSystemTools.operatingSystemTool import OperatingSystemTool
from classes.tools.timeTools.timeTool import TimeTool
from classes.tools.tool import *

"""basic values"""
BASIC_DESCRIPTION = "instance of system tool"
BASIC_CLASS_DESCRIPTION = "class contained all basic information/functinality of a system tool"

class SystemTool(Tool):
    """
        class contained all basic information/functionality of a system tool:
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
                    toolType: category/type of the tool (str: systemTool)
                    toolName: name of the tool (str: SystemTool)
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
                    check methods:
                        check_attribute_type_conformity: method used for check if an attribute has the awaited type (return: bool)

                    init methods:
                        __init_from_dict__: method used for initialize the class from a dict, written in MainClass (return: SystemTool)
                        __init_from_json__: method used for initialize the class from json value, written in MainClass (return: SystemTool)
                        __init_from_bytes__: method used for initialize the class from bytes value, written in MainClass (return: SystemTool)

                    identity methods:
                        get_system_name: method used for get the name of the computer on the network (return: str ("" if the name is unknown))
                        get_system_machine: method used for get the type of machine of the computer: "AMD64", "x86_64", "arm64" (return: str ("" if the machine is unknown))
                        get_system_model: method used for get the model of a card computer like the Raspberry Pi (return: str)
                        is_raspberry_pi: method used for know if the computer is a Raspberry Pi (return: bool)
                        is_keyboard_available: method used for know if the user can write with a real keyboard: one is plugged (Linux), or the computer is not used as a tablet (Windows) (return: bool (True if it is unknown: almost all the computers have a keyboard))
                        has_letters: method used for read the keys of a device of Linux: groups of hexadecimal digits, the last one is the first group, and each bit is a key (return: bool (True if all the letters are there))

                    network methods:
                        get_system_ip: method used for get the ip address used by the computer on its local network (nothing is sent on the network) (return: str ("" if the address is unknown))
                        get_system_network_interfaces: method used for get the addresses of all the network interfaces of the computer (return: list of dict (name, ip, macAddress, isActive), [] if they are unknown)
                        normalize_mac_address: method used for write a mac address always in the same way on all the systems: "a1:b2:c3:d4:e5:f6" (Windows writes "A1-B2-C3-D4-E5-F6") (return: str ("" if the value is not a mac address))
                        get_system_mac_address: method used for get the mac address of the network card used by the computer (return: str ("" if the address is unknown))

                    time methods:
                        get_system_datetime: method used for get the current datetime of the computer, in UTC (return: datetime)
                        get_system_boot_datetime: method used for get the datetime of the last start of the computer, in UTC (return: datetime (None if the start is unknown))
                        get_system_uptime: method used for get the number of seconds since the last start of the computer (return: int (-1 if the start is unknown))

                    activity methods:
                        get_system_process_count: method used for get the number of programs in progress on the computer (return: int (-1 if the number is unknown))
                        get_system_battery: method used for get the state of the battery of the computer (return: dict (percentage, isPlugged), {} if the computer has no battery)

                    informations methods:
                        get_system_informations: method used for get all the informations of the computer in one time (return: dict (name, machine, macAddress, ip, bootDatetime, datetime))
    """

    def __init__(self, toolId: int = 1, toolType: str = "systemTool", toolName: str = "SystemTool", toolVersion: str = "1.0.0", toolConfig: dict = None, id: int = 0, readOnly: bool = True, classType: str = "SystemTool", description: str = BASIC_DESCRIPTION, extraData: dict = None, classId: int = 0, classLevel: int = 0, classCode: int = 0, className: str = "SystemTool", isActive: bool = True, instanceVersion: int = 1, classDescription: str = BASIC_CLASS_DESCRIPTION, tags: list = None, sourceName: str = BASIC_SOURCE_NAME, timeToLive: int = 0, priority: int = 0):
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
    """init methods"""
    """identity methods"""
    @staticmethod
    def get_system_name():
        """
            method used for get the name of the computer on the network

                return:
                    str ("" if the name is unknown)
        """
        systemName = ""

        try:
            systemName = platform.node()
        except Exception:
            systemName = ""

        return systemName

    @staticmethod
    def get_system_machine():
        """
            method used for get the type of machine of the computer: "AMD64", "x86_64", "arm64"

                return:
                    str ("" if the machine is unknown)
        """
        systemMachine = ""

        try:
            systemMachine = platform.machine()
        except Exception:
            systemMachine = ""

        return systemMachine

    @staticmethod
    def get_system_model():
        """
            method used for get the model of a card computer: "Raspberry Pi 5 Model B Rev 1.0"

                return:
                    str ("" for the other computers)
        """
        systemModel = ""

        if OperatingSystemTool.is_linux():
            # the file ends with an empty character
            systemModel = OperatingSystemTool.read_system_file(MODEL_FILE_PATH).replace("\x00", "").strip()

        return systemModel

    @staticmethod
    def is_raspberry_pi():
        """
            method used for know if the computer is a Raspberry Pi, with any system (Raspberry Pi OS, Ubuntu, DietPi...)

                return:
                    bool
        """
        return SystemTool.get_system_model().startswith("Raspberry Pi")

    @staticmethod
    def is_keyboard_available():
        """
            method used for know if the user can write with a real keyboard: one is plugged (Linux), or the computer is not used as a tablet (Windows)
            (only the devices which have all the letters are counted: a power button or a remote control is also a keyboard for Linux)

                return:
                    bool (True if it is unknown: almost all the computers have a keyboard)
        """
        keyboardIsAvailable = True

        if OperatingSystemTool.is_linux():
            text = OperatingSystemTool.read_system_file(INPUT_DEVICES_FILE_PATH)

            if text != "":
                keyboardIsAvailable = any(SystemTool.has_letters(line.split("=", 1)[1]) for line in text.splitlines() if line.startswith("B: KEY="))
        elif OperatingSystemTool.is_windows():
            try:
                # 0: the keyboard is closed or removed, the screen is used alone
                isComputer = ctypes.windll.user32.GetSystemMetrics(WINDOWS_TABLET_METRIC) != 0
                hasTouchScreen = ctypes.windll.user32.GetSystemMetrics(WINDOWS_TOUCH_METRIC) > 0
                keyboardIsAvailable = isComputer or hasTouchScreen == False
            except Exception:
                keyboardIsAvailable = True

        return keyboardIsAvailable

    @staticmethod
    def has_letters(keysText: str):
        """
            method used for read the keys of a device of Linux: groups of hexadecimal digits, the last one is the first group, and each bit is a key

                return:
                    bool (True if all the letters are there)
        """
        hasLetters = False

        try:
            # the letters are all in the first 64 keys: 2 groups on a system of 32 bits, 1 on a system of 64 bits
            groups = keysText.split()
            keys = int(groups[-1], 16)

            if max(len(group) for group in groups) <= 8 and len(groups) > 1:
                keys += int(groups[-2], 16) << 32

            hasLetters = all(keys >> key & 1 for first, last in LINUX_LETTERS_KEYS for key in range(first, last + 1))
        except Exception:
            hasLetters = False

        return hasLetters

    """network methods"""
    @staticmethod
    def get_system_ip():
        """
            method used for get the ip address used by the computer on its local network (nothing is sent on the network)

                return:
                    str ("" if the address is unknown)
        """
        systemIp = ""

        try:
            # the system chooses the network card used for reach the outside: a computer can have several cards
            with socket.socket(socket.AF_INET, socket.SOCK_DGRAM) as testSocket:
                testSocket.connect((NETWORK_TEST_ADDRESS, NETWORK_TEST_PORT))
                systemIp = testSocket.getsockname()[0]
        except Exception:
            systemIp = ""

        # computer without network: address linked to its name
        if systemIp == "":
            try:
                systemIp = socket.gethostbyname(socket.gethostname())
            except Exception:
                systemIp = ""

        return systemIp

    @staticmethod
    def get_system_network_interfaces():
        """
            method used for get the addresses of all the network interfaces of the computer

                return:
                    list of dict (name, ip, macAddress, isActive), [] if they are unknown
        """
        networkInterfaces = []

        try:
            interfacesAddresses = psutil.net_if_addrs()
            interfacesStatus = psutil.net_if_stats()

            for interfaceName in interfacesAddresses.keys():
                networkInterface = {"name": interfaceName, "ip": "", "macAddress": "", "isActive": False}

                for interfaceAddress in interfacesAddresses[interfaceName]:
                    if interfaceAddress.family == socket.AF_INET and networkInterface["ip"] == "":
                        networkInterface["ip"] = interfaceAddress.address

                    elif interfaceAddress.family == psutil.AF_LINK:
                        networkInterface["macAddress"] = SystemTool.normalize_mac_address(interfaceAddress.address)

                if interfaceName in interfacesStatus.keys():
                    networkInterface["isActive"] = interfacesStatus[interfaceName].isup

                networkInterfaces.append(networkInterface)
        except Exception:
            networkInterfaces = []

        return networkInterfaces

    @staticmethod
    def normalize_mac_address(macAddress: str):
        """
            method used for write a mac address always in the same way on all the systems: "a1:b2:c3:d4:e5:f6" (Windows writes "A1-B2-C3-D4-E5-F6")

                return:
                    str ("" if the value is not a mac address)
        """
        normalizedMacAddress = ""

        if SystemTool.check_attribute_type_conformity(macAddress, str):
            formattedMacAddress = macAddress.replace("-", ":").lower()

            if re.fullmatch("([0-9a-f]{2}:){5}[0-9a-f]{2}", formattedMacAddress):
                if formattedMacAddress != EMPTY_MAC_ADDRESS:
                    normalizedMacAddress = formattedMacAddress

        return normalizedMacAddress

    @staticmethod
    def get_system_mac_address():
        """
            method used for get the mac address of the network card used by the computer

                return:
                    str ("" if the address is unknown)
        """
        systemMacAddress = ""
        systemIp = SystemTool.get_system_ip()

        if systemIp != "":
            for networkInterface in SystemTool.get_system_network_interfaces():
                if networkInterface["ip"] == systemIp and networkInterface["macAddress"] != "":
                    systemMacAddress = networkInterface["macAddress"]
                    break

        # computer without network: first network card found by python
        if systemMacAddress == "":
            try:
                cardNumber = uuid.getnode()

                # python invents a random address if no card is found: this bit of the number allows to recognize it
                if (cardNumber >> 40) & 1 == 0:
                    systemMacAddress = SystemTool.normalize_mac_address(":".join(re.findall("..", f"{cardNumber:012x}")))
            except Exception:
                systemMacAddress = ""

        return systemMacAddress

    """time methods"""
    @staticmethod
    def get_system_datetime():
        """
            method used for get the current datetime of the computer, in UTC

                return:
                    datetime
        """
        return TimeTool.get_current_utc_datetime()

    @staticmethod
    def get_system_boot_datetime():
        """
            method used for get the datetime of the last start of the computer, in UTC

                return:
                    datetime (None if the start is unknown)
        """
        systemBootDatetime = None

        try:
            # rounded: some systems give a slightly different value at each time
            systemBootDatetime = TimeTool.timestamp_to_utc_datetime(round(psutil.boot_time()))
        except Exception:
            systemBootDatetime = None

        return systemBootDatetime

    @staticmethod
    def get_system_uptime():
        """
            method used for get the number of seconds since the last start of the computer

                return:
                    int (-1 if the start is unknown)
        """
        systemUptime = -1
        systemBootDatetime = SystemTool.get_system_boot_datetime()

        if systemBootDatetime is not None:
            seconds = TimeTool.get_seconds_between(systemBootDatetime, SystemTool.get_system_datetime())

            if seconds is not None:
                systemUptime = max(0, int(seconds))

        return systemUptime

    """activity methods"""
    @staticmethod
    def get_system_process_count():
        """
            method used for get the number of programs in progress on the computer

                return:
                    int (-1 if the number is unknown)
        """
        processCount = -1

        try:
            processCount = len(psutil.pids())
        except Exception:
            processCount = -1

        return processCount

    @staticmethod
    def get_system_battery():
        """
            method used for get the state of the battery of the computer

                return:
                    dict (percentage, isPlugged), {} if the computer has no battery
        """
        systemBattery = {}

        try:
            battery = psutil.sensors_battery()

            if battery is not None:
                systemBattery = {"percentage": float(battery.percent), "isPlugged": battery.power_plugged == True}
        except Exception:
            systemBattery = {}

        return systemBattery

    """informations methods"""
    @staticmethod
    def get_system_informations():
        """
            method used for get all the informations of the computer in one time

                return:
                    dict (name, machine, macAddress, ip, bootDatetime, datetime)
        """
        return {
            "name": SystemTool.get_system_name(),
            "machine": SystemTool.get_system_machine(),
            "macAddress": SystemTool.get_system_mac_address(),
            "ip": SystemTool.get_system_ip(),
            "bootDatetime": SystemTool.get_system_boot_datetime(),
            "datetime": SystemTool.get_system_datetime()
        }
