"""extra import"""
import json

"""core imports"""
from classes.systems.systemComponents.systemComponent import *
from classes.utils.folders.folder import *
from classes.tools.systemTools.systemComponentTools.systemStockageTools.systemStockageTool import SystemStockageTool

"""basic values"""
BASIC_DESCRIPTION = "instance of system stockage"
BASIC_CLASS_DESCRIPTION = "class contained all informations of a stockage of a system (a stockage is also a folder: the root of the disk)"

class SystemStockage(SystemComponent, Folder):
    """
        class contained all informations of a stockage of a system (a stockage is also a folder: the root of the disk):
            heritage:
                MainClass
                SystemComponent
                Folder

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

                folderPath: str
                includeContent: bool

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
                    __init_from_dict__: method used for initialize the class from a dict (return: SystemStockage)
                    __init_from_json__: method used for initialize the class from json value (return: SystemStockage)
                    __init_from_bytes__: method used for initialize the class from bytes value (return: SystemStockage)

                check methods:
                    check_stockageTotalMemory_conformity: method used for check the conformity of the stockageTotalMemory attribute (return: bool)
                    check_stockageUsedMemory_conformity: method used for check the conformity of the stockageUsedMemory attribute (return: bool)
                    check_stockageAvailableMemory_conformity: method used for check the conformity of the stockageAvailableMemory attribute (return: bool)
                    check_stockageUsagePercentage_conformity: method used for check the conformity of the stockageUsagePercentage attribute (return: bool)
                    check_strStockageTotalMemory_conformity: method used for check the conformity of the strStockageTotalMemory attribute (return: bool)
                    check_strStockageUsedMemory_conformity: method used for check the conformity of the strStockageUsedMemory attribute (return: bool)
                    check_strStockageAvailableMemory_conformity: method used for check the conformity of the strStockageAvailableMemory attribute (return: bool)
                    check_attributes_conformity: method used for check the conformity of all attributes of the class (return: bool)

                restore methods:
                    restore_component_informations: method used for set the informations of the component from a dict (return: bool)

                refresh methods:
                    refresh: method used for search again the informations of the folder of the stockage on the disk (return: bool)

                update methods:
                    update: used for update the class from a dict, the unknown keys are ignored (return: bool)

                trans type methods:
                    to_dict: used for trans type the class in dict (return: dict ({} if the class is not conform))
                    from_dict: used for set the class from dict, the class does not change if a data is bad (return: bool)

                base methods:
                    __str__: text of the class (return: str (NOT_CONFORM_TEXT if the class is not conform))
    """

    def __init__(self, folderPath: str = "", includeContent: bool = False, componentName: str = "", stockageTotalMemory: int = -1, stockageUsedMemory: int = -1, stockageAvailableMemory: int = -1, stockageUsagePercentage: float = -1.0, componentType: str = "systemStockage", systemId: int = 0, id: int = 0, readOnly: bool = True, classType: str = "SystemStockage", description: str = BASIC_DESCRIPTION, extraData: dict = None, classId: int = 0, classLevel: int = 0, classCode: int = 0, className: str = "SystemStockage", isActive: bool = True, instanceVersion: int = 1, classDescription: str = BASIC_CLASS_DESCRIPTION, tags: list = None, sourceName: str = BASIC_SOURCE_NAME, timeToLive: int = 0, priority: int = 0):
        try:
            SystemComponent.__init__(self,
                                     componentName=componentName,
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

            # Folder.__init__ is not called: it would initialize a second time the MainClass
            if self.check_attribute_type_conformity(folderPath, str):
                if self.check_attribute_type_conformity(includeContent, bool):
                    self._includeContent = includeContent
                    Folder.restore_folder_informations(self, self.search_folder_informations(folderPath, includeContent))
                else:
                    raise TypeError("includeContent must be bool")
            else:
                raise TypeError("folderPath must be str")

            SystemStockage.restore_component_informations(self, {
                'componentName': componentName,
                'componentType': componentType,
                'systemId': systemId,
                'stockageTotalMemory': stockageTotalMemory,
                'stockageUsedMemory': stockageUsedMemory,
                'stockageAvailableMemory': stockageAvailableMemory,
                'stockageUsagePercentage': stockageUsagePercentage
            })

        except Exception as error:
            raise error

    ###static methods###
    @staticmethod
    def __init_from_dict__(data: dict):
        """
            method used for init the class from a dict, without search on the disk

                return:
                    SystemStockage
        """
        self = False

        try:
            if SystemStockage.check_attribute_type_conformity(data, dict):
                try:
                    self = SystemStockage(
                        includeContent=data["includeContent"],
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
                    SystemStockage
        """
        self = dictData = False

        try:
            dictData = json.loads(data)

            self = SystemStockage.__init_from_dict__(dictData)

        except Exception as error:
            raise error

        return self

    @staticmethod
    def __init_from_bytes__(data):
        """
            method used for init the class from a bytes value

                return:
                    SystemStockage
        """
        self = dictData = False

        try:
            if SystemStockage.check_attribute_type_conformity(data, bytes):
                self = SystemStockage.__init_from_json__(data.decode(BYTES_ENCODING))
            else:
                raise TypeError("data must be bytes")

        except Exception as error:
            raise error

        return self

    ###Properties###
    @property
    def stockageTotalMemory(self):
        return self._stockageTotalMemory

    @stockageTotalMemory.setter
    def stockageTotalMemory(self, value):
        if self.readOnly == False:
            if self.check_attribute_type_conformity(value, int):
                self._stockageTotalMemory = value
                self.update_update_informations()
            else:
                raise TypeError("stockageTotalMemory must be int")
        else:
            raise PermissionError("readOnly class")

    @property
    def stockageUsedMemory(self):
        return self._stockageUsedMemory

    @stockageUsedMemory.setter
    def stockageUsedMemory(self, value):
        if self.readOnly == False:
            if self.check_attribute_type_conformity(value, int):
                self._stockageUsedMemory = value
                self.update_update_informations()
            else:
                raise TypeError("stockageUsedMemory must be int")
        else:
            raise PermissionError("readOnly class")

    @property
    def stockageAvailableMemory(self):
        return self._stockageAvailableMemory

    @stockageAvailableMemory.setter
    def stockageAvailableMemory(self, value):
        if self.readOnly == False:
            if self.check_attribute_type_conformity(value, int):
                self._stockageAvailableMemory = value
                self.update_update_informations()
            else:
                raise TypeError("stockageAvailableMemory must be int")
        else:
            raise PermissionError("readOnly class")

    @property
    def stockageUsagePercentage(self):
        return self._stockageUsagePercentage

    @stockageUsagePercentage.setter
    def stockageUsagePercentage(self, value):
        if self.readOnly == False:
            if self.check_attribute_type_conformity(value, (int, float)):
                self._stockageUsagePercentage = value
                self.update_update_informations()
            else:
                raise TypeError("stockageUsagePercentage must be int or float")
        else:
            raise PermissionError("readOnly class")

    @property
    def strStockageTotalMemory(self):
        return SystemStockageTool.format_memory(self.stockageTotalMemory)

    @strStockageTotalMemory.setter
    def strStockageTotalMemory(self, value):
        raise PermissionError("readOnly attribute")

    @property
    def strStockageUsedMemory(self):
        return SystemStockageTool.format_memory(self.stockageUsedMemory)

    @strStockageUsedMemory.setter
    def strStockageUsedMemory(self, value):
        raise PermissionError("readOnly attribute")

    @property
    def strStockageAvailableMemory(self):
        return SystemStockageTool.format_memory(self.stockageAvailableMemory)

    @strStockageAvailableMemory.setter
    def strStockageAvailableMemory(self, value):
        raise PermissionError("readOnly attribute")

    ###methods###
    """check methods"""
    def check_stockageTotalMemory_conformity(self):
        """
            method used for check the stockageTotalMemory attribute conformity

                return:
                    bool
        """
        stockageTotalMemoryIsConform = False

        if self.check_attribute_type_conformity(self.stockageTotalMemory, int):
            stockageTotalMemoryIsConform = True

        return stockageTotalMemoryIsConform

    def check_stockageUsedMemory_conformity(self):
        """
            method used for check the stockageUsedMemory attribute conformity

                return:
                    bool
        """
        stockageUsedMemoryIsConform = False

        if self.check_attribute_type_conformity(self.stockageUsedMemory, int):
            stockageUsedMemoryIsConform = True

        return stockageUsedMemoryIsConform

    def check_stockageAvailableMemory_conformity(self):
        """
            method used for check the stockageAvailableMemory attribute conformity

                return:
                    bool
        """
        stockageAvailableMemoryIsConform = False

        if self.check_attribute_type_conformity(self.stockageAvailableMemory, int):
            stockageAvailableMemoryIsConform = True

        return stockageAvailableMemoryIsConform

    def check_stockageUsagePercentage_conformity(self):
        """
            method used for check the stockageUsagePercentage attribute conformity

                return:
                    bool
        """
        stockageUsagePercentageIsConform = False

        if self.check_attribute_type_conformity(self.stockageUsagePercentage, (int, float)):
            stockageUsagePercentageIsConform = True

        return stockageUsagePercentageIsConform

    def check_strStockageTotalMemory_conformity(self):
        """
            method used for check the strStockageTotalMemory attribute conformity

                return:
                    bool
        """
        strStockageTotalMemoryIsConform = False

        if self.check_attribute_type_conformity(self.strStockageTotalMemory, str):
            strStockageTotalMemoryIsConform = True

        return strStockageTotalMemoryIsConform

    def check_strStockageUsedMemory_conformity(self):
        """
            method used for check the strStockageUsedMemory attribute conformity

                return:
                    bool
        """
        strStockageUsedMemoryIsConform = False

        if self.check_attribute_type_conformity(self.strStockageUsedMemory, str):
            strStockageUsedMemoryIsConform = True

        return strStockageUsedMemoryIsConform

    def check_strStockageAvailableMemory_conformity(self):
        """
            method used for check the strStockageAvailableMemory attribute conformity

                return:
                    bool
        """
        strStockageAvailableMemoryIsConform = False

        if self.check_attribute_type_conformity(self.strStockageAvailableMemory, str):
            strStockageAvailableMemoryIsConform = True

        return strStockageAvailableMemoryIsConform

    def check_attributes_conformity(self):
        """
            method used for check the conformity of all attributes of the class

                return:
                    bool
        """
        attributesAreConform = False

        if SystemComponent.check_attributes_conformity(self) and Folder.check_attributes_conformity(self):
            if (self.check_stockageTotalMemory_conformity()
                    and self.check_stockageUsedMemory_conformity()
                    and self.check_stockageAvailableMemory_conformity()
                    and self.check_stockageUsagePercentage_conformity()
                    and self.check_strStockageTotalMemory_conformity()
                    and self.check_strStockageUsedMemory_conformity()
                    and self.check_strStockageAvailableMemory_conformity()):
                attributesAreConform = True

        return attributesAreConform

    """restore methods"""
    def restore_component_informations(self, data: dict):
        """
            method used for set the informations of the component from a dict

                return:
                    bool
        """
        if self.check_attribute_type_conformity(data["stockageTotalMemory"], int) == False:
            raise TypeError("stockageTotalMemory must be int")

        if self.check_attribute_type_conformity(data["stockageUsedMemory"], int) == False:
            raise TypeError("stockageUsedMemory must be int")

        if self.check_attribute_type_conformity(data["stockageAvailableMemory"], int) == False:
            raise TypeError("stockageAvailableMemory must be int")

        if self.check_attribute_type_conformity(data["stockageUsagePercentage"], (int, float)) == False:
            raise TypeError("stockageUsagePercentage must be int or float")

        SystemComponent.restore_component_informations(self, data)

        self._stockageTotalMemory = data["stockageTotalMemory"]
        self._stockageUsedMemory = data["stockageUsedMemory"]
        self._stockageAvailableMemory = data["stockageAvailableMemory"]
        self._stockageUsagePercentage = data["stockageUsagePercentage"]

        return True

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

                if "stockageTotalMemory" in updateData.keys():
                    self.stockageTotalMemory = updateData["stockageTotalMemory"]
                    success = True

                if "stockageUsedMemory" in updateData.keys():
                    self.stockageUsedMemory = updateData["stockageUsedMemory"]
                    success = True

                if "stockageAvailableMemory" in updateData.keys():
                    self.stockageAvailableMemory = updateData["stockageAvailableMemory"]
                    success = True

                if "stockageUsagePercentage" in updateData.keys():
                    self.stockageUsagePercentage = updateData["stockageUsagePercentage"]
                    success = True

                # the mother updates its own attributes
                if SystemComponent.update(self, updateData):
                    success = True

        return success

    """trans type methods"""
    def to_dict(self, excludeChecksum: bool = False):
        """
            method used for trans type the class in dict

                return:
                    dict ({} if the class is not conform)
        """
        superData = folderData = False
        data = {}

        if self.check_conformity():
            superData = SystemComponent.to_dict(self, excludeChecksum)
            folderData = Folder.to_dict(self, excludeChecksum)

            if self.check_attribute_type_conformity(superData, dict) and self.check_attribute_type_conformity(folderData, dict):
                data = {
                    'stockageTotalMemory': self.stockageTotalMemory,
                    'stockageUsedMemory': self.stockageUsedMemory,
                    'stockageAvailableMemory': self.stockageAvailableMemory,
                    'stockageUsagePercentage': self.stockageUsagePercentage
                }

                data.update(folderData)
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
                    self.includeContent = data['includeContent']
                    self.restore_folder_informations(data)

                    # last call: it can lock the class
                    if SystemComponent.from_dict(self, data):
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
            return (f"{SystemComponent.__str__(self)}\
                includeContent: {self.includeContent}\n\
                folderPath: {self.folderPath}\n\
                folderRealPath: {self.folderRealPath}\n\
                folderParentDirectory: {self.folderParentDirectory}\n\
                folderName: {self.folderName}\n\
                folderPermissions: {self.folderPermissions}\n\
                folderExists: {self.folderExists}\n\
                folderIsReadable: {self.folderIsReadable}\n\
                folderIsWritable: {self.folderIsWritable}\n\
                folderIsTraversable: {self.folderIsTraversable}\n\
                folderIsLink: {self.folderIsLink}\n\
                folderIsEmpty: {self.folderIsEmpty}\n\
                folderSize: {self.folderSize}\n\
                folderFileCount: {self.folderFileCount}\n\
                folderSubfolderCount: {self.folderSubfolderCount}\n\
                folderContentIsComplete: {self.folderContentIsComplete}\n\
                folderCreationDatetimeIsoFormat: {self.folderCreationDatetimeIsoFormat}\n\
                folderModificationDatetimeIsoFormat: {self.folderModificationDatetimeIsoFormat}\n\
                folderAccessDatetimeIsoFormat: {self.folderAccessDatetimeIsoFormat}\n\
                stockageTotalMemory: {self.stockageTotalMemory}\n\
                stockageUsedMemory: {self.stockageUsedMemory}\n\
                stockageAvailableMemory: {self.stockageAvailableMemory}\n\
                stockageUsagePercentage: {self.stockageUsagePercentage}\n\
                strStockageTotalMemory: {self.strStockageTotalMemory}\n\
                strStockageUsedMemory: {self.strStockageUsedMemory}\n\
                strStockageAvailableMemory: {self.strStockageAvailableMemory}\n")
        else:
            return NOT_CONFORM_TEXT
