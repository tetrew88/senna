"""extra import"""
import copy
import json
from datetime import datetime

"""core imports"""
from classes.tools.fileTools.jsonFileTool import *
from classes.tools.fileTools.logFileTools.logFileTool import *

"""basic values"""
BASIC_DESCRIPTION = "instance of json log file tool"
BASIC_CLASS_DESCRIPTION = "class contained all basic information/functinality of a json log file tool"

class JsonLogFileTool(JsonFileTool, LogFileTool):
    """
        class contained all basic information/functionality of a json log file tool:
            heritage:
                MainClass
                Tool
                FileTool
                JsonFileTool
                LogFileTool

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
                    toolType: category/type of the tool (str: jsonLogFileTool)
                    toolName: name of the tool (str: JsonLogFileTool)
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
                        __init_from_dict__: method used for initialize the class from a dict (return: JsonLogFileTool)
                        __init_from_json__: method used for initialize the class from json value (return: JsonLogFileTool)
                        __init_from_bytes__: method used for initialize the class from bytes value (return: JsonLogFileTool)

                    entry methods:
                        create_log_entry: method used for create a conform log entry, with extra data (return: dict, False if a value is not conform)
                        convert_log_entry_to_line: method used for convert a log entry to a json line of the file (return: bytes, False if the entry is not conform)
                        convert_line_to_log_entry: method used for convert a json line of the file to a log entry (return: dict, False if the line is damaged)

                    read methods:
                        read_log_entries: method used for read the entries of the log, with optional filters (return: list, defaultValue if the reading failed)
                        read_log_summary: method used for know the number of entries, of damaged lines, the levels and the dates of the log, never the messages (return: dict, False if the reading failed)

                    write methods:
                        append_log_entry: method used for append an entry at the end of the log, the file is created if it does not exist (return: bool)
    """

    def __init__(self, toolId: int = 5, toolType: str = "jsonLogFileTool", toolName: str = "JsonLogFileTool", toolVersion: str = "1.0.0", toolConfig: dict = None, id: int = 0, readOnly: bool = True, classType: str = "JsonLogFileTool", description: str = BASIC_DESCRIPTION, extraData: dict = None, classId: int = 0, classLevel: int = 0, classCode: int = 0, className: str = "JsonLogFileTool", isActive: bool = True, instanceVersion: int = 1, classDescription: str = BASIC_CLASS_DESCRIPTION, tags: list = None, sourceName: str = BASIC_SOURCE_NAME, timeToLive: int = 0, priority: int = 0):
        try:
            JsonFileTool.__init__(self,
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
                    JsonLogFileTool
        """
        self = False

        try:
            if JsonLogFileTool.check_attribute_type_conformity(data, dict):
                try:
                    self = JsonLogFileTool(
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
                    JsonLogFileTool
        """
        self = dictData = False

        try:
            dictData = json.loads(data)

            self = JsonLogFileTool.__init_from_dict__(dictData)

        except Exception as error:
            raise error

        return self

    @staticmethod
    def __init_from_bytes__(data):
        """
            method used for init the class from a bytes value

                return:
                    JsonLogFileTool
        """
        self = dictData = False

        try:
            if JsonLogFileTool.check_attribute_type_conformity(data, bytes):
                self = JsonLogFileTool.__init_from_json__(data.decode(BYTES_ENCODING))
            else:
                raise TypeError("data must be bytes")

        except Exception as error:
            raise error

        return self

    """entry methods"""
    @staticmethod
    def create_log_entry(message: str, level: str = BASIC_LOG_LEVEL, sourceName: str = BASIC_SOURCE_NAME, entryDatetime: datetime = None, extraData: dict = None):
        """
            method used for create a conform log entry, dated now if entryDatetime is None

                return:
                    dict (datetime, level, sourceName, message, extraData) (False if a value is not conform)
        """
        entry = False

        if extraData is None:
            extraData = {}

        if (JsonLogFileTool.check_attribute_type_conformity(extraData, dict)
                and all(JsonLogFileTool.check_attribute_type_conformity(key, str) for key in extraData.keys())):
            entry = LogFileTool.create_log_entry(message, level=level, sourceName=sourceName, entryDatetime=entryDatetime)

            if JsonLogFileTool.check_attribute_type_conformity(entry, dict):
                try:
                    entry["extraData"] = copy.deepcopy(extraData)
                except Exception:
                    entry = False

        return entry

    @staticmethod
    def convert_log_entry_to_line(entry: dict):
        """
            method used for convert a log entry to a json line of the file: one json object by line
            (json already writes a new line of a message as \\n: the entry always stays on one line)

                return:
                    bytes (False if the entry is not conform)
        """
        line = False

        try:
            conformEntry = JsonLogFileTool.create_log_entry(entry["message"], entry["level"], entry["sourceName"], entry["datetime"], entry["extraData"])

            if JsonLogFileTool.check_attribute_type_conformity(conformEntry, dict):
                conformEntry["datetime"] = conformEntry["datetime"].isoformat(timespec="microseconds")
                line = (json.dumps(conformEntry, ensure_ascii=False, allow_nan=False) + "\n").encode(BYTES_ENCODING)
        except Exception:
            line = False

        return line

    @staticmethod
    def convert_line_to_log_entry(line: bytes):
        """
            method used for convert a json line of the file to a log entry
            (a line without extraData is conform: another program can have written it)

                return:
                    dict (False if the line is damaged)
        """
        entry = False

        try:
            data = json.loads(line.decode(BYTES_ENCODING), parse_constant=JsonLogFileTool.refuse_json_constant)

            if JsonLogFileTool.check_attribute_type_conformity(data, dict):
                entry = JsonLogFileTool.create_log_entry(
                    message=data["message"],
                    level=data["level"],
                    sourceName=data["sourceName"],
                    entryDatetime=datetime.fromisoformat(data["datetime"]),
                    extraData=data.get("extraData")
                )
        except Exception:
            entry = False

        return entry

    """read methods"""
    @staticmethod
    def read_log_entries(filePath: str, minimumLevel: str = MINIMUM_LOG_LEVEL, startDatetime: datetime = None, endDatetime: datetime = None, sourceName: str = None, searchedMessage: str = None, maxEntries: int = 0, defaultValue=False):
        """
            method used for read the entries of the log, with optional filters
            (startDatetime and endDatetime are included, maxEntries keeps only the last entries, 0: all the entries)
            (a log without entry return []: compare with defaultValue for recognize a failure)

                return:
                    list of dict (defaultValue if the reading failed)
        """
        entries = defaultValue

        if searchedMessage is None or JsonLogFileTool.check_attribute_type_conformity(searchedMessage, str):
            entries = JsonLogFileTool.search_log_entries(filePath, JsonLogFileTool.convert_line_to_log_entry, minimumLevel=minimumLevel, startDatetime=startDatetime, endDatetime=endDatetime, sourceName=sourceName, searchedMessage=searchedMessage, maxEntries=maxEntries, defaultValue=defaultValue)

        return entries

    @staticmethod
    def read_log_summary(filePath: str):
        """
            method used for know the number of entries, of damaged lines, the levels and the dates of the log, never the messages

                return:
                    dict (entryCount, damagedLineCount, levelCounts, firstDatetime, lastDatetime) (False if the reading failed)
        """
        return JsonLogFileTool.summarize_log_file(filePath, JsonLogFileTool.convert_line_to_log_entry)

    """write methods"""
    @staticmethod
    def append_log_entry(filePath: str, message: str, level: str = BASIC_LOG_LEVEL, sourceName: str = BASIC_SOURCE_NAME, entryDatetime: datetime = None, extraData: dict = None):
        """
            method used for append an entry at the end of the log, dated now if entryDatetime is None
            (the file is created if it does not exist, but not its directory)

                return:
                    bool
        """
        success = False
        entry = JsonLogFileTool.create_log_entry(message, level=level, sourceName=sourceName, entryDatetime=entryDatetime, extraData=extraData)

        if JsonLogFileTool.check_attribute_type_conformity(entry, dict):
            success = JsonLogFileTool.append_log_line(filePath, JsonLogFileTool.convert_log_entry_to_line(entry))

        return success
