"""extra import"""
import copy
import json

"""core imports"""
from classes.utils.files.file import *
from classes.tools.fileTools.jsonFileTool import JsonFileTool

"""basic values"""
BASIC_DESCRIPTION = "instance of json file"
BASIC_CLASS_DESCRIPTION = "class contained all informations of a json file of the disk"

class JsonFile(File):
    """
        class contained all informations of a json file of the disk, searched with the FileTool and the JsonFileTool:
            heritage:
                MainClass
                File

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

                filePath: str
                includeChecksum: bool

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

                file informations (snapshot of the file at the last search):
                    includeChecksum: allow to know if the content of the file is read for compute fileChecksum at the next search (bool)
                    filePath: absolute path of the file, the link itself if the file is a symbolic link (str)
                    fileRealPath: real path of the file, target of the link if the file is a symbolic link (str) (readonly)
                    fileDirectory: path of the parent directory of the file (str) (readonly)
                    fileName: name of the file with the extension (str) (readonly)
                    fileBaseName: name of the file without the extension (str) (readonly)
                    fileExtension: extension of the file (str) (readonly)
                    fileSize: size of the file in bytes, -1 if the file is not found (int) (readonly)
                    filePermissions: octal permissions of the file, "" if the file is not found (str) (readonly)
                    fileChecksum: SHA-256 checksum of the content of the file, "" if not computed (str) (readonly)
                    fileExists: allow to know if the file was found on the disk (bool) (readonly)
                    fileIsReadable: allow to know if the file is readable (bool) (readonly)
                    fileIsWritable: allow to know if the file is writable (bool) (readonly)
                    fileIsExecutable: allow to know if the file is executable (bool) (readonly)
                    fileIsSymlink: allow to know if the file is a symbolic link (bool) (readonly)
                    fileCreationDatetime: creation datetime of the file (on Linux: last change of the metadata if the system does not give the creation), in UTC (datetime or None) (readonly)
                    fileCreationDatetimeIsoFormat (str) (readonly)
                    fileModificationDatetime: datetime of the last modification of the file, in UTC (datetime or None) (readonly)
                    fileModificationDatetimeIsoFormat (str) (readonly)
                    fileAccessDatetime: datetime of the last access of the file, in UTC (datetime or None) (readonly)
                    fileAccessDatetimeIsoFormat (str) (readonly)

                json informations (snapshot of the json at the last search, the values of the json are never kept, the content is read whatever includeChecksum):
                    jsonIsValid: allow to know if the content of the file is valid json, False if the file is not found (bool) (readonly)
                    jsonRootType: json type of the root (object, array, string, number, boolean, null), "" if the json is not valid (str) (readonly)
                    jsonKeys: name of the keys of the root in the order of the file, [] if the root is not an object (list(str)) (readonly)
                    jsonLength: number of elements of the root, -1 if the root is not an object or an array (int) (readonly)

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
                __init__: init of the class, search the informations of the file on the disk

                static methods:
                    check_attribute_type_conformity: method used for check if an attribute has the awaited type (return: bool)
                    __init_from_dict__: method used for initialize the class from a dict, without search on the disk (return: JsonFile)
                    __init_from_json__: method used for initialize the class from json value, without search on the disk (return: JsonFile)
                    __init_from_bytes__: method used for initialize the class from bytes value, without search on the disk (return: JsonFile)
                    normalize_path: method used for get the absolute path of a file without follow the link (return: str)
                    search_json_informations: method used for search the informations of the json of a file on the disk (return: dict)
                    search_file_informations: method used for search all the informations of a json file on the disk (return: dict)

                check methods:
                    check_jsonIsValid_conformity: method used for check the conformity of the jsonIsValid attribute (return: bool)
                    check_jsonRootType_conformity: method used for check the conformity of the jsonRootType attribute (return: bool)
                    check_jsonKeys_conformity: method used for check the conformity of the jsonKeys attribute (return: bool)
                    check_jsonLength_conformity: method used for check the conformity of the jsonLength attribute (return: bool)
                    check_attributes_conformity: method used for check the conformity of all attributes of the class (return: bool)

                restore methods:
                    restore_file_informations: method used for set the informations of the file and of the json from a dict (return: bool)

                trans type methods:
                    to_dict: used for trans type the class in dict (return: dict ({} if the class is not conform))

                base methods:
                    __str__: text of the class (return: str (NOT_CONFORM_TEXT if the class is not conform))
    """

    def __init__(self, filePath: str = "", includeChecksum: bool = True, id: int = 0, readOnly: bool = True, classType: str = "JsonFile", description: str = BASIC_DESCRIPTION, extraData: dict = None, classId: int = 0, classLevel: int = 0, classCode: int = 0, className: str = "JsonFile", isActive: bool = True, instanceVersion: int = 1, classDescription: str = BASIC_CLASS_DESCRIPTION, tags: list = None, sourceName: str = BASIC_SOURCE_NAME, timeToLive: int = 0, priority: int = 0):
        try:
            File.__init__(self,
                          filePath=filePath,
                          includeChecksum=includeChecksum,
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
                    JsonFile
        """
        self = False

        try:
            if JsonFile.check_attribute_type_conformity(data, dict):
                try:
                    self = JsonFile(
                        id=data["id"],
                        includeChecksum=data["includeChecksum"],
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
                    self.restore_file_informations(data)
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
                    JsonFile
        """
        self = dictData = False

        try:
            dictData = json.loads(data)

            self = JsonFile.__init_from_dict__(dictData)

        except Exception as error:
            raise error

        return self

    @staticmethod
    def __init_from_bytes__(data):
        """
            method used for init the class from a bytes value

                return:
                    JsonFile
        """
        self = dictData = False

        try:
            if JsonFile.check_attribute_type_conformity(data, bytes):
                self = JsonFile.__init_from_json__(data.decode(BYTES_ENCODING))
            else:
                raise TypeError("data must be bytes")

        except Exception as error:
            raise error

        return self

    @staticmethod
    def search_json_informations(filePath: str):
        """
            method used for search the informations of the json of a file on the disk with the JsonFileTool

                return:
                    dict
        """
        failedRead = object()
        jsonRootType = ""
        jsonKeys = []
        jsonLength = -1

        # false, null, {} and [] are valid json: only failedRead is a failure
        jsonData = JsonFileTool.read_json_file(filePath, defaultValue=failedRead)

        if jsonData is not failedRead:
            if JsonFile.check_attribute_type_conformity(jsonData, dict):
                jsonRootType = "object"
                jsonKeys = list(jsonData.keys())
                jsonLength = len(jsonData)
            elif JsonFile.check_attribute_type_conformity(jsonData, list):
                jsonRootType = "array"
                jsonLength = len(jsonData)
            elif JsonFile.check_attribute_type_conformity(jsonData, str):
                jsonRootType = "string"
            # before number: a bool is also an int in python
            elif JsonFile.check_attribute_type_conformity(jsonData, bool):
                jsonRootType = "boolean"
            elif jsonData is None:
                jsonRootType = "null"
            else:
                jsonRootType = "number"

        return {
            'jsonIsValid': jsonData is not failedRead,
            'jsonRootType': jsonRootType,
            'jsonKeys': jsonKeys,
            'jsonLength': jsonLength
        }

    @staticmethod
    def search_file_informations(filePath: str, includeChecksum: bool = True):
        """
            method used for search all the informations of a json file on the disk with the FileTool and the JsonFileTool

                return:
                    dict
        """
        informations = File.search_file_informations(filePath, includeChecksum)
        informations.update(JsonFile.search_json_informations(informations["filePath"]))

        return informations

    ###Properties###
    @property
    def jsonIsValid(self):
        return self._jsonIsValid

    @jsonIsValid.setter
    def jsonIsValid(self, value):
        raise PermissionError("readOnly attribute")

    @property
    def jsonRootType(self):
        return self._jsonRootType

    @jsonRootType.setter
    def jsonRootType(self, value):
        raise PermissionError("readOnly attribute")

    @property
    def jsonKeys(self):
        return copy.deepcopy(self._jsonKeys)

    @jsonKeys.setter
    def jsonKeys(self, value):
        raise PermissionError("readOnly attribute")

    @property
    def jsonLength(self):
        return self._jsonLength

    @jsonLength.setter
    def jsonLength(self, value):
        raise PermissionError("readOnly attribute")

    ###methods###
    """check methods"""
    def check_jsonIsValid_conformity(self):
        """
            method used for check the jsonIsValid attribute conformity

                return:
                    bool
        """
        jsonIsValidIsConform = False

        if self.check_attribute_type_conformity(self.jsonIsValid, bool):
            jsonIsValidIsConform = True

        return jsonIsValidIsConform

    def check_jsonRootType_conformity(self):
        """
            method used for check the jsonRootType attribute conformity

                return:
                    bool
        """
        jsonRootTypeIsConform = False

        if self.check_attribute_type_conformity(self.jsonRootType, str):
            jsonRootTypeIsConform = True

        return jsonRootTypeIsConform

    def check_jsonKeys_conformity(self):
        """
            method used for check the jsonKeys attribute conformity

                return:
                    bool
        """
        jsonKeysIsConform = False

        if (self.check_attribute_type_conformity(self.jsonKeys, list)
                and all(self.check_attribute_type_conformity(key, str) for key in self.jsonKeys)):
            jsonKeysIsConform = True

        return jsonKeysIsConform

    def check_jsonLength_conformity(self):
        """
            method used for check the jsonLength attribute conformity

                return:
                    bool
        """
        jsonLengthIsConform = False

        if self.check_attribute_type_conformity(self.jsonLength, int):
            jsonLengthIsConform = True

        return jsonLengthIsConform

    def check_attributes_conformity(self):
        """
            method used for check the conformity of all attributes of the class

                return:
                    bool
        """
        attributesAreConform = False

        if File.check_attributes_conformity(self):
            if (self.check_jsonIsValid_conformity() and self.check_jsonRootType_conformity()
                    and self.check_jsonKeys_conformity() and self.check_jsonLength_conformity()):
                attributesAreConform = True

        return attributesAreConform

    """restore methods"""
    def restore_file_informations(self, data: dict):
        """
            method used for set the informations of the file and of the json from a dict, without search on the disk

                return:
                    bool
        """
        success = False

        if self.check_attribute_type_conformity(data["jsonIsValid"], bool) == False:
            raise TypeError("jsonIsValid must be bool")

        if self.check_attribute_type_conformity(data["jsonRootType"], str) == False:
            raise TypeError("jsonRootType must be str")

        if (self.check_attribute_type_conformity(data["jsonKeys"], list) == False
                or not all(self.check_attribute_type_conformity(key, str) for key in data["jsonKeys"])):
            raise TypeError("jsonKeys must be list of str")

        if self.check_attribute_type_conformity(data["jsonLength"], int) == False:
            raise TypeError("jsonLength must be int")

        if File.restore_file_informations(self, data):
            self._jsonIsValid = data["jsonIsValid"]
            self._jsonRootType = data["jsonRootType"]
            self._jsonKeys = copy.deepcopy(data["jsonKeys"])
            self._jsonLength = data["jsonLength"]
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
            superData = File.to_dict(self, excludeChecksum)

            if self.check_attribute_type_conformity(superData, dict):
                data = {
                    'jsonIsValid': self.jsonIsValid,
                    'jsonRootType': self.jsonRootType,
                    'jsonKeys': self.jsonKeys,
                    'jsonLength': self.jsonLength
                }

                # add the attributes of the mother
                data.update(superData)

        return data

    """base methods"""
    def __str__(self):
        """
            method used for get the text of the class

                return:
                    str (NOT_CONFORM_TEXT if the class is not conform)
        """
        if self.check_conformity():
            return (f"{File.__str__(self)}\
                jsonIsValid: {self.jsonIsValid}\n\
                jsonRootType: {self.jsonRootType}\n\
                jsonKeys: {self.jsonKeys}\n\
                jsonLength: {self.jsonLength}\n")
        else:
            return NOT_CONFORM_TEXT