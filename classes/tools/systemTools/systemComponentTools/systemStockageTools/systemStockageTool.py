"""extra import"""
import json

import psutil

"""core imports"""
from globalValues import MEMORY_FACTOR
from globalValues import MEMORY_UNITS
from classes.tools.tool import *

"""basic values"""
BASIC_DESCRIPTION = "instance of system stockage tool"
BASIC_CLASS_DESCRIPTION = "class contained all basic information/functinality of a system stockage tool"

class SystemStockageTool(Tool):
    """
        class contained all basic information/functionality of a system stockage tool:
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
                    toolType: category/type of the tool (str: systemStockageTool)
                    toolName: name of the tool (str: SystemStockageTool)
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
                        __init_from_dict__: method used for initialize the class from a dict (return: SystemStockageTool)
                        __init_from_json__: method used for initialize the class from json value (return: SystemStockageTool)
                        __init_from_bytes__: method used for initialize the class from bytes value (return: SystemStockageTool)

                    search methods:
                        read_partitions: method used for read the stockages known by the system (return: list of the partitions given by psutil ([] in case of failure))
                        get_stockage_paths: method used for get the paths of all the stockages of the computer: "C:\\" on Windows, "/" on Linux and macOS (return: list of str)
                        get_stockage_name: method used for get the name given by the system to a stockage (return: str ("" if the stockage is unknown))
                        get_stockage_format: method used for get the format of a stockage: "NTFS", "ext4", "apfs" (return: str ("" if the stockage is unknown))

                    memory methods:
                        get_stockage_memory: method used for get the memory of a stockage, in bytes (return: dict (total, used, available, usagePercentage), the values are -1 if the stockage is unknown or not readable (cd reader without cd))
                        get_stockage_total_memory: method used for get the total memory of a stockage, in bytes (return: int (-1 if the stockage is unknown or not readable))
                        get_stockage_used_memory: method used for get the used memory of a stockage, in bytes (return: int (-1 if the stockage is unknown or not readable))
                        get_stockage_available_memory: method used for get the available memory of a stockage, in bytes (return: int (-1 if the stockage is unknown or not readable))
                        get_stockage_usage_percentage: method used for get the percentage of the memory used on a stockage (return: float (-1.0 if the stockage is unknown or not readable))
                        have_enough_memory: method used for know if a stockage can receive a number of bytes (example: before a copy) (return: bool (False if the stockage is unknown or if a value is not usable))
                        format_memory: method used for get a number of bytes in a text made to be read by a user: "15.9 GB" (return: str ("" if the value is unknown or not usable))

                    informations methods:
                        get_stockage_informations: method used for get all the informations of a stockage in one time (return: dict (path, name, format, totalMemory, usedMemory, availableMemory, usagePercentage))
                        get_stockages_informations: method used for get all the informations of all the stockages of the computer (return: list of dict)
    """

    def __init__(self, toolId: int = 1, toolType: str = "systemStockageTool", toolName: str = "SystemStockageTool", toolVersion: str = "1.0.0", toolConfig: dict = None, id: int = 0, readOnly: bool = True, classType: str = "SystemStockageTool", description: str = BASIC_DESCRIPTION, extraData: dict = None, classId: int = 0, classLevel: int = 0, classCode: int = 0, className: str = "SystemStockageTool", isActive: bool = True, instanceVersion: int = 1, classDescription: str = BASIC_CLASS_DESCRIPTION, tags: list = None, sourceName: str = BASIC_SOURCE_NAME, timeToLive: int = 0, priority: int = 0):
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
                    SystemStockageTool
        """
        self = False

        try:
            if SystemStockageTool.check_attribute_type_conformity(data, dict):
                try:
                    self = SystemStockageTool(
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
                    SystemStockageTool
        """
        self = dictData = False

        try:
            dictData = json.loads(data)

            self = SystemStockageTool.__init_from_dict__(dictData)

        except Exception as error:
            raise error

        return self

    @staticmethod
    def __init_from_bytes__(data):
        """
            method used for init the class from a bytes value

                return:
                    SystemStockageTool
        """
        self = dictData = False

        try:
            if SystemStockageTool.check_attribute_type_conformity(data, bytes):
                self = SystemStockageTool.__init_from_json__(data.decode(BYTES_ENCODING))
            else:
                raise TypeError("data must be bytes")

        except Exception as error:
            raise error

        return self

    """search methods"""
    @staticmethod
    def read_partitions():
        """
            method used for read the stockages known by the system

                return:
                    list of the partitions given by psutil ([] in case of failure)
        """
        partitions = []

        try:
            partitions = psutil.disk_partitions()
        except Exception:
            partitions = []

        return partitions

    @staticmethod
    def get_stockage_paths():
        """
            method used for get the paths of all the stockages of the computer: "C:\\" on Windows, "/" on Linux and macOS

                return:
                    list of str
        """
        stockagePaths = []

        for partition in SystemStockageTool.read_partitions():
            if partition.mountpoint not in stockagePaths:
                stockagePaths.append(partition.mountpoint)

        return stockagePaths

    @staticmethod
    def get_stockage_name(stockagePath: str):
        """
            method used for get the name given by the system to a stockage

                return:
                    str ("" if the stockage is unknown)
        """
        value = ""

        for partition in SystemStockageTool.read_partitions():
            if partition.mountpoint == stockagePath:
                value = partition.device
                break

        return value

    @staticmethod
    def get_stockage_format(stockagePath: str):
        """
            method used for get the format of a stockage: "NTFS", "ext4", "apfs"

                return:
                    str ("" if the stockage is unknown)
        """
        value = ""

        for partition in SystemStockageTool.read_partitions():
            if partition.mountpoint == stockagePath:
                value = partition.fstype
                break

        return value

    """memory methods"""
    @staticmethod
    def get_stockage_memory(stockagePath: str):
        """
            method used for get the memory of a stockage, in bytes

                return:
                    dict (total, used, available, usagePercentage), the values are -1 if the stockage is unknown or not readable (cd reader without cd)
        """
        stockageMemory = {"total": -1, "used": -1, "available": -1, "usagePercentage": -1.0}

        if SystemStockageTool.check_attribute_type_conformity(stockagePath, str) and stockagePath != "":
            try:
                diskUsage = psutil.disk_usage(stockagePath)

                stockageMemory = {
                    "total": int(diskUsage.total),
                    "used": int(diskUsage.used),
                    "available": int(diskUsage.free),
                    "usagePercentage": float(diskUsage.percent)
                }
            except Exception:
                stockageMemory = {"total": -1, "used": -1, "available": -1, "usagePercentage": -1.0}

        return stockageMemory

    @staticmethod
    def get_stockage_total_memory(stockagePath: str):
        """
            method used for get the total memory of a stockage, in bytes

                return:
                    int (-1 if the stockage is unknown or not readable)
        """
        return SystemStockageTool.get_stockage_memory(stockagePath)["total"]

    @staticmethod
    def get_stockage_used_memory(stockagePath: str):
        """
            method used for get the used memory of a stockage, in bytes

                return:
                    int (-1 if the stockage is unknown or not readable)
        """
        return SystemStockageTool.get_stockage_memory(stockagePath)["used"]

    @staticmethod
    def get_stockage_available_memory(stockagePath: str):
        """
            method used for get the available memory of a stockage, in bytes

                return:
                    int (-1 if the stockage is unknown or not readable)
        """
        return SystemStockageTool.get_stockage_memory(stockagePath)["available"]

    @staticmethod
    def get_stockage_usage_percentage(stockagePath: str):
        """
            method used for get the percentage of the memory used on a stockage

                return:
                    float (-1.0 if the stockage is unknown or not readable)
        """
        return SystemStockageTool.get_stockage_memory(stockagePath)["usagePercentage"]

    @staticmethod
    def have_enough_memory(stockagePath: str, neededMemory: int):
        """
            method used for know if a stockage can receive a number of bytes (example: before a copy)

                return:
                    bool (False if the stockage is unknown or if a value is not usable)
        """
        haveEnoughMemory = False

        if SystemStockageTool.check_attribute_type_conformity(neededMemory, int) and neededMemory >= 0:
            if SystemStockageTool.get_stockage_available_memory(stockagePath) >= neededMemory:
                haveEnoughMemory = True

        return haveEnoughMemory

    @staticmethod
    def format_memory(memory: int):
        """
            method used for get a number of bytes in a text made to be read by a user: "15.9 GB"

                return:
                    str ("" if the value is unknown or not usable)
        """
        strMemory = ""

        if SystemStockageTool.check_attribute_type_conformity(memory, int) and memory >= 0:
            value = memory
            unitIndex = 0

            # rounded value: 1023.99 KB must give "1.0 MB" and not "1024.0 KB"
            while round(value, 1) >= MEMORY_FACTOR and unitIndex < len(MEMORY_UNITS) - 1:
                value = value / MEMORY_FACTOR
                unitIndex = unitIndex + 1

            if unitIndex == 0:
                strMemory = f"{value} {MEMORY_UNITS[unitIndex]}"
            else:
                strMemory = f"{value:.1f} {MEMORY_UNITS[unitIndex]}"

        return strMemory

    """informations methods"""
    @staticmethod
    def get_stockage_informations(stockagePath: str):
        """
            method used for get all the informations of a stockage in one time

                return:
                    dict (path, name, format, totalMemory, usedMemory, availableMemory, usagePercentage)
        """
        stockageMemory = SystemStockageTool.get_stockage_memory(stockagePath)

        return {
            "path": stockagePath,
            "name": SystemStockageTool.get_stockage_name(stockagePath),
            "format": SystemStockageTool.get_stockage_format(stockagePath),
            "totalMemory": stockageMemory["total"],
            "usedMemory": stockageMemory["used"],
            "availableMemory": stockageMemory["available"],
            "usagePercentage": stockageMemory["usagePercentage"]
        }

    @staticmethod
    def get_stockages_informations():
        """
            method used for get all the informations of all the stockages of the computer

                return:
                    list of dict
        """
        stockagesInformations = []

        for stockagePath in SystemStockageTool.get_stockage_paths():
            stockagesInformations.append(SystemStockageTool.get_stockage_informations(stockagePath))

        return stockagesInformations
