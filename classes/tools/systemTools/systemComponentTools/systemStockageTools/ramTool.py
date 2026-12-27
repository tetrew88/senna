"""extra import"""
import json

import psutil

"""core imports"""
from classes.tools.tool import *

"""basic values"""
BASIC_DESCRIPTION = "instance of ram tool"
BASIC_CLASS_DESCRIPTION = "class contained all basic information/functinality of a ram tool"

class RamTool(Tool):
    """
        class contained all basic information/functionality of a ram tool:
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
                    toolType: category/type of the tool (str: ramTool)
                    toolName: name of the tool (str: RamTool)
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
                        __init_from_dict__: method used for initialize the class from a dict (return: RamTool)
                        __init_from_json__: method used for initialize the class from json value (return: RamTool)
                        __init_from_bytes__: method used for initialize the class from bytes value (return: RamTool)

                    memory methods:
                        get_ram_memory: method used for get the memory of the ram, in bytes (return: dict (total, used, available, usagePercentage), the values are -1 if the memory is unknown)
                        get_ram_total_memory: method used for get the total memory of the ram, in bytes (return: int (-1 if the memory is unknown))
                        get_ram_used_memory: method used for get the used memory of the ram, in bytes (return: int (-1 if the memory is unknown))
                        get_ram_available_memory: method used for get the memory of the ram which can be given to the programs, in bytes (return: int (-1 if the memory is unknown))
                        get_ram_usage_percentage: method used for get the percentage of the ram used (return: float (-1.0 if the memory is unknown))
                        get_swap_memory: method used for get the memory of the disk used by the system when the ram is full, in bytes (return: dict (total, used, available, usagePercentage), the values are -1 if the memory is unknown)

                    informations methods:
                        get_ram_informations: method used for get all the informations of the ram in one time (return: dict (totalMemory, usedMemory, availableMemory, usagePercentage))
    """

    def __init__(self, toolId: int = 1, toolType: str = "ramTool", toolName: str = "RamTool", toolVersion: str = "1.0.0", toolConfig: dict = None, id: int = 0, readOnly: bool = True, classType: str = "RamTool", description: str = BASIC_DESCRIPTION, extraData: dict = None, classId: int = 0, classLevel: int = 0, classCode: int = 0, className: str = "RamTool", isActive: bool = True, instanceVersion: int = 1, classDescription: str = BASIC_CLASS_DESCRIPTION, tags: list = None, sourceName: str = BASIC_SOURCE_NAME, timeToLive: int = 0, priority: int = 0):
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
                    RamTool
        """
        self = False

        try:
            if RamTool.check_attribute_type_conformity(data, dict):
                try:
                    self = RamTool(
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
                    RamTool
        """
        self = dictData = False

        try:
            dictData = json.loads(data)

            self = RamTool.__init_from_dict__(dictData)

        except Exception as error:
            raise error

        return self

    @staticmethod
    def __init_from_bytes__(data):
        """
            method used for init the class from a bytes value

                return:
                    RamTool
        """
        self = dictData = False

        try:
            if RamTool.check_attribute_type_conformity(data, bytes):
                self = RamTool.__init_from_json__(data.decode(BYTES_ENCODING))
            else:
                raise TypeError("data must be bytes")

        except Exception as error:
            raise error

        return self

    """memory methods"""
    @staticmethod
    def get_ram_memory():
        """
            method used for get the memory of the ram, in bytes

                return:
                    dict (total, used, available, usagePercentage), the values are -1 if the memory is unknown
        """
        memory = {"total": -1, "used": -1, "available": -1, "usagePercentage": -1.0}

        try:
            systemMemory = psutil.virtual_memory()

            memory = {
                "total": int(systemMemory.total),
                "used": int(systemMemory.used),
                "available": int(systemMemory.available),
                "usagePercentage": float(systemMemory.percent)
            }
        except Exception:
            memory = {"total": -1, "used": -1, "available": -1, "usagePercentage": -1.0}

        return memory

    @staticmethod
    def get_ram_total_memory():
        """
            method used for get the total memory of the ram, in bytes

                return:
                    int (-1 if the memory is unknown)
        """
        return RamTool.get_ram_memory()["total"]

    @staticmethod
    def get_ram_used_memory():
        """
            method used for get the used memory of the ram, in bytes

                return:
                    int (-1 if the memory is unknown)
        """
        return RamTool.get_ram_memory()["used"]

    @staticmethod
    def get_ram_available_memory():
        """
            method used for get the memory of the ram which can be given to the programs, in bytes

                return:
                    int (-1 if the memory is unknown)
        """
        return RamTool.get_ram_memory()["available"]

    @staticmethod
    def get_ram_usage_percentage():
        """
            method used for get the percentage of the ram used

                return:
                    float (-1.0 if the memory is unknown)
        """
        return RamTool.get_ram_memory()["usagePercentage"]

    @staticmethod
    def get_swap_memory():
        """
            method used for get the memory of the disk used by the system when the ram is full, in bytes

                return:
                    dict (total, used, available, usagePercentage), the values are -1 if the memory is unknown
        """
        memory = {"total": -1, "used": -1, "available": -1, "usagePercentage": -1.0}

        try:
            systemMemory = psutil.swap_memory()

            memory = {
                "total": int(systemMemory.total),
                "used": int(systemMemory.used),
                "available": int(systemMemory.free),
                "usagePercentage": float(systemMemory.percent)
            }
        except Exception:
            memory = {"total": -1, "used": -1, "available": -1, "usagePercentage": -1.0}

        return memory

    """informations methods"""
    @staticmethod
    def get_ram_informations():
        """
            method used for get all the informations of the ram in one time

                return:
                    dict (totalMemory, usedMemory, availableMemory, usagePercentage)
        """
        ramMemory = RamTool.get_ram_memory()

        return {
            "totalMemory": ramMemory["total"],
            "usedMemory": ramMemory["used"],
            "availableMemory": ramMemory["available"],
            "usagePercentage": ramMemory["usagePercentage"]
        }
