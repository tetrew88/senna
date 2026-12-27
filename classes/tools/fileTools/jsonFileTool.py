"""extra import"""
import json
import tempfile
from pathlib import Path

"""core imports"""
from globalValues import JSON_INDENT
from globalValues import TEXT_BOM
from classes.tools.fileTools.fileTool import *

"""basic values"""
BASIC_DESCRIPTION = "instance of json file tool"
BASIC_CLASS_DESCRIPTION = "class contained all basic information/functinality of a json file tool"

class JsonFileTool(FileTool):
    """
        class contained all basic information/functionality of a json file tool:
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
                    toolType: category/type of the tool (str: jsonFileTool)
                    toolName: name of the tool (str: JsonFileTool)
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
                        __init_from_dict__: method used for initialize the class from a dict (return: JsonFileTool)
                        __init_from_json__: method used for initialize the class from json value (return: JsonFileTool)
                        __init_from_bytes__: method used for initialize the class from bytes value (return: JsonFileTool)

                    is methods:
                        is_json_file: method used for know if the content of the file is valid json (return: bool)

                    json methods:
                        refuse_json_constant: method used for refuse the constants who are not standard json (NaN, Infinity, -Infinity)

                    read methods:
                        read_json_file: method used for read the json data of the file (return: json data, defaultValue if the reading failed)

                    write methods:
                        write_json_file: method used for write data in json to the file (return: bool)
                        update_json_file: method used for merge data into the json dict of the file, nested dict included (return: bool)
    """

    def __init__(self, toolId: int = 2, toolType: str = "jsonFileTool", toolName: str = "JsonFileTool", toolVersion: str = "1.0.0", toolConfig: dict = None, id: int = 0, readOnly: bool = True, classType: str = "JsonFileTool", description: str = BASIC_DESCRIPTION, extraData: dict = None, classId: int = 0, classLevel: int = 0, classCode: int = 0, className: str = "JsonFileTool", isActive: bool = True, instanceVersion: int = 1, classDescription: str = BASIC_CLASS_DESCRIPTION, tags: list = None, sourceName: str = BASIC_SOURCE_NAME, timeToLive: int = 0, priority: int = 0):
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
                    JsonFileTool
        """
        self = False

        try:
            if JsonFileTool.check_attribute_type_conformity(data, dict):
                try:
                    self = JsonFileTool(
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
                    JsonFileTool
        """
        self = dictData = False

        try:
            dictData = json.loads(data)

            self = JsonFileTool.__init_from_dict__(dictData)

        except Exception as error:
            raise error

        return self

    @staticmethod
    def __init_from_bytes__(data):
        """
            method used for init the class from a bytes value

                return:
                    JsonFileTool
        """
        self = dictData = False

        try:
            if JsonFileTool.check_attribute_type_conformity(data, bytes):
                self = JsonFileTool.__init_from_json__(data.decode(BYTES_ENCODING))
            else:
                raise TypeError("data must be bytes")

        except Exception as error:
            raise error

        return self

    """is methods"""
    @staticmethod
    def is_json_file(filePath: str, encoding: str = BYTES_ENCODING):
        """
            method used for know if the content of the file is valid json

                return:
                    bool
        """
        failedRead = object()

        return JsonFileTool.read_json_file(filePath, encoding=encoding, defaultValue=failedRead) is not failedRead

    """json methods"""
    @staticmethod
    def refuse_json_constant(constant: str):
        """
            method used for refuse the constants who are not standard json (NaN, Infinity, -Infinity)
        """
        raise ValueError(f"{constant} is not standard json")

    """read methods"""
    @staticmethod
    def read_json_file(filePath: str, encoding: str = BYTES_ENCODING, defaultValue=False):
        """
            method used for read the json data of the file
            (false, null, {} and [] are valid json: use defaultValue or is_json_file for recognize a failure)

                return:
                    json data (defaultValue if the reading failed)
        """
        data = defaultValue

        content = JsonFileTool.read_file(filePath, encoding=encoding)

        if JsonFileTool.check_attribute_type_conformity(content, str):
            try:
                # some Windows editors add a BOM at the beginning of the file
                data = json.loads(content.removeprefix(TEXT_BOM), parse_constant=JsonFileTool.refuse_json_constant)
            except Exception:
                data = defaultValue

        return data

    """write methods"""
    @staticmethod
    def write_json_file(filePath: str, data, encoding: str = BYTES_ENCODING, overwrite: bool = True, indent: int = JSON_INDENT):
        """
            method used for write data in json to the file

                return:
                    bool
        """
        success = False

        if (JsonFileTool.check_attribute_type_conformity(filePath, str) and filePath.strip() != ""
                and JsonFileTool.check_attribute_type_conformity(encoding, str)
                and JsonFileTool.check_attribute_type_conformity(overwrite, bool)
                and JsonFileTool.check_attribute_type_conformity(indent, int)):
            try:
                content = json.dumps(data, ensure_ascii=False, allow_nan=False, indent=indent) + "\n"

                # the link is followed: the target is replaced, not the link
                target = Path(filePath).resolve(strict=False)

                # complete file next to the destination before the replacement: a failure never damages the existing file
                with tempfile.TemporaryDirectory(dir=target.parent) as tempDirectory:
                    tempFile = str(Path(tempDirectory) / target.name)

                    # the copy keeps the permissions of the existing file
                    if not target.exists() or JsonFileTool.copy_file(str(target), tempFile):
                        if JsonFileTool.write_file(tempFile, content, encoding=encoding):
                            success = JsonFileTool.move_file(tempFile, str(target), overwrite=overwrite)
            except Exception:
                success = False

        return success

    @staticmethod
    def update_json_file(filePath: str, updateData: dict, encoding: str = BYTES_ENCODING, indent: int = JSON_INDENT):
        """
            method used for merge data into the json dict of the file, nested dict included

                return:
                    bool
        """
        success = False

        if (JsonFileTool.check_attribute_type_conformity(updateData, dict)
                and all(JsonFileTool.check_attribute_type_conformity(key, str) for key in updateData.keys())):
            currentData = JsonFileTool.read_json_file(filePath, encoding=encoding)

            if JsonFileTool.check_attribute_type_conformity(currentData, dict):
                JsonFileTool.merge_config(currentData, updateData)
                success = JsonFileTool.write_json_file(filePath, currentData, encoding=encoding, indent=indent)

        return success
