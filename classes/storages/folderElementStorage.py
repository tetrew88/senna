"""extra import"""
import os
import re

"""core imports"""
from classes.storages.elementStorage import *
from classes.tools.fileTools.jsonFileTool import JsonFileTool
from classes.tools.folderTools.folderTool import FolderTool

"""basic values"""
BASIC_DESCRIPTION = "instance of folder element storage"
BASIC_CLASS_DESCRIPTION = "class which keeps elements in a folder: one json file by element, easy to read and modify by the user"

class FolderElementStorage(ElementStorage):
    """
        class which keeps elements in a folder: one json file by element, easy to read and modify by the user:

            the uuid of an element is the name of its file, without ".json": a user can add, modify or remove an element with its files explorer

            nothing is encrypted: never use it for something secret (see EncryptedElementStorage)
            a damaged file is ignored and never erased: the user can repair it

            example:
                storage = FolderElementStorage(folderPath="/home/senna/.senna/graphicThemes", storageName="graphicThemes", readOnly=False)
                storage.save_element({"uuid": "my theme", "themeColors": {"accent": "#2fd6f7"}})     # writes "my theme.json"
                storage.read_elements()

            heritage:
                MainClass
                ElementStorage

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

                storageName: str
                folderPath: str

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

                folder element storage informations:
                    folderPath: path of the folder of the elements, it is created at the first change (str)
                    storageName: name of the storage, written in its events, example: "domiciles" (str)
                    storageIsOpen: allow to know if the storage was opened (bool) (readonly)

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
                    __init_from_dict__: method used for initialize the class from a dict, written in MainClass (return: FolderElementStorage)
                    __init_from_json__: method used for initialize the class from json value, written in MainClass (return: FolderElementStorage)
                    __init_from_bytes__: method used for initialize the class from bytes value, written in MainClass (return: FolderElementStorage)
                    check_file_name_conformity: method used for check if a uuid can be the name of a file on all the systems, without leaving the folder (return: bool)

                check methods:
                    check_folderPath_conformity: method used for check the folderPath attribute conformity (return: bool)
                    check_attributes_conformity: method used for check the conformity of all attributes of the class (return: bool)

                folder methods:
                    get_element_path: method used for get the path of the file of an element (return: str ("" if the uuid can not be the name of a file))
                    is_ready: method used for know if the elements can be read and written now: a folder which does not exist yet is an empty storage (return: bool)
                    check_element_conformity: method used for check if a value can be kept: a dict whose uuid can be the name of a file (return: bool)
                    read_data: method used for read all the files of the folder, in alphabetical order: a damaged one is ignored (return: dict ({"elements": list(dict)}, None if the folder can not be read))
                    write_data: method used for write the files which changed, and remove the ones of the removed elements (a damaged file stays) (return: bool (False if a file can not be written or removed))
                    get_data_version: method used for know if a file changed since the last reading, without reading them again (return: str (None if the folder can not be read))

                update methods:
                    update: method used for update the class from a dict: the keys are the names of the attributes, the unknown keys are ignored (return: bool)

                trans type methods:
                    to_dict: method used for trans type the class in dict (return: dict ({} if the class is not conform))
                    from_dict: method used for set the class from dict, the class does not change if a data is bad (return: bool)

                base methods:
                    __str__: method used for get the text of the class (return: str (NOT_CONFORM_TEXT if the class is not conform))
    """

    def __init__(self, folderPath: str = "", storageName: str = "", id: int = 0, readOnly: bool = True, classType: str = "FolderElementStorage", description: str = BASIC_DESCRIPTION, extraData: dict = None, classId: int = 0, classLevel: int = 0, classCode: int = 0, className: str = "FolderElementStorage", isActive: bool = True, instanceVersion: int = 1, classDescription: str = BASIC_CLASS_DESCRIPTION, tags: list = None, sourceName: str = BASIC_SOURCE_NAME, timeToLive: int = 0, priority: int = 0):
        try:
            ElementStorage.__init__(self,
                                    storageName=storageName,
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

            if self.check_attribute_type_conformity(folderPath, str):
                self._folderPath = folderPath
            else:
                raise TypeError("folderPath must be str")

        except Exception as error:
            raise error

    ###static methods###
    """file name methods"""
    @staticmethod
    def check_file_name_conformity(name: str):
        """
            method used for check if a uuid can be the name of a file on all the systems, without leaving the folder

                return:
                    bool
        """
        nameIsConform = False

        if MainClass.check_attribute_type_conformity(name, str) and 0 < len(name) <= 100:
            # names refused by Windows: CON, NUL, COM1...
            isReserved = re.fullmatch(r"(con|prn|aux|nul|com\d|lpt\d)(\..*)?", name.lower()) is not None
            nameIsConform = isReserved == False and name.isprintable() and name[0] not in ". " and name[-1] not in ". " and re.search(r'[<>:"/\\|?*]', name) is None

        return nameIsConform

    ###Properties###
    @property
    def folderPath(self):
        return self._folderPath

    @folderPath.setter
    def folderPath(self, value):
        if self.readOnly == False:
            if self.check_attribute_type_conformity(value, str):
                self._folderPath = value
                self.update_update_informations()
            else:
                raise TypeError("folderPath must be str")
        else:
            raise PermissionError("readOnly class")

    ###methods###
    """check methods"""
    def check_folderPath_conformity(self):
        """
            method used for check the folderPath attribute conformity

                return:
                    bool
        """
        folderPathIsConform = False

        if self.check_attribute_type_conformity(self.folderPath, str):
            folderPathIsConform = True

        return folderPathIsConform

    def check_attributes_conformity(self):
        """
            method used for check the conformity of all attributes of the class

                return:
                    bool
        """
        attributesAreConform = False

        if ElementStorage.check_attributes_conformity(self):
            if all([self.check_folderPath_conformity()]):
                attributesAreConform = True

        return attributesAreConform

    """folder methods"""
    def get_element_path(self, elementUuid: str):
        """
            method used for get the path of the file of an element

                return:
                    str ("" if the uuid can not be the name of a file)
        """
        path = ""

        if self.folderPath != "" and FolderElementStorage.check_file_name_conformity(elementUuid):
            path = os.path.join(self.folderPath, f"{elementUuid}.json")

        return path

    def is_ready(self):
        """
            method used for know if the elements can be read and written now: a folder which does not exist yet is an empty storage

                return:
                    bool
        """
        return self.folderPath != "" and (os.path.isdir(self.folderPath) or os.path.exists(self.folderPath) == False)

    def check_element_conformity(self, element: dict):
        """
            method used for check if a value can be kept: a dict whose uuid can be the name of a file

                return:
                    bool
        """
        return ElementStorage.check_element_conformity(self, element) and FolderElementStorage.check_file_name_conformity(element["uuid"])

    def read_data(self):
        """
            method used for read all the files of the folder, in alphabetical order: a damaged one is ignored

                return:
                    dict ({"elements": list(dict)}, None if the folder can not be read)
        """
        data = None

        if self.is_ready():
            try:
                names = []

                if os.path.isdir(self.folderPath):
                    names = sorted(os.listdir(self.folderPath), key=str.lower)

                data = {"elements": []}

                for name in names:
                    elementUuid, extension = os.path.splitext(name)

                    if extension == ".json" and FolderElementStorage.check_file_name_conformity(elementUuid):
                        element = JsonFileTool.read_json_file(os.path.join(self.folderPath, name), defaultValue=None)

                        if self.check_attribute_type_conformity(element, dict):
                            # the name of the file is the uuid, even if the user wrote something else in it
                            data["elements"].append({**element, "uuid": elementUuid})
            except OSError as error:
                data = None

        return data

    def write_data(self, data: dict):
        """
            method used for write the files which changed, and remove the ones of the removed elements (a damaged file stays)

                return:
                    bool (False if a file can not be written or removed)
        """
        success = False
        savedData = self.read_data()

        if savedData is not None and all(self.check_element_conformity(element) for element in data["elements"]):
            success = os.path.isdir(self.folderPath) or FolderTool.create_folder(self.folderPath, createParents=True) == True
            savedElements = {element["uuid"]: element for element in savedData["elements"]}
            newUuids = [element["uuid"] for element in data["elements"]]

            for element in data["elements"]:
                if success and savedElements.get(element["uuid"]) != element:
                    content = {name: value for name, value in element.items() if name != "uuid"}
                    success = JsonFileTool.write_json_file(self.get_element_path(element["uuid"]), content)

            for elementUuid in savedElements:
                if success and elementUuid not in newUuids:
                    try:
                        os.remove(self.get_element_path(elementUuid))
                    except OSError as error:
                        success = False

        return success

    def get_data_version(self):
        """
            method used for know if a file changed since the last reading, without reading them again

                return:
                    str (None if the folder can not be read)
        """
        version = None

        try:
            if os.path.isdir(self.folderPath):
                files = [(entry.name, entry.stat().st_mtime_ns, entry.stat().st_size) for entry in os.scandir(self.folderPath) if entry.name.endswith(".json")]
                version = str(sorted(files))
        except OSError as error:
            version = None

        return version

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
                for key in ["folderPath"]:
                    if key in updateData.keys():
                        setattr(self, key, updateData[key])
                        success = True

                # the mother updates its own attributes
                if ElementStorage.update(self, updateData):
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
            superData = ElementStorage.to_dict(self, excludeChecksum)

            if self.check_attribute_type_conformity(superData, dict):
                data = {
                    'folderPath': self.folderPath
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
                    self.folderPath = data['folderPath']

                    if ElementStorage.from_dict(self, data):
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
            return (f"{ElementStorage.__str__(self)}\
                folderPath: {self.folderPath}\n")
        else:
            return NOT_CONFORM_TEXT
