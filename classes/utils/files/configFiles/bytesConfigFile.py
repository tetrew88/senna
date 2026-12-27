"""extra import"""
import codecs
import copy
import json

"""core imports"""
from classes.utils.files.bytesFile import *
from classes.utils.files.configFiles.configFile import *
from classes.tools.fileTools.bytesFileTool import BytesFileTool
from classes.tools.fileTools.jsonFileTool import JsonFileTool

"""basic values"""
BASIC_DESCRIPTION = "instance of bytes config file"
BASIC_CLASS_DESCRIPTION = "class contained all informations of a bytes config file of the disk"

class BytesConfigFile(BytesFile, ConfigFile):
    """
        class contained all informations of a bytes config file of the disk, searched with the FileTool and the BytesFileTool:
            heritage:
                MainClass
                File
                BytesFile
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

                bytes informations (snapshot of the content at the last search, the bytes of the file are never kept, only the beginning of the file is read, whatever includeChecksum):
                    bytesIsAnalyzed: allow to know if the beginning of the file was read, False if the file is not found or not readable (bool) (readonly)
                    bytesFormat: format recognized with the first bytes, whatever the extension (png, pdf, zip, exe...: see BYTES_FORMAT_SIGNATURES), "" if the format is not recognized (str) (readonly)
                    bytesIsBinary: allow to know if the content is binary, False for a text, an empty file or a file not analyzed (bool) (readonly)

                config informations (snapshot of the config at the last search, the values of the config are never kept, the content is read whatever includeChecksum):
                    configFormat: format of the config, always bytes whatever the name of the file (str) (readonly)
                    configIsValid: allow to know if the content is a config in bytes: a json object encoded with BYTES_ENCODING, the writing of to_bytes (bool) (readonly)
                    configKeys: name of the keys of the root in the order of the file (list(str)) (readonly)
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
                    __init_from_dict__: method used for initialize the class from a dict, without search on the disk (return: BytesConfigFile)
                    __init_from_json__: method used for initialize the class from json value, without search on the disk (return: BytesConfigFile)
                    __init_from_bytes__: method used for initialize the class from bytes value, without search on the disk (return: BytesConfigFile)
                    normalize_path: method used for get the absolute path of a file without follow the link (return: str)
                    search_config_format: method used for search the format of the config (return: str)
                    read_config_keys: method used for read the name of the keys of the root of a config in bytes (return: list, False if the reading failed)
                    search_config_informations: method used for search the informations of the config of a file on the disk (return: dict)
                    search_file_informations: method used for search all the informations of a bytes config file on the disk (return: dict)

                check methods:
                    check_attributes_conformity: method used for check the conformity of all attributes of the class (return: bool)

                restore methods:
                    restore_file_informations: method used for set the informations of the file, of the bytes and of the config from a dict (return: bool)

                trans type methods:
                    to_dict: used for trans type the class in dict (return: dict ({} if the class is not conform))

                base methods:
                    __str__: text of the class (return: str (NOT_CONFORM_TEXT if the class is not conform))
    """

    def __init__(self, filePath: str = "", includeChecksum: bool = True, configRequiredKeys: list = None, id: int = 0, readOnly: bool = True, classType: str = "BytesConfigFile", description: str = BASIC_DESCRIPTION, extraData: dict = None, classId: int = 0, classLevel: int = 0, classCode: int = 0, className: str = "BytesConfigFile", isActive: bool = True, instanceVersion: int = 1, classDescription: str = BASIC_CLASS_DESCRIPTION, tags: list = None, sourceName: str = BASIC_SOURCE_NAME, timeToLive: int = 0, priority: int = 0):
        try:
            BytesFile.__init__(self,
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
                    BytesConfigFile
        """
        self = False

        try:
            if BytesConfigFile.check_attribute_type_conformity(data, dict):
                try:
                    self = BytesConfigFile(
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
                    BytesConfigFile
        """
        self = dictData = False

        try:
            dictData = json.loads(data)

            self = BytesConfigFile.__init_from_dict__(dictData)

        except Exception as error:
            raise error

        return self

    @staticmethod
    def __init_from_bytes__(data):
        """
            method used for init the class from a bytes value

                return:
                    BytesConfigFile
        """
        self = dictData = False

        try:
            if BytesConfigFile.check_attribute_type_conformity(data, bytes):
                self = BytesConfigFile.__init_from_json__(data.decode(BYTES_ENCODING))
            else:
                raise TypeError("data must be bytes")

        except Exception as error:
            raise error

        return self

    @staticmethod
    def search_config_format(filePath: str):
        """
            method used for search the format of the config, always bytes whatever the name of the file

                return:
                    str
        """
        return "bytes"

    @staticmethod
    def read_config_keys(filePath: str, configFormat: str = "bytes"):
        """
            method used for read the name of the keys of the root of a config in bytes: a json object encoded with BYTES_ENCODING, the writing of to_bytes
            (the error of the reader is never given: it can contain a piece of the config)

                return:
                    list (False if the reading failed or if the format is not bytes)
        """
        keys = False

        if configFormat == "bytes":
            sample = BytesConfigFile.read_bytes_sample(filePath)

            if BytesConfigFile.check_attribute_type_conformity(sample, bytes):
                # an object always begins with {: a big file of another type is never loaded in memory
                beginning = sample.removeprefix(codecs.BOM_UTF8).lstrip(b" \t\r\n")

                if beginning == b"" or beginning.startswith(b"{"):
                    content = BytesFileTool.read_bytes_file(filePath)

                    if BytesConfigFile.check_attribute_type_conformity(content, bytes):
                        try:
                            # some Windows editors add a BOM at the beginning of the file
                            configData = json.loads(content.removeprefix(codecs.BOM_UTF8).decode(BYTES_ENCODING), parse_constant=JsonFileTool.refuse_json_constant)

                            if BytesConfigFile.check_attribute_type_conformity(configData, dict):
                                keys = list(configData.keys())
                        except Exception:
                            keys = False

        return keys

    @staticmethod
    def search_config_informations(filePath: str):
        """
            method used for search the informations of the config of a file on the disk

                return:
                    dict
        """
        configFormat = BytesConfigFile.search_config_format(filePath)
        configKeys = BytesConfigFile.read_config_keys(filePath, configFormat)
        configIsValid = BytesConfigFile.check_attribute_type_conformity(configKeys, list)

        return {
            'configFormat': configFormat,
            'configIsValid': configIsValid,
            'configKeys': configKeys if configIsValid else []
        }

    @staticmethod
    def search_file_informations(filePath: str, includeChecksum: bool = True):
        """
            method used for search all the informations of a bytes config file on the disk with the FileTool and the BytesFileTool

                return:
                    dict
        """
        informations = BytesFile.search_file_informations(filePath, includeChecksum)
        informations.update(BytesConfigFile.search_config_informations(informations["filePath"]))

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

        if BytesFile.check_attributes_conformity(self):
            if (self.check_configFormat_conformity() and self.check_configIsValid_conformity()
                    and self.check_configKeys_conformity() and self.check_configRequiredKeys_conformity()
                    and self.check_configMissingKeys_conformity() and self.check_configIsComplete_conformity()):
                attributesAreConform = True

        return attributesAreConform

    """restore methods"""
    def restore_file_informations(self, data: dict):
        """
            method used for set the informations of the file, of the bytes and of the config from a dict, without search on the disk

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

        if BytesFile.restore_file_informations(self, data):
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
            superData = BytesFile.to_dict(self, excludeChecksum)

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
            return (f"{BytesFile.__str__(self)}\
                configFormat: {self.configFormat}\n\
                configIsValid: {self.configIsValid}\n\
                configKeys: {self.configKeys}\n\
                configRequiredKeys: {self.configRequiredKeys}\n\
                configMissingKeys: {self.configMissingKeys}\n\
                configIsComplete: {self.configIsComplete}\n")
        else:
            return NOT_CONFORM_TEXT