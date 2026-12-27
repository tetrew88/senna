"""extra import"""
import json

"""core imports"""
from classes.systems.systemComponents.systemStockages.systemStockage import *

"""basic values"""
BASIC_DESCRIPTION = "instance of ram"
BASIC_CLASS_DESCRIPTION = "class contained all informations of the ram of a system (a stockage without folder: folderPath is always empty)"

class Ram(SystemStockage):
    """
        class contained all informations of the ram of a system (a stockage without folder: folderPath is always empty):
            heritage:
                MainClass
                SystemComponent
                Folder
                SystemStockage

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

                componentName: str
                componentType: str
                systemId: int

                stockageTotalMemory: int
                stockageUsedMemory: int
                stockageAvailableMemory: int
                stockageUsagePercentage: float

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

                component informations:
                    componentName: name of the component (str)
                    componentType: type of the component, fixed at the creation (str) (readonly)
                    systemId: id of the system associated to the component (int)

                folder informations, always empty: a ram has no folder:
                    includeContent: always False (bool)
                    folderPath: always "" (str)
                    folderRealPath: real path of the folder, target of the link if the folder is a link (str) (readonly)
                    folderParentDirectory: path of the parent directory of the folder (str) (readonly)
                    folderName: name of the folder, "" for the root of a disk (str) (readonly)
                    folderPermissions: octal permissions of the folder, "" if the folder is not found (str) (readonly)
                    folderExists: allow to know if the folder was found on the disk (bool) (readonly)
                    folderIsReadable: allow to know if the content of the folder can be listed (bool) (readonly)
                    folderIsWritable: allow to know if the folder is writable (bool) (readonly)
                    folderIsTraversable: allow to know if the elements of the folder can be reached (bool) (readonly)
                    folderIsLink: allow to know if the folder is a symbolic link or a Windows junction (bool) (readonly)
                    folderIsEmpty: allow to know if the folder contains nothing, False if the folder is not found or not readable (bool) (readonly)
                    folderSize: size in bytes of all the files of the folder, at all the levels, -1 if the content is not analyzed (int) (readonly)
                    folderFileCount: number of files of the folder, at all the levels, -1 if the content is not analyzed (int) (readonly)
                    folderSubfolderCount: number of subfolders of the folder, at all the levels, -1 if the content is not analyzed (int) (readonly)
                    folderContentIsComplete: allow to know if all the content was analyzed, False if an element could not be read (the size and the counts are then a minimum) or if the content is not analyzed (bool) (readonly)
                    folderCreationDatetime: creation datetime of the folder (on Linux: last change of the metadata if the system does not give the creation), in UTC (datetime or None) (readonly)
                    folderCreationDatetimeIsoFormat (str) (readonly)
                    folderModificationDatetime: datetime of the last modification of the folder, in UTC (datetime or None) (readonly)
                    folderModificationDatetimeIsoFormat (str) (readonly)
                    folderAccessDatetime: datetime of the last access of the folder, in UTC (datetime or None) (readonly)
                    folderAccessDatetimeIsoFormat (str) (readonly)

                stockage informations:
                    stockageTotalMemory: total memory in bytes, -1 if it is unknown (int)
                    stockageUsedMemory: used memory in bytes, -1 if it is unknown (int)
                    stockageAvailableMemory: available memory in bytes, -1 if it is unknown (int)
                    stockageUsagePercentage: percentage of the memory used, -1.0 if it is unknown (float)
                    strStockageTotalMemory: same value made to be read by a user: "15.9 GB", "" if it is unknown (str) (readonly)
                    strStockageUsedMemory: same value made to be read by a user: "15.9 GB", "" if it is unknown (str) (readonly)
                    strStockageAvailableMemory: same value made to be read by a user: "15.9 GB", "" if it is unknown (str) (readonly)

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
                    check_attribute_type_conformity: method used for check if an attribute has the awaited type (return: bool)
                    __init_from_dict__: method used for initialize the class from a dict (return: Ram)
                    __init_from_json__: method used for initialize the class from json value (return: Ram)
                    __init_from_bytes__: method used for initialize the class from bytes value (return: Ram)

                restore methods:
                    restore_folder_informations: method used for refuse the informations of a real folder (return: bool)
    """

    def __init__(self, componentName: str = "ram", stockageTotalMemory: int = -1, stockageUsedMemory: int = -1, stockageAvailableMemory: int = -1, stockageUsagePercentage: float = -1.0, componentType: str = "ram", systemId: int = 0, id: int = 0, readOnly: bool = True, classType: str = "Ram", description: str = BASIC_DESCRIPTION, extraData: dict = None, classId: int = 0, classLevel: int = 0, classCode: int = 0, className: str = "Ram", isActive: bool = True, instanceVersion: int = 1, classDescription: str = BASIC_CLASS_DESCRIPTION, tags: list = None, sourceName: str = BASIC_SOURCE_NAME, timeToLive: int = 0, priority: int = 0):
        try:
            SystemStockage.__init__(self,
                                    folderPath="",
                                    includeContent=False,
                                    componentName=componentName,
                                    stockageTotalMemory=stockageTotalMemory,
                                    stockageUsedMemory=stockageUsedMemory,
                                    stockageAvailableMemory=stockageAvailableMemory,
                                    stockageUsagePercentage=stockageUsagePercentage,
                                    componentType=componentType,
                                    systemId=systemId,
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
    @staticmethod
    def __init_from_dict__(data: dict):
        """
            method used for init the class from a dict

                return:
                    Ram
        """
        self = False

        try:
            if Ram.check_attribute_type_conformity(data, dict):
                try:
                    self = Ram(
                        componentName=data["componentName"],
                        stockageTotalMemory=data["stockageTotalMemory"],
                        stockageUsedMemory=data["stockageUsedMemory"],
                        stockageAvailableMemory=data["stockageAvailableMemory"],
                        stockageUsagePercentage=data["stockageUsagePercentage"],
                        systemId=data["systemId"],
                        id=data["id"],
                        readOnly=data["readOnly"],
                        classType=data["classType"],
                        description=data["description"],
                        extraData=data["extraData"],
                        classId=data["classId"],
                        classLevel=data["classLevel"],
                        classCode=data["classCode"],
                        className=data["className"],
                        isActive=data["isActive"],
                        instanceVersion=data["instanceVersion"],
                        classDescription=data["classDescription"],
                        tags=data["tags"],
                        sourceName=data["sourceName"],
                        timeToLive=data["timeToLive"],
                        priority=data["priority"]
                    )
                    self.restore_folder_informations(data)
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
                    Ram
        """
        self = dictData = False

        try:
            dictData = json.loads(data)

            self = Ram.__init_from_dict__(dictData)

        except Exception as error:
            raise error

        return self

    @staticmethod
    def __init_from_bytes__(data):
        """
            method used for init the class from a bytes value

                return:
                    Ram
        """
        self = dictData = False

        try:
            if Ram.check_attribute_type_conformity(data, bytes):
                self = Ram.__init_from_json__(data.decode(BYTES_ENCODING))
            else:
                raise TypeError("data must be bytes")

        except Exception as error:
            raise error

        return self

    ###Properties###
    @property
    def includeContent(self):
        return self._includeContent

    @includeContent.setter
    def includeContent(self, value):
        if self.readOnly == False:
            if self.check_attribute_type_conformity(value, bool):
                if value == False:
                    self._includeContent = value
                else:
                    raise ValueError("a ram has no folder")
            else:
                raise TypeError("includeContent must be bool")
        else:
            raise PermissionError("readOnly class")

    @property
    def folderPath(self):
        return self._folderPath

    @folderPath.setter
    def folderPath(self, value):
        if self.readOnly == False:
            if self.check_attribute_type_conformity(value, str):
                if value == "":
                    self._folderPath = value
                else:
                    raise ValueError("a ram has no folder")
            else:
                raise TypeError("folderPath must be str")
        else:
            raise PermissionError("readOnly class")

    ###methods###
    """restore methods"""
    def restore_folder_informations(self, data: dict):
        """
            method used for refuse the informations of a real folder: a ram has no folder

                return:
                    bool
        """
        if data["folderPath"] != "" or data["folderExists"] != False:
            raise ValueError("a ram has no folder")

        return SystemStockage.restore_folder_informations(self, data)
