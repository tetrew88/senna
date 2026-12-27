"""extra import"""
import json

"""core imports"""
from classes.systems.systemComponents.mainSystemComponent import *
from classes.systems.systemComponents.systemStockages.systemStockage import *

"""basic values"""
BASIC_DESCRIPTION = "instance of main system stockage"
BASIC_CLASS_DESCRIPTION = "class contained all informations of a stockage of the computer which executes the program, searched with the FolderTool and the SystemStockageTool"

class MainSystemStockage(MainSystemComponent, SystemStockage):
    """
        class contained all informations of a stockage of the computer which executes the program, searched with the FolderTool and the SystemStockageTool:
            heritage:
                MainClass
                SystemComponent
                MainSystemComponent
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

                folderPath: str
                includeContent: bool

                componentType: str
                systemId: int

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
                    componentName: name of the component, searched on the computer (str) (readonly)
                    componentType: type of the component, fixed at the creation (str) (readonly)
                    systemId: id of the system associated to the component (int)

                folder informations of the root of the stockage (snapshot of the folder at the last search):
                    includeContent: allow to know if all the subfolders are read for compute the size and the counts at the next search, False by default: all the disk would be read (bool)
                    folderPath: absolute path of the folder, the link itself if the folder is a link (str)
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
                    stockageTotalMemory: total memory in bytes, -1 if it is unknown (int) (readonly)
                    stockageUsedMemory: used memory in bytes, -1 if it is unknown (int) (readonly)
                    stockageAvailableMemory: available memory in bytes, -1 if it is unknown (int) (readonly)
                    stockageUsagePercentage: percentage of the memory used, -1.0 if it is unknown (float) (readonly)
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
                    __init_from_dict__: method used for initialize the class from a dict (return: MainSystemStockage)
                    __init_from_json__: method used for initialize the class from json value (return: MainSystemStockage)
                    __init_from_bytes__: method used for initialize the class from bytes value (return: MainSystemStockage)

                search methods:
                    search_component_informations: method used for search the informations of the component on the computer (return: dict)

                refresh methods:
                    refresh: method used for search again the informations of the stockage and of its folder on the computer (return: bool)

                update methods:
                    update: used for update the class from a dict, the unknown keys are ignored (return: bool)
    """

    def __init__(self, folderPath: str = "", includeContent: bool = False, componentType: str = "mainSystemStockage", systemId: int = 0, id: int = 0, readOnly: bool = True, classType: str = "MainSystemStockage", description: str = BASIC_DESCRIPTION, extraData: dict = None, classId: int = 0, classLevel: int = 0, classCode: int = 0, className: str = "MainSystemStockage", isActive: bool = True, instanceVersion: int = 1, classDescription: str = BASIC_CLASS_DESCRIPTION, tags: list = None, sourceName: str = BASIC_SOURCE_NAME, timeToLive: int = 0, priority: int = 0):
        try:
            SystemStockage.__init__(self,
                                    folderPath=folderPath,
                                    includeContent=includeContent,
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

            self.restore_component_informations(self.search_component_informations())

        except Exception as error:
            raise error

    ###static methods###
    @staticmethod
    def __init_from_dict__(data: dict):
        """
            method used for init the class from a dict, the saved informations are kept

                return:
                    MainSystemStockage
        """
        self = False

        try:
            if MainSystemStockage.check_attribute_type_conformity(data, dict):
                try:
                    self = MainSystemStockage(
                        includeContent=data["includeContent"],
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
                    self.restore_component_informations(data)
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
                    MainSystemStockage
        """
        self = dictData = False

        try:
            dictData = json.loads(data)

            self = MainSystemStockage.__init_from_dict__(dictData)

        except Exception as error:
            raise error

        return self

    @staticmethod
    def __init_from_bytes__(data):
        """
            method used for init the class from a bytes value

                return:
                    MainSystemStockage
        """
        self = dictData = False

        try:
            if MainSystemStockage.check_attribute_type_conformity(data, bytes):
                self = MainSystemStockage.__init_from_json__(data.decode(BYTES_ENCODING))
            else:
                raise TypeError("data must be bytes")

        except Exception as error:
            raise error

        return self

    ###Properties###
    @property
    def folderPath(self):
        return self._folderPath

    @folderPath.setter
    def folderPath(self, value):
        if self.readOnly == False:
            if self.check_attribute_type_conformity(value, str):
                self.restore_folder_informations(self.search_folder_informations(value, self.includeContent))
                self.restore_component_informations(self.search_component_informations())
                self.update_update_informations()
            else:
                raise TypeError("folderPath must be str")
        else:
            raise PermissionError("readOnly class")

    @property
    def stockageTotalMemory(self):
        return self._stockageTotalMemory

    @stockageTotalMemory.setter
    def stockageTotalMemory(self, value):
        raise PermissionError("readOnly attribute")

    @property
    def stockageUsedMemory(self):
        return self._stockageUsedMemory

    @stockageUsedMemory.setter
    def stockageUsedMemory(self, value):
        raise PermissionError("readOnly attribute")

    @property
    def stockageAvailableMemory(self):
        return self._stockageAvailableMemory

    @stockageAvailableMemory.setter
    def stockageAvailableMemory(self, value):
        raise PermissionError("readOnly attribute")

    @property
    def stockageUsagePercentage(self):
        return self._stockageUsagePercentage

    @stockageUsagePercentage.setter
    def stockageUsagePercentage(self, value):
        raise PermissionError("readOnly attribute")

    ###methods###
    """search methods"""
    def search_component_informations(self):
        """
            method used for search the informations of the stockage on the computer with the SystemStockageTool

                return:
                    dict
        """
        informations = SystemStockageTool.get_stockage_informations(self.folderPath)

        return {
            'componentName': informations["name"],
            'componentType': self.componentType,
            'systemId': self.systemId,
            'stockageTotalMemory': informations["totalMemory"],
            'stockageUsedMemory': informations["usedMemory"],
            'stockageAvailableMemory': informations["availableMemory"],
            'stockageUsagePercentage': informations["usagePercentage"]
        }

    """refresh methods"""
    def refresh(self):
        """
            method used for search again the informations of the stockage and of its folder on the computer

                return:
                    bool (True if the search was done, folderExists allow to know if the stockage was found)
        """
        # the change of folderPath does the search of the folder and of the stockage
        return Folder.refresh(self)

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
                # includeContent before folderPath: the search uses it
                if "includeContent" in updateData.keys():
                    self.includeContent = updateData["includeContent"]
                    success = True

                if "folderPath" in updateData.keys():
                    self.folderPath = updateData["folderPath"]
                    success = True

                # the mother updates its own attributes
                if MainSystemComponent.update(self, updateData):
                    success = True

        return success
