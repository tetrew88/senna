"""extra import"""
import json
import platform

"""core imports"""
from globalValues import RASPBERRY_SYSTEM_FILE_PATH
from classes.tools.tool import *

"""basic values"""
BASIC_DESCRIPTION = "instance of operating system tool"
BASIC_CLASS_DESCRIPTION = "class contained all basic information/functinality of an operating system tool"

class OperatingSystemTool(Tool):
    """
        class contained all basic information/functionality of an operating system tool:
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
                    toolType: category/type of the tool (str: operatingSystemTool)
                    toolName: name of the tool (str: OperatingSystemTool)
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
                        __init_from_dict__: method used for initialize the class from a dict (return: OperatingSystemTool)
                        __init_from_json__: method used for initialize the class from json value (return: OperatingSystemTool)
                        __init_from_bytes__: method used for initialize the class from bytes value (return: OperatingSystemTool)

                    identity methods:
                        get_operating_system_name: method used for get the name of the operating system: "Windows", "Linux", "Darwin" (macOS) (return: str ("" if the name is unknown))
                        get_operating_system_release: method used for get the release of the operating system: "11" (return: str ("" if the release is unknown))
                        get_operating_system_version: method used for get the complete version of the operating system: "10.0.26100" (return: str ("" if the version is unknown))
                        get_operating_system_full_name: method used for get a name made to be read by a user: "Windows 11", "Ubuntu 24.04.1 LTS", "macOS 15.1" (return: str ("" if the name is unknown))

                    compare methods:
                        is_windows: method used for know if the computer uses Windows (return: bool)
                        is_linux: method used for know if the computer uses Linux (return: bool)
                        is_macos: method used for know if the computer uses macOS (return: bool)
                        is_raspberry_pi_os: method used for know if the computer uses Raspberry Pi OS, named Raspbian before (return: bool)

                    read methods:
                        read_system_file: method used for read a small information file given by Linux (return: str)

                    informations methods:
                        get_operating_system_informations: method used for get all the informations of the operating system in one time (return: dict (name, release, version))
    """

    def __init__(self, toolId: int = 1, toolType: str = "operatingSystemTool", toolName: str = "OperatingSystemTool", toolVersion: str = "1.0.0", toolConfig: dict = None, id: int = 0, readOnly: bool = True, classType: str = "OperatingSystemTool", description: str = BASIC_DESCRIPTION, extraData: dict = None, classId: int = 0, classLevel: int = 0, classCode: int = 0, className: str = "OperatingSystemTool", isActive: bool = True, instanceVersion: int = 1, classDescription: str = BASIC_CLASS_DESCRIPTION, tags: list = None, sourceName: str = BASIC_SOURCE_NAME, timeToLive: int = 0, priority: int = 0):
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
    @staticmethod
    def __init_from_dict__(data: dict):
        """
            method used for init the class from a dict

                return:
                    OperatingSystemTool
        """
        self = False

        try:
            if OperatingSystemTool.check_attribute_type_conformity(data, dict):
                try:
                    self = OperatingSystemTool(
                        id=data["id"],
                        toolId=data["toolId"],
                        toolType=data["toolType"],
                        toolName=data["toolName"],
                        toolVersion=data["toolVersion"],
                        toolConfig=data["toolConfig"],
                        readOnly=data["readOnly"],
                        classType=data["classType"],
                        classId=data["classId"],
                        classCode=data["classCode"],
                        classLevel=data["classLevel"],
                        className=data["className"],
                        classDescription=data["classDescription"],
                        description=data["description"],
                        extraData=data["extraData"],
                        isActive=data["isActive"],
                        instanceVersion=data["instanceVersion"],
                        tags=data["tags"],
                        sourceName=data["sourceName"],
                        timeToLive=data["timeToLive"],
                        priority=data["priority"]
                    )
                    self.restore_identity(data)
                except Exception as error:
                    raise error
            else:
                raise TypeError("data must be dict")

        except Exception as error:
            raise error

        return self

    @staticmethod
    def __init_from_json__(data):
        """
            method used for init the class from a json value

                return:
                    OperatingSystemTool
        """
        self = dictData = False

        try:
            dictData = json.loads(data)

            self = OperatingSystemTool.__init_from_dict__(dictData)

        except Exception as error:
            raise error

        return self

    @staticmethod
    def __init_from_bytes__(data):
        """
            method used for init the class from a bytes value

                return:
                    OperatingSystemTool
        """
        self = dictData = False

        try:
            if OperatingSystemTool.check_attribute_type_conformity(data, bytes):
                self = OperatingSystemTool.__init_from_json__(data.decode(BYTES_ENCODING))
            else:
                raise TypeError("data must be bytes")

        except Exception as error:
            raise error

        return self

    """identity methods"""
    @staticmethod
    def get_operating_system_name():
        """
            method used for get the name of the operating system: "Windows", "Linux", "Darwin" (macOS)

                return:
                    str ("" if the name is unknown)
        """
        operatingSystemName = ""

        try:
            operatingSystemName = platform.system()
        except Exception:
            operatingSystemName = ""

        return operatingSystemName

    @staticmethod
    def get_operating_system_release():
        """
            method used for get the release of the operating system: "11"

                return:
                    str ("" if the release is unknown)
        """
        operatingSystemRelease = ""

        try:
            operatingSystemRelease = platform.release()
        except Exception:
            operatingSystemRelease = ""

        return operatingSystemRelease

    @staticmethod
    def get_operating_system_version():
        """
            method used for get the complete version of the operating system: "10.0.26100"

                return:
                    str ("" if the version is unknown)
        """
        operatingSystemVersion = ""

        try:
            operatingSystemVersion = platform.version()
        except Exception:
            operatingSystemVersion = ""

        return operatingSystemVersion

    @staticmethod
    def get_operating_system_full_name():
        """
            method used for get a name made to be read by a user: "Windows 11", "Ubuntu 24.04.1 LTS", "macOS 15.1"

                return:
                    str ("" if the name is unknown)
        """
        fullName = ""

        try:
            if OperatingSystemTool.is_linux():
                fullName = platform.freedesktop_os_release()["PRETTY_NAME"]

            elif OperatingSystemTool.is_macos():
                fullName = f"macOS {platform.mac_ver()[0]}".strip()
        except Exception:
            fullName = ""

        if fullName == "":
            fullName = f"{OperatingSystemTool.get_operating_system_name()} {OperatingSystemTool.get_operating_system_release()}".strip()

        return fullName

    """compare methods"""
    @staticmethod
    def is_windows():
        """
            method used for know if the computer uses Windows

                return:
                    bool
        """
        return OperatingSystemTool.get_operating_system_name() == "Windows"

    @staticmethod
    def is_linux():
        """
            method used for know if the computer uses Linux

                return:
                    bool
        """
        return OperatingSystemTool.get_operating_system_name() == "Linux"

    @staticmethod
    def is_macos():
        """
            method used for know if the computer uses macOS

                return:
                    bool
        """
        return OperatingSystemTool.get_operating_system_name() == "Darwin"

    @staticmethod
    def is_raspberry_pi_os():
        """
            method used for know if the computer uses Raspberry Pi OS (named Raspbian before), the system made for the Raspberry Pi

                return:
                    bool (False for the other systems of the Raspberry Pi: Ubuntu, DietPi...)
        """
        isRaspberryPiOs = False

        if OperatingSystemTool.is_linux():
            # the 64 bits version presents itself as a simple Debian: this file allows to recognize it
            if OperatingSystemTool.read_system_file(RASPBERRY_SYSTEM_FILE_PATH) != "":
                isRaspberryPiOs = True
            else:
                try:
                    isRaspberryPiOs = platform.freedesktop_os_release()["ID"] == "raspbian"
                except Exception:
                    isRaspberryPiOs = False

        return isRaspberryPiOs

    """read methods"""
    @staticmethod
    def read_system_file(filePath: str):
        """
            method used for read a small information file given by Linux (nothing is changed on the disk)

                return:
                    str ("" if the file does not exist or if the system refuses the access)
        """
        content = ""

        try:
            with open(filePath, "rb") as systemFile:
                content = systemFile.read().decode(BYTES_ENCODING, "replace").strip()
        except Exception:
            content = ""

        return content

    """informations methods"""
    @staticmethod
    def get_operating_system_informations():
        """
            method used for get all the informations of the operating system in one time

                return:
                    dict (name, release, version)
        """
        return {
            "name": OperatingSystemTool.get_operating_system_name(),
            "release": OperatingSystemTool.get_operating_system_release(),
            "version": OperatingSystemTool.get_operating_system_version()
        }
