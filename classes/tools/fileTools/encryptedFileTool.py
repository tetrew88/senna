"""extra import"""
from pathlib import Path

"""core imports"""
from globalValues import ENCRYPTION_MARK
from globalValues import ENCRYPTION_NONCE_LENGTH
from globalValues import ENCRYPTION_TAG_LENGTH
from classes.tools.encryptionTools.encryptionTool import EncryptionTool
from classes.tools.fileTools.bytesFileTool import BytesFileTool
from classes.tools.fileTools.fileTool import *

"""basic values"""
BASIC_DESCRIPTION = "instance of encrypted file tool"
BASIC_CLASS_DESCRIPTION = "class contained all basic information/functinality of an encrypted file tool"

class EncryptedFileTool(FileTool):
    """
        class contained all basic information/functionality of an encrypted file tool:
            heritage:
                MainClass
                Tool
                FileTool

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
                    toolType: category/type of the tool (str: encryptedFileTool)
                    toolName: name of the tool (str: EncryptedFileTool)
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

            (the content of the file is encrypted with the EncryptionTool: without the secret key, the file can not be read)
            (the secret key is never kept by the tool: it is given to each method)
            (all the content is loaded in memory: this tool is not made for very big files, like videos)

            methods:
                __init__: init of the class, raise an error if a value is not conform

                static methods:
                    check methods:
                        check_attribute_type_conformity: method used for check if an attribute has the awaited type (return: bool)

                    init methods:
                        __init_from_dict__: method used for initialize the class from a dict, written in MainClass (return: EncryptedFileTool)
                        __init_from_json__: method used for initialize the class from json value, written in MainClass (return: EncryptedFileTool)
                        __init_from_bytes__: method used for initialize the class from bytes value, written in MainClass (return: EncryptedFileTool)

                    is methods:
                        is_encrypted_file: method used for know if a file looks like a file encrypted by senna, only its beginning is read (return: bool)

                    read methods:
                        read_encrypted_file: method used for read and decrypt the content of the file (return: bytes, defaultValue if the reading failed or if the secret key is not the good one)

                    write methods:
                        write_encrypted_file: method used for encrypt a content and write it to the file (return: bool)
    """

    def __init__(self, toolId: int = 7, toolType: str = "encryptedFileTool", toolName: str = "EncryptedFileTool", toolVersion: str = "1.0.0", toolConfig: dict = None, id: int = 0, readOnly: bool = True, classType: str = "EncryptedFileTool", description: str = BASIC_DESCRIPTION, extraData: dict = None, classId: int = 0, classLevel: int = 0, classCode: int = 0, className: str = "EncryptedFileTool", isActive: bool = True, instanceVersion: int = 1, classDescription: str = BASIC_CLASS_DESCRIPTION, tags: list = None, sourceName: str = BASIC_SOURCE_NAME, timeToLive: int = 0, priority: int = 0):
        try:
            FileTool.__init__(self,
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
    """is methods"""
    @staticmethod
    def is_encrypted_file(filePath: str):
        """
            method used for know if a file looks like a file encrypted by senna: good first bytes and sufficient size
            (only the beginning of the file is read, it does not say if the content can be decrypted: read_encrypted_file does it)

                return:
                    bool
        """
        fileIsEncrypted = False

        if EncryptedFileTool.file_exists(filePath):
            try:
                with Path(filePath).open("rb") as fileHandle:
                    beginning = fileHandle.read(len(ENCRYPTION_MARK) + ENCRYPTION_NONCE_LENGTH + ENCRYPTION_TAG_LENGTH)

                fileIsEncrypted = EncryptionTool.check_encrypted_data_conformity(beginning)
            except Exception:
                fileIsEncrypted = False

        return fileIsEncrypted

    """read methods"""
    @staticmethod
    def read_encrypted_file(filePath: str, secretKey: str, defaultValue=False):
        """
            method used for read and decrypt the content of the file
            (the reading fails if the file is not encrypted, if it was encrypted with another secret key, or if something was changed in the file)
            (an empty content return b"": compare with defaultValue for recognize a failure)

                return:
                    bytes (defaultValue if the reading failed)
        """
        content = defaultValue
        encryptedContent = BytesFileTool.read_bytes_file(filePath)

        if EncryptedFileTool.check_attribute_type_conformity(encryptedContent, bytes):
            decryptedContent = EncryptionTool.decrypt_data(encryptedContent, secretKey)

            if decryptedContent is not None:
                content = decryptedContent

        return content

    """write methods"""
    @staticmethod
    def write_encrypted_file(filePath: str, content: bytes, secretKey: str, overwrite: bool = True):
        """
            method used for encrypt a content and write it to the file: the content is never written in clear on the disk
            (a failure never damages the existing file)

                return:
                    bool
        """
        success = False
        encryptedContent = EncryptionTool.encrypt_data(content, secretKey)

        # b"": the content or the secret key is not conform, an empty content gives an encrypted content which is not empty
        if encryptedContent != b"":
            success = BytesFileTool.write_bytes_file(filePath, encryptedContent, overwrite=overwrite)

        return success
