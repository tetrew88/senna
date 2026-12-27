"""extra import"""
import configparser
import copy
import json
import re
import tomllib

"""core imports"""
from globalValues import TEXT_BOM
from classes.utils.files.file import *
from classes.tools.fileTools.jsonFileTool import JsonFileTool

"""basic values"""
BASIC_DESCRIPTION = "instance of config file"
BASIC_CLASS_DESCRIPTION = "class contained all informations of a config file of the disk"

class ConfigFile(File):
    """
        class contained all informations of a config file of the disk, whatever its format (json, ini, toml, env), searched with the FileTool and the JsonFileTool:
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

                config informations (snapshot of the config at the last search, the values of the config are never kept, the content is read whatever includeChecksum):
                    configFormat: format of the config found from the name of the file (json, ini, toml, env, yaml), "" if the format is not known (str) (readonly)
                    configIsValid: allow to know if the keys of the config can be read in its format, always False for yaml (no reader in python) (bool) (readonly)
                    configKeys: name of the keys of the root in the order of the file, name of the sections for ini (list(str)) (readonly)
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
                    __init_from_dict__: method used for initialize the class from a dict, without search on the disk (return: ConfigFile)
                    __init_from_json__: method used for initialize the class from json value, without search on the disk (return: ConfigFile)
                    __init_from_bytes__: method used for initialize the class from bytes value, without search on the disk (return: ConfigFile)
                    normalize_path: method used for get the absolute path of a file without follow the link (return: str)
                    search_config_format: method used for search the format of the config from the name of the file (return: str)
                    read_env_keys: method used for read the name of the keys of an env content (return: list, False if the content is not valid)
                    read_config_keys: method used for read the name of the keys of the root of a config file (return: list, False if the reading failed)
                    search_config_informations: method used for search the informations of the config of a file on the disk (return: dict)
                    search_file_informations: method used for search all the informations of a config file on the disk (return: dict)

                check methods:
                    check_configFormat_conformity: method used for check the conformity of the configFormat attribute (return: bool)
                    check_configIsValid_conformity: method used for check the conformity of the configIsValid attribute (return: bool)
                    check_configKeys_conformity: method used for check the conformity of the configKeys attribute (return: bool)
                    check_configRequiredKeys_conformity: method used for check the conformity of the configRequiredKeys attribute (return: bool)
                    check_configMissingKeys_conformity: method used for check the conformity of the configMissingKeys attribute (return: bool)
                    check_configIsComplete_conformity: method used for check the conformity of the configIsComplete attribute (return: bool)
                    check_attributes_conformity: method used for check the conformity of all attributes of the class (return: bool)

                restore methods:
                    restore_file_informations: method used for set the informations of the file and of the config from a dict (return: bool)

                update methods:
                    update: used for update the class, a new filePath search the informations of the new file (return: bool)

                trans type methods:
                    to_dict: used for trans type the class in dict (return: dict ({} if the class is not conform))
                    from_dict: used for set the class from dict, without search on the disk (return: bool)

                base methods:
                    __str__: text of the class (return: str (NOT_CONFORM_TEXT if the class is not conform))
    """

    def __init__(self, filePath: str = "", includeChecksum: bool = True, configRequiredKeys: list = None, id: int = 0, readOnly: bool = True, classType: str = "ConfigFile", description: str = BASIC_DESCRIPTION, extraData: dict = None, classId: int = 0, classLevel: int = 0, classCode: int = 0, className: str = "ConfigFile", isActive: bool = True, instanceVersion: int = 1, classDescription: str = BASIC_CLASS_DESCRIPTION, tags: list = None, sourceName: str = BASIC_SOURCE_NAME, timeToLive: int = 0, priority: int = 0):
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
                    ConfigFile
        """
        self = False

        try:
            if ConfigFile.check_attribute_type_conformity(data, dict):
                try:
                    self = ConfigFile(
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
                    ConfigFile
        """
        self = dictData = False

        try:
            dictData = json.loads(data)

            self = ConfigFile.__init_from_dict__(dictData)

        except Exception as error:
            raise error

        return self

    @staticmethod
    def __init_from_bytes__(data):
        """
            method used for init the class from a bytes value

                return:
                    ConfigFile
        """
        self = dictData = False

        try:
            if ConfigFile.check_attribute_type_conformity(data, bytes):
                self = ConfigFile.__init_from_json__(data.decode(BYTES_ENCODING))
            else:
                raise TypeError("data must be bytes")

        except Exception as error:
            raise error

        return self

    @staticmethod
    def search_config_format(filePath: str):
        """
            method used for search the format of the config from the name of the file

                return:
                    str ("" if the format is not known)
        """
        configFormat = ""
        fileName = FileTool.get_file_name(filePath).lower()

        if fileName.endswith(".env"):
            configFormat = "env"
        else:
            for awaitedFormat, extensions in [("json", (".json",)), ("ini", (".ini", ".cfg")), ("toml", (".toml",)), ("yaml", (".yaml", ".yml"))]:
                if fileName.endswith(extensions):
                    configFormat = awaitedFormat

            # .env.local, .env.production...
            if configFormat == "" and fileName.startswith(".env."):
                configFormat = "env"

        return configFormat

    @staticmethod
    def read_env_keys(content: str):
        """
            method used for read the name of the keys of an env content
            (one doubtful line refuse all the content: a piece of a value on several lines must never be taken for a key)

                return:
                    list (False if the content is not valid)
        """
        closingQuotes = {'"': r'(?:[^"\\]|\\.|\\$)*"', "'": r"[^']*'"}
        keys = []
        quote = ""

        for line in content.split("\n"):
            value = line

            if quote == "":
                if line.strip() == "" or line.strip().startswith("#"):
                    continue

                keyValue = re.fullmatch(r"\s*(?:export\s+)?([A-Za-z_][A-Za-z0-9_.-]*)\s*=\s*(.*)", line)

                if keyValue is None:
                    return False

                if keyValue.group(1) not in keys:
                    keys.append(keyValue.group(1))

                if keyValue.group(2)[:1] in closingQuotes:
                    quote = keyValue.group(2)[0]
                    value = keyValue.group(2)[1:]

            # a value between quotes continues on the next lines until its closing quote
            if quote != "":
                closing = re.match(closingQuotes[quote], value)

                if closing is not None:
                    if re.fullmatch(r"\s*(?:#.*)?", value[closing.end():]) is None:
                        return False

                    quote = ""

        if quote != "":
            keys = False

        return keys

    @staticmethod
    def read_config_keys(filePath: str, configFormat: str):
        """
            method used for read the name of the keys of the root of a config file (name of the sections for ini)
            (the error of the reader is never given: it can contain a piece of the config)

                return:
                    list (False if the reading failed or if the format has no reader)
        """
        keys = False

        if configFormat == "json":
            jsonData = JsonFileTool.read_json_file(filePath)

            if ConfigFile.check_attribute_type_conformity(jsonData, dict):
                keys = list(jsonData.keys())

        elif configFormat in ("ini", "toml", "env"):
            content = FileTool.read_file(filePath)

            if ConfigFile.check_attribute_type_conformity(content, str):
                # some Windows editors add a BOM at the beginning of the file
                content = content.removeprefix(TEXT_BOM)

                try:
                    if configFormat == "ini":
                        iniReader = configparser.RawConfigParser(allow_no_value=True)
                        iniReader.read_string(content)
                        keys = iniReader.sections()
                    elif configFormat == "toml":
                        keys = list(tomllib.loads(content).keys())
                    else:
                        keys = ConfigFile.read_env_keys(content)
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
        configFormat = ConfigFile.search_config_format(filePath)
        configKeys = ConfigFile.read_config_keys(filePath, configFormat)
        configIsValid = ConfigFile.check_attribute_type_conformity(configKeys, list)

        return {
            'configFormat': configFormat,
            'configIsValid': configIsValid,
            'configKeys': configKeys if configIsValid else []
        }

    @staticmethod
    def search_file_informations(filePath: str, includeChecksum: bool = True):
        """
            method used for search all the informations of a config file on the disk with the FileTool and the JsonFileTool

                return:
                    dict
        """
        informations = File.search_file_informations(filePath, includeChecksum)
        informations.update(ConfigFile.search_config_informations(informations["filePath"]))

        return informations

    ###Properties###
    @property
    def configFormat(self):
        return self._configFormat

    @configFormat.setter
    def configFormat(self, value):
        raise PermissionError("readOnly attribute")

    @property
    def configIsValid(self):
        return self._configIsValid

    @configIsValid.setter
    def configIsValid(self, value):
        raise PermissionError("readOnly attribute")

    @property
    def configKeys(self):
        return copy.deepcopy(self._configKeys)

    @configKeys.setter
    def configKeys(self, value):
        raise PermissionError("readOnly attribute")

    @property
    def configRequiredKeys(self):
        return copy.deepcopy(self._configRequiredKeys)

    @configRequiredKeys.setter
    def configRequiredKeys(self, value):
        if self.readOnly == False:
            if self.check_attribute_type_conformity(value, list) and all(self.check_attribute_type_conformity(key, str) for key in value):
                self._configRequiredKeys = copy.deepcopy(value)
                self.update_update_informations()
            else:
                raise TypeError("configRequiredKeys must be list of str")
        else:
            raise PermissionError("readOnly class")

    @property
    def configMissingKeys(self):
        return [key for key in self.configRequiredKeys if key not in self.configKeys]

    @configMissingKeys.setter
    def configMissingKeys(self, value):
        raise PermissionError("readOnly attribute")

    @property
    def configIsComplete(self):
        return self.configIsValid and self.configMissingKeys == []

    @configIsComplete.setter
    def configIsComplete(self, value):
        raise PermissionError("readOnly attribute")

    ###methods###
    """check methods"""
    def check_configFormat_conformity(self):
        """
            method used for check the configFormat attribute conformity

                return:
                    bool
        """
        configFormatIsConform = False

        if self.check_attribute_type_conformity(self.configFormat, str):
            configFormatIsConform = True

        return configFormatIsConform

    def check_configIsValid_conformity(self):
        """
            method used for check the configIsValid attribute conformity

                return:
                    bool
        """
        configIsValidIsConform = False

        if self.check_attribute_type_conformity(self.configIsValid, bool):
            configIsValidIsConform = True

        return configIsValidIsConform

    def check_configKeys_conformity(self):
        """
            method used for check the configKeys attribute conformity

                return:
                    bool
        """
        configKeysIsConform = False

        if (self.check_attribute_type_conformity(self.configKeys, list)
                and all(self.check_attribute_type_conformity(key, str) for key in self.configKeys)):
            configKeysIsConform = True

        return configKeysIsConform

    def check_configRequiredKeys_conformity(self):
        """
            method used for check the configRequiredKeys attribute conformity

                return:
                    bool
        """
        configRequiredKeysIsConform = False

        if (self.check_attribute_type_conformity(self.configRequiredKeys, list)
                and all(self.check_attribute_type_conformity(key, str) for key in self.configRequiredKeys)):
            configRequiredKeysIsConform = True

        return configRequiredKeysIsConform

    def check_configMissingKeys_conformity(self):
        """
            method used for check the configMissingKeys attribute conformity

                return:
                    bool
        """
        configMissingKeysIsConform = False

        if (self.check_attribute_type_conformity(self.configMissingKeys, list)
                and all(self.check_attribute_type_conformity(key, str) for key in self.configMissingKeys)):
            configMissingKeysIsConform = True

        return configMissingKeysIsConform

    def check_configIsComplete_conformity(self):
        """
            method used for check the configIsComplete attribute conformity

                return:
                    bool
        """
        configIsCompleteIsConform = False

        if self.check_attribute_type_conformity(self.configIsComplete, bool):
            configIsCompleteIsConform = True

        return configIsCompleteIsConform

    def check_attributes_conformity(self):
        """
            method used for check the conformity of all attributes of the class

                return:
                    bool
        """
        attributesAreConform = False

        if File.check_attributes_conformity(self):
            if (self.check_configFormat_conformity() and self.check_configIsValid_conformity()
                    and self.check_configKeys_conformity() and self.check_configRequiredKeys_conformity()
                    and self.check_configMissingKeys_conformity() and self.check_configIsComplete_conformity()):
                attributesAreConform = True

        return attributesAreConform

    """restore methods"""
    def restore_file_informations(self, data: dict):
        """
            method used for set the informations of the file and of the config from a dict, without search on the disk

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

        if File.restore_file_informations(self, data):
            self._configFormat = data["configFormat"]
            self._configIsValid = data["configIsValid"]
            self._configKeys = copy.deepcopy(data["configKeys"])
            success = True

        return success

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
                if "configRequiredKeys" in updateData.keys():
                    self.configRequiredKeys = updateData["configRequiredKeys"]
                    success = True

                # the mother updates its own attributes
                if File.update(self, updateData):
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
                    self.configRequiredKeys = data['configRequiredKeys']

                    if File.from_dict(self, data):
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
            return (f"{File.__str__(self)}\
                configFormat: {self.configFormat}\n\
                configIsValid: {self.configIsValid}\n\
                configKeys: {self.configKeys}\n\
                configRequiredKeys: {self.configRequiredKeys}\n\
                configMissingKeys: {self.configMissingKeys}\n\
                configIsComplete: {self.configIsComplete}\n")
        else:
            return NOT_CONFORM_TEXT