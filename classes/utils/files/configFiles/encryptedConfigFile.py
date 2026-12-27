"""extra import"""
import codecs
import copy
import json

"""core imports"""
from classes.utils.files.encryptedFile import *
from classes.utils.files.configFiles.configFile import *
from classes.tools.fileTools.encryptedFileTool import EncryptedFileTool
from classes.tools.fileTools.jsonFileTool import JsonFileTool

"""basic values"""
BASIC_DESCRIPTION = "instance of encrypted config file"
BASIC_CLASS_DESCRIPTION = "class contained all informations of an encrypted config file of the disk"

class EncryptedConfigFile(EncryptedFile, ConfigFile):
    """
        class contained all informations of an encrypted config file of the disk, searched with the FileTool and the EncryptedFileTool:
            heritage:
                MainClass
                File
                EncryptedFile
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

                encrypted informations (the content of the file and the secret key are never kept):
                    encryptedIsAnalyzed: allow to know if the content was decrypted with the good secret key at the last search, see analyze (bool) (readonly)
                    encryptedFormat: method of encryption recognized with the first bytes (SEN1: see ENCRYPTION_MARK), "" if the file is not encrypted by senna (str) (readonly)
                    encryptedIsValid: allow to know if the file looks like a complete encrypted file, it does not say if the content can be decrypted (bool) (readonly)

                config informations (the keys are known only after analyze, which needs the secret key, the values of the config are never kept):
                    configFormat: format of the config, always encrypted whatever the name of the file (str) (readonly)
                    configIsValid: allow to know if the decrypted content is a config: a json object encoded with BYTES_ENCODING, always False before analyze (bool) (readonly)
                    configKeys: name of the keys of the root in the order of the file, [] before analyze (list(str)) (readonly)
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

            (without the secret key, only the outside of the file is known: analyze reads the content with the secret key)
            (the secret key is never kept by the class: it is given to each method, and it is never in to_dict)
            (a locked class can read the config, but it can not write it: see readOnly)

            methods:
                __init__: init of the class, search the informations of the file on the disk

                static methods:
                    check_attribute_type_conformity: method used for check if an attribute has the awaited type (return: bool)
                    __init_from_dict__: method used for initialize the class from a dict, without search on the disk, written in MainClass (return: EncryptedConfigFile)
                    __init_from_json__: method used for initialize the class from json value, without search on the disk, written in MainClass (return: EncryptedConfigFile)
                    __init_from_bytes__: method used for initialize the class from bytes value, without search on the disk, written in MainClass (return: EncryptedConfigFile)
                    normalize_path: method used for get the absolute path of a file without follow the link (return: str)
                    search_config_format: method used for search the format of the config (return: str)
                    convert_content_to_config: method used for convert a decrypted content to a config (return: dict, False if the content is not a config)
                    convert_config_to_content: method used for convert a config to a content ready to be encrypted (return: bytes, False if the config is not conform)
                    read_config_keys: method used for read the name of the keys of the root of an encrypted config (return: list, False if the reading failed)
                    search_config_informations: method used for search the informations of the config known without the secret key (return: dict)
                    search_content_informations: method used for search the informations known only with the secret key (return: dict)
                    search_file_informations: method used for search all the informations of an encrypted config file on the disk (return: dict)

                check methods:
                    check_attributes_conformity: method used for check the conformity of all attributes of the class (return: bool)

                restore methods:
                    restore_file_informations: method used for set the informations of the file, of the encryption and of the config from a dict (return: bool)

                content methods:
                    read_config: method used for read and decrypt the config (return: dict, defaultValue if the reading failed)
                    write_config: method used for encrypt a config and write it to the file (return: bool)

                trans type methods:
                    to_dict: used for trans type the class in dict (return: dict ({} if the class is not conform))

                base methods:
                    __str__: text of the class (return: str (NOT_CONFORM_TEXT if the class is not conform))
    """

    def __init__(self, filePath: str = "", includeChecksum: bool = True, configRequiredKeys: list = None, id: int = 0, readOnly: bool = True, classType: str = "EncryptedConfigFile", description: str = BASIC_DESCRIPTION, extraData: dict = None, classId: int = 0, classLevel: int = 0, classCode: int = 0, className: str = "EncryptedConfigFile", isActive: bool = True, instanceVersion: int = 1, classDescription: str = BASIC_CLASS_DESCRIPTION, tags: list = None, sourceName: str = BASIC_SOURCE_NAME, timeToLive: int = 0, priority: int = 0):
        try:
            EncryptedFile.__init__(self,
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
    def search_config_format(filePath: str):
        """
            method used for search the format of the config, always encrypted whatever the name of the file

                return:
                    str
        """
        return "encrypted"

    @staticmethod
    def convert_content_to_config(content: bytes):
        """
            method used for convert a decrypted content to a config: a json object encoded with BYTES_ENCODING
            (the error of the reader is never given: it can contain a piece of the config)

                return:
                    dict (False if the content is not a config)
        """
        config = False

        if EncryptedConfigFile.check_attribute_type_conformity(content, bytes):
            try:
                # some Windows editors add a BOM at the beginning of the file
                configData = json.loads(content.removeprefix(codecs.BOM_UTF8).decode(BYTES_ENCODING), parse_constant=JsonFileTool.refuse_json_constant)

                if EncryptedConfigFile.check_attribute_type_conformity(configData, dict):
                    config = configData
            except Exception:
                config = False

        return config

    @staticmethod
    def convert_config_to_content(config: dict):
        """
            method used for convert a config to a content ready to be encrypted: a json object encoded with BYTES_ENCODING

                return:
                    bytes (False if the config is not conform)
        """
        content = False

        if (EncryptedConfigFile.check_attribute_type_conformity(config, dict)
                and all(EncryptedConfigFile.check_attribute_type_conformity(key, str) for key in config.keys())):
            try:
                content = json.dumps(config, ensure_ascii=False, allow_nan=False).encode(BYTES_ENCODING)
            except Exception:
                content = False

        return content

    @staticmethod
    def read_config_keys(filePath: str, configFormat: str = "encrypted", secretKey: str = ""):
        """
            method used for read the name of the keys of the root of an encrypted config

                return:
                    list (False if the reading failed, if the format is not encrypted or if the secret key is not the good one)
        """
        keys = False

        if configFormat == "encrypted":
            config = EncryptedConfigFile.convert_content_to_config(EncryptedFileTool.read_encrypted_file(filePath, secretKey))

            if EncryptedConfigFile.check_attribute_type_conformity(config, dict):
                keys = list(config.keys())

        return keys

    @staticmethod
    def search_config_informations(filePath: str):
        """
            method used for search the informations of the config known without the secret key: only its format

                return:
                    dict
        """
        return {
            'configFormat': EncryptedConfigFile.search_config_format(filePath),
            'configIsValid': False,
            'configKeys': []
        }

    @staticmethod
    def search_content_informations(filePath: str, secretKey: str):
        """
            method used for search the informations known only with the secret key: the keys of the config
            (a content which is decrypted but which is not a config is analyzed, and not valid)

                return:
                    dict
        """
        informations = EncryptedFile.search_content_informations(filePath, secretKey)
        configKeys = EncryptedConfigFile.read_config_keys(filePath, secretKey=secretKey)
        configIsValid = EncryptedConfigFile.check_attribute_type_conformity(configKeys, list)

        informations.update({
            'configIsValid': configIsValid,
            'configKeys': configKeys if configIsValid else []
        })

        return informations

    @staticmethod
    def search_file_informations(filePath: str, includeChecksum: bool = True):
        """
            method used for search all the informations of an encrypted config file on the disk with the FileTool and the EncryptedFileTool

                return:
                    dict
        """
        informations = EncryptedFile.search_file_informations(filePath, includeChecksum)
        informations.update(EncryptedConfigFile.search_config_informations(informations["filePath"]))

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

        if EncryptedFile.check_attributes_conformity(self):
            if (self.check_configFormat_conformity() and self.check_configIsValid_conformity()
                    and self.check_configKeys_conformity() and self.check_configRequiredKeys_conformity()
                    and self.check_configMissingKeys_conformity() and self.check_configIsComplete_conformity()):
                attributesAreConform = True

        return attributesAreConform

    """restore methods"""
    def restore_file_informations(self, data: dict):
        """
            method used for set the informations of the file, of the encryption and of the config from a dict, without search on the disk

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

        if EncryptedFile.restore_file_informations(self, data):
            self._configFormat = data["configFormat"]
            self._configIsValid = data["configIsValid"]
            self._configKeys = copy.deepcopy(data["configKeys"])
            success = True

        return success

    """content methods"""
    def read_config(self, secretKey: str, defaultValue=False):
        """
            method used for read and decrypt the config, its values are not kept by the class
            (an empty config return {}: compare with defaultValue for recognize a failure)

                return:
                    dict (defaultValue if the reading failed)
        """
        config = self.convert_content_to_config(self.read_content(secretKey))

        if config is False:
            config = defaultValue

        return config

    def write_config(self, config: dict, secretKey: str):
        """
            method used for encrypt a config and write it to the file, then the informations of the class are searched again
            (the previous config is replaced, the file is created if it does not exist, but not its directory)

                return:
                    bool (False if the class is locked, if the config is not conform or if the writing failed)
        """
        # False if the config is not conform: write_content refuses it
        return self.write_content(self.convert_config_to_content(config), secretKey)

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
            superData = EncryptedFile.to_dict(self, excludeChecksum)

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
            return (f"{EncryptedFile.__str__(self)}\
                configFormat: {self.configFormat}\n\
                configIsValid: {self.configIsValid}\n\
                configKeys: {self.configKeys}\n\
                configRequiredKeys: {self.configRequiredKeys}\n\
                configMissingKeys: {self.configMissingKeys}\n\
                configIsComplete: {self.configIsComplete}\n")
        else:
            return NOT_CONFORM_TEXT