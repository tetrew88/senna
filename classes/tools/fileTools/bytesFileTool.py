"""extra import"""
import json
import os
import tempfile
from pathlib import Path

"""core imports"""
from classes.tools.fileTools.fileTool import *

"""basic values"""
BASIC_DESCRIPTION = "instance of bytes file tool"
BASIC_CLASS_DESCRIPTION = "class contained all basic information/functinality of a bytes file tool"

class BytesFileTool(FileTool):
    """
        class contained all basic information/functionality of a bytes file tool:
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
                    toolType: category/type of the tool (str: bytesFileTool)
                    toolName: name of the tool (str: BytesFileTool)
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

            methods:
                __init__: init of the class, raise an error if a value is not conform

                static methods:
                    check methods:
                        check_attribute_type_conformity: method used for check if an attribute has the awaited type (return: bool)

                    init methods:
                        __init_from_dict__: method used for initialize the class from a dict (return: BytesFileTool)
                        __init_from_json__: method used for initialize the class from json value (return: BytesFileTool)
                        __init_from_bytes__: method used for initialize the class from bytes value (return: BytesFileTool)

                    read methods:
                        read_bytes_file: method used for read the raw content of the file (return: bytes, defaultValue if the reading failed)

                    write methods:
                        write_bytes_file: method used for write raw content to the file (return: bool)
                        append_bytes_file: method used for append raw content at the end of the file (return: bool)
    """

    def __init__(self, toolId: int = 3, toolType: str = "bytesFileTool", toolName: str = "BytesFileTool", toolVersion: str = "1.0.0", toolConfig: dict = None, id: int = 0, readOnly: bool = True, classType: str = "BytesFileTool", description: str = BASIC_DESCRIPTION, extraData: dict = None, classId: int = 0, classLevel: int = 0, classCode: int = 0, className: str = "BytesFileTool", isActive: bool = True, instanceVersion: int = 1, classDescription: str = BASIC_CLASS_DESCRIPTION, tags: list = None, sourceName: str = BASIC_SOURCE_NAME, timeToLive: int = 0, priority: int = 0):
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
    @staticmethod
    def __init_from_dict__(data: dict):
        """
            method used for init the class from a dict

                return:
                    BytesFileTool
        """
        self = False

        try:
            if BytesFileTool.check_attribute_type_conformity(data, dict):
                try:
                    self = BytesFileTool(
                        id=data["id"],
                        toolId=data["toolId"],
                        toolType=data["toolType"],
                        toolName=data["toolName"],
                        toolVersion=data["toolVersion"],
                        toolConfig=data["toolConfig"],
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
                    BytesFileTool
        """
        self = dictData = False

        try:
            dictData = json.loads(data)

            self = BytesFileTool.__init_from_dict__(dictData)

        except Exception as error:
            raise error

        return self

    @staticmethod
    def __init_from_bytes__(data):
        """
            method used for init the class from a bytes value

                return:
                    BytesFileTool
        """
        self = dictData = False

        try:
            if BytesFileTool.check_attribute_type_conformity(data, bytes):
                self = BytesFileTool.__init_from_json__(data.decode(BYTES_ENCODING))
            else:
                raise TypeError("data must be bytes")

        except Exception as error:
            raise error

        return self

    """read methods"""
    @staticmethod
    def read_bytes_file(filePath: str, defaultValue=False):
        """
            method used for read the raw content of the file, without conversion of the encoding or the line endings
            (an empty file return b"": compare with defaultValue for recognize a failure)

                return:
                    bytes (defaultValue if the reading failed)
        """
        content = defaultValue

        if BytesFileTool.file_exists(filePath):
            try:
                content = Path(filePath).read_bytes()
            except Exception:
                content = defaultValue

        return content

    """write methods"""
    @staticmethod
    def write_bytes_file(filePath: str, content: bytes, overwrite: bool = True):
        """
            method used for write raw content to the file, without conversion of the encoding or the line endings

                return:
                    bool
        """
        success = False

        if (BytesFileTool.check_attribute_type_conformity(filePath, str) and filePath.strip() != ""
                and BytesFileTool.check_attribute_type_conformity(content, bytes)
                and BytesFileTool.check_attribute_type_conformity(overwrite, bool)):
            try:
                # the link is followed: the target is replaced, not the link
                target = Path(filePath).resolve(strict=False)

                # complete file next to the destination before the replacement: a failure never damages the existing file
                with tempfile.TemporaryDirectory(dir=target.parent) as tempDirectory:
                    tempFile = Path(tempDirectory) / target.name

                    # the copy keeps the permissions of the existing file
                    if not target.exists() or BytesFileTool.copy_file(str(target), str(tempFile)):
                        tempFile.write_bytes(content)
                        success = BytesFileTool.move_file(str(tempFile), str(target), overwrite=overwrite)
            except Exception:
                success = False

        return success

    @staticmethod
    def append_bytes_file(filePath: str, content: bytes):
        """
            method used for append raw content at the end of the file, without conversion of the encoding or the line endings

                return:
                    bool
        """
        success = False
        originalSize = BytesFileTool.get_file_size(filePath)

        if originalSize >= 0 and BytesFileTool.check_attribute_type_conformity(content, bytes):
            try:
                with Path(filePath).open("ab") as fileHandle:
                    fileHandle.write(content)
                success = True
            except Exception:
                success = False

                # a part of the content can be written before the failure (disk full): the file takes back its original size
                try:
                    if BytesFileTool.get_file_size(filePath) > originalSize:
                        os.truncate(filePath, originalSize)
                except Exception:
                    success = False

        return success
