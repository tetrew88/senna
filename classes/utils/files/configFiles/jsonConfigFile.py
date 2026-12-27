"""extra import"""
import copy
import json

"""core imports"""
from classes.utils.files.jsonFile import *
from classes.utils.files.configFiles.configFile import *

"""basic values"""
BASIC_DESCRIPTION = "instance of json config file"
BASIC_CLASS_DESCRIPTION = "class contained all informations of a json config file of the disk"

class JsonConfigFile(JsonFile, ConfigFile):
    """
        class contained all informations of a json config file of the disk, searched with the FileTool and the JsonFileTool:
            heritage:
                MainClass
                File
                JsonFile
                ConfigFile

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
                configRequiredKeys: list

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

                config informations (snapshot of the config at the last search, the values of the config are never kept, the content is read whatever includeChecksum):
                    configFormat: format of the config, always json whatever the name of the file (str: json) (readonly)
                    configIsValid: allow to know if the config can be read, the root of the json must be an object (bool) (readonly)
                    configKeys: name of the keys of the config, same as jsonKeys (list(str)) (readonly)
                    configRequiredKeys: name of the keys of the root who must be in the config (list(str))
                    configMissingKeys: name of the required keys who are not in the config (list(str)) (readonly)
                    configIsComplete: allow to know if the config is valid and contains all the required keys (bool) (readonly)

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
                    __init_from_dict__: method used for initialize the class from a dict, without search on the disk (return: JsonConfigFile)
                    __init_from_json__: method used for initialize the class from json value, without search on the disk (return: JsonConfigFile)
                    __init_from_bytes__: method used for initialize the class from bytes value, without search on the disk (return: JsonConfigFile)
                    normalize_path: method used for get the absolute path of a file without follow the link (return: str)
                    search_config_format: method used for search the format of the config (return: str)
                    search_config_informations: method used for search the informations of the config of a file on the disk (return: dict)
                    search_file_informations: method used for search all the informations of a json config file on the disk (return: dict)

                check methods:
                    check_attributes_conformity: method used for check the conformity of all attributes of the class (return: bool)

                restore methods:
                    restore_file_informations: method used for set the informations of the file, of the json and of the config from a dict (return: bool)

                trans type methods:
                    to_dict: used for trans type the class in dict (return: dict ({} if the class is not conform))

                base methods:
                    __str__: text of the class (return: str (NOT_CONFORM_TEXT if the class is not conform))
    """

    def __init__(self, filePath: str = "", includeChecksum: bool = True, configRequiredKeys: list = None, id: int = 0, readOnly: bool = True, classType: str = "JsonConfigFile", description: str = BASIC_DESCRIPTION, extraData: dict = None, classId: int = 0, classLevel: int = 0, classCode: int = 0, className: str = "JsonConfigFile", isActive: bool = True, instanceVersion: int = 1, classDescription: str = BASIC_CLASS_DESCRIPTION, tags: list = None, sourceName: str = BASIC_SOURCE_NAME, timeToLive: int = 0, priority: int = 0):
        try:
            JsonFile.__init__(self,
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

            if configRequiredKeys is None or (self.check_attribute_type_conformity(configRequiredKeys, list) and all(self.check_attribute_type_conformity(key, str) for key in configRequiredKeys)):
                self._configRequiredKeys = [] if configRequiredKeys is None else copy.deepcopy(configRequiredKeys)
            else:
                raise TypeError("configRequiredKeys must be list of str")

        except Exception as error:
            raise error

    ###static methods###
    @staticmethod
    def __init_from_dict__(data: dict):
        """
            method used for init the class from a dict

                return:
                    JsonConfigFile
        """
        self = False

        try:
            if JsonConfigFile.check_attribute_type_conformity(data, dict):
                try:
                    self = JsonConfigFile(
                        id=data["id"],
                        includeChecksum=data["includeChecksum"],
                        configRequiredKeys=data["configRequiredKeys"],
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
                    JsonConfigFile
        """
        self = dictData = False

        try:
            dictData = json.loads(data)

            self = JsonConfigFile.__init_from_dict__(dictData)

        except Exception as error:
            raise error

        return self

    @staticmethod
    def __init_from_bytes__(data):
        """
            method used for init the class from a bytes value

                return:
                    JsonConfigFile
        """
        self = dictData = False

        try:
            if JsonConfigFile.check_attribute_type_conformity(data, bytes):
                self = JsonConfigFile.__init_from_json__(data.decode(BYTES_ENCODING))
            else:
                raise TypeError("data must be bytes")

        except Exception as error:
            raise error

        return self

    @staticmethod
    def search_config_format(filePath: str):
        """
            method used for search the format of the config, always json whatever the name of the file

                return:
                    str
        """
        return "json"

    @staticmethod
    def search_config_informations(filePath: str, jsonInformations: dict = None):
        """
            method used for search the informations of the config of a file on the disk
            (jsonInformations: informations already searched by search_json_informations, for read the file only once)

                return:
                    dict
        """
        if jsonInformations is None:
            jsonInformations = JsonConfigFile.search_json_informations(filePath)

        return {
            'configFormat': JsonConfigFile.search_config_format(filePath),
            'configIsValid': jsonInformations["jsonRootType"] == "object",
            'configKeys': copy.deepcopy(jsonInformations["jsonKeys"])
        }

    @staticmethod
    def search_file_informations(filePath: str, includeChecksum: bool = True):
        """
            method used for search all the informations of a json config file on the disk with the FileTool and the JsonFileTool

                return:
                    dict
        """
        informations = JsonFile.search_file_informations(filePath, includeChecksum)
        informations.update(JsonConfigFile.search_config_informations(informations["filePath"], informations))

        return informations

    ###methods###
    """check methods"""
    def check_attributes_conformity(self):
        """
            method used for check the conformity of all attributes of the class

                return:
                    bool
        """
        attributesAreConform = False

        if JsonFile.check_attributes_conformity(self):
            if (self.check_configFormat_conformity() and self.check_configIsValid_conformity()
                    and self.check_configKeys_conformity() and self.check_configRequiredKeys_conformity()
                    and self.check_configMissingKeys_conformity() and self.check_configIsComplete_conformity()):
                attributesAreConform = True

        return attributesAreConform

    """restore methods"""
    def restore_file_informations(self, data: dict):
        """
            method used for set the informations of the file, of the json and of the config from a dict, without search on the disk

                return:
                    bool
        """
        success = False

        if self.check_attribute_type_conformity(data["configFormat"], str) == False:
            raise TypeError("configFormat must be str")

        if self.check_attribute_type_conformity(data["configIsValid"], bool) == False:
            raise TypeError("configIsValid must be bool")

        if (self.check_attribute_type_conformity(data["configKeys"], list) == False
                or not all(self.check_attribute_type_conformity(key, str) for key in data["configKeys"])):
            raise TypeError("configKeys must be list of str")

        if JsonFile.restore_file_informations(self, data):
            self._configFormat = data["configFormat"]
            self._configIsValid = data["configIsValid"]
            self._configKeys = copy.deepcopy(data["configKeys"])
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
            superData = JsonFile.to_dict(self, excludeChecksum)

            if self.check_attribute_type_conformity(superData, dict):
                data = {
                    'configFormat': self.configFormat,
                    'configIsValid': self.configIsValid,
                    'configKeys': self.configKeys,
                    'configRequiredKeys': self.configRequiredKeys,
                    'configMissingKeys': self.configMissingKeys,
                    'configIsComplete': self.configIsComplete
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
            return (f"{JsonFile.__str__(self)}\
                configFormat: {self.configFormat}\n\
                configIsValid: {self.configIsValid}\n\
                configKeys: {self.configKeys}\n\
                configRequiredKeys: {self.configRequiredKeys}\n\
                configMissingKeys: {self.configMissingKeys}\n\
                configIsComplete: {self.configIsComplete}\n")
        else:
            return NOT_CONFORM_TEXT