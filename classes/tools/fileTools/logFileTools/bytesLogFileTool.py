"""extra import"""
import json
from datetime import datetime

"""core imports"""
from classes.tools.fileTools.bytesFileTool import *
from classes.tools.fileTools.logFileTools.logFileTool import *

"""basic values"""
BASIC_DESCRIPTION = "instance of bytes log file tool"
BASIC_CLASS_DESCRIPTION = "class contained all basic information/functinality of a bytes log file tool"

class BytesLogFileTool(BytesFileTool, LogFileTool):
    """
        class contained all basic information/functinality of a bytes log file tool:
            heritage:
                MainClass
                Tool
                FileTool
                BytesFileTool
                LogFileTool

            parameters:
                id: int
                readOnly: bool
                isActive: bool
                instanceVersion: int
                classId: int
                classCode: int
                classLevel: int
                className: str
                classDescription: str
                classType: str
                description: str
                extraData: dict
                tags: list
                sourceName: str
                timeToLive: int
                priority: int

                toolId: int
                toolType: str
                toolName: str
                toolVersion: str
                toolConfig: dict
                
            properties:
                readOnly: allow to know is the class was lock (bool)

                identifications informations:
                    id: id of the element (int)
                    uuid: uuid of the element (str) (readonly)
                    sourceName: identification of the source of the class (str)

                life cycle of the class:
                    timeToLive: time validity of the element (int(0: immortal))
                    instantiationDatetime: datetime creation of the class (datetime) (readonly)
                    strInstantiationDatetime (str) (readonly)
                    instantiationDatetimeIsoFormat (str) (readonly)

                    update informations:
                        instanceVersion: instanceVersion of the class (int)
                        lastModificationDatetime: datetime of the last modification of the class (datetime)
                        strLastModificationDatetime (str) (readonly)
                        lastModificationDatetimeIsoFormat (str) (readonly)

                main class informations:
                    classType: type of class (str)
                    classId: id of the class (int)
                    classCode: code of the class (int(hexa))
                    classLevel: level of the class (int (0: default 1: low, 2: medium, 3: high))
                    className: name of the class (str)
                    classDescription: description of the class (str)

                tool informations:
                    toolId: id of the tool (int)
                    toolType: category/type of the tool (str: bytesLogFileTool)
                    toolName: name of the tool (str: BytesLogFileTool)
                    toolVersion: version of the tool (str)
                    toolConfig: configuration dictionary of the tool (dict)

                extra:
                    description: description element (str)
                    extraData: used for stock extra data of the element(dict)
                    tags: list of tag (list(str))
                    checksum: checksum of the class (str)
                    priority: priority of the element (int (0: default 1: low, 2: medium, 3: high))

                status informations:
                    isActive: allow to know if the element is active (bool)
                    isConform: allow to know if the class is conform (bool) (readOnly)
                    isExpired: allow to know if the class is expired (bool) (readOnly)

            methods:
                __init__: init of the class

                static methods:
                    check methods:
                        check_attribute_type_conformity: method used for check the conformity of an attribute (return: bool)

                    init methods:
                        __init_from_dict__: method used for initialize the class from a dict (return: BytesLogFileTool)
                        __init_from_json__: method used for initialize the class from json value (return: BytesLogFileTool)
                        __init_from_bytes__: method used for initialize the class from bytes value (return: BytesLogFileTool)

                    entry methods:
                        escape_log_bytes: method used for write raw content on only one line, without tabulation (return: bytes)
                        unescape_log_bytes: method used for find the original content of an escaped content (return: bytes)
                        create_log_entry: method used for create a conform log entry, with a message in bytes (return: dict, False if a value is not conform)
                        convert_log_entry_to_line: method used for convert a log entry to a line of the file (return: bytes, False if the entry is not conform)
                        convert_line_to_log_entry: method used for convert a line of the file to a log entry (return: dict, False if the line is damaged)

                    read methods:
                        read_log_entries: method used for read the entries of the log, with optional filters (return: list, defaultValue if the reading failed)
                        read_log_summary: method used for know the number of entries, of damaged lines, the levels and the dates of the log, never the messages (return: dict, False if the reading failed)

                    write methods:
                        append_log_entry: method used for append an entry at the end of the log, the file is created if it does not exist (return: bool)
    """

    def __init__(self, toolId: int = 6, toolType: str = "bytesLogFileTool", toolName: str = "BytesLogFileTool", toolVersion: str = "1.0.0", toolConfig: dict = None, id: int = 0, readOnly: bool = True, classType: str = "BytesLogFileTool", description: str = BASIC_DESCRIPTION, extraData: dict = None, classId: int = 0, classLevel: int = 0, classCode: int = 0, className: str = "BytesLogFileTool", isActive: bool = True, instanceVersion: int = 1, classDescription: str = BASIC_CLASS_DESCRIPTION, tags: list = None, sourceName: str = BASIC_SOURCE_NAME, timeToLive: int = 0, priority: int = 0):
        try:
            BytesFileTool.__init__(self,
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
                    BytesLogFileTool
        """
        self = False

        try:
            if BytesLogFileTool.check_attribute_type_conformity(data, dict):
                try:
                    self = BytesLogFileTool(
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
                    BytesLogFileTool
        """
        self = dictData = False

        try:
            dictData = json.loads(data)

            self = BytesLogFileTool.__init_from_dict__(dictData)

        except Exception as error:
            raise error

        return self

    @staticmethod
    def __init_from_bytes__(data):
        """
            method used for init the class from a bytes value

                return:
                    BytesLogFileTool
        """
        self = dictData = False

        try:
            if BytesLogFileTool.check_attribute_type_conformity(data, bytes):
                self = BytesLogFileTool.__init_from_json__(data.decode(BYTES_ENCODING))
            else:
                raise TypeError("data must be bytes")

        except Exception as error:
            raise error

        return self

    """entry methods"""
    @staticmethod
    def escape_log_bytes(content: bytes):
        """
            method used for write raw content on only one line, without tabulation:
            the same rules as escape_log_text, but on bytes

                return:
                    bytes
        """
        # the backslash is always the first: the backslash added by the other replacements must not be doubled
        escapedContent = content.replace(b"\\", b"\\\\")
        escapedContent = escapedContent.replace(b"\n", b"\\n")
        escapedContent = escapedContent.replace(b"\r", b"\\r")
        escapedContent = escapedContent.replace(b"\t", b"\\t")

        return escapedContent

    @staticmethod
    def unescape_log_bytes(escapedContent: bytes):
        """
            method used for find the original content of a content escaped by escape_log_bytes

                return:
                    bytes
        """
        pieces = []

        # a double backslash is a real backslash: the content is cut there, so only the escaped characters stay in the pieces
        for piece in escapedContent.split(b"\\\\"):
            piece = piece.replace(b"\\n", b"\n")
            piece = piece.replace(b"\\r", b"\r")
            piece = piece.replace(b"\\t", b"\t")
            pieces.append(piece)

        return b"\\".join(pieces)

    @staticmethod
    def create_log_entry(message: bytes, level: str = BASIC_LOG_LEVEL, sourceName: str = BASIC_SOURCE_NAME, entryDatetime: datetime = None):
        """
            method used for create a conform log entry with a message in bytes, dated now if entryDatetime is None

                return:
                    dict (datetime, level, sourceName, message) (False if a value is not conform)
        """
        entry = False

        if BytesLogFileTool.check_attribute_type_conformity(message, bytes):
            # the other values follow the rules of the LogFileTool, then the message takes its place
            entry = LogFileTool.create_log_entry("", level=level, sourceName=sourceName, entryDatetime=entryDatetime)

            if BytesLogFileTool.check_attribute_type_conformity(entry, dict):
                entry["message"] = message

        return entry

    @staticmethod
    def convert_log_entry_to_line(entry: dict):
        """
            method used for convert a log entry to a line of the file: datetime, level and sourceName in text, then the raw message, separated by a tabulation

                return:
                    bytes (False if the entry is not conform)
        """
        line = False

        try:
            conformEntry = BytesLogFileTool.create_log_entry(entry["message"], entry["level"], entry["sourceName"], entry["datetime"])

            if BytesLogFileTool.check_attribute_type_conformity(conformEntry, dict):
                columns = [
                    conformEntry["datetime"].isoformat(timespec="microseconds").encode(BYTES_ENCODING),
                    conformEntry["level"].encode(BYTES_ENCODING),
                    BytesLogFileTool.escape_log_text(conformEntry["sourceName"]).encode(BYTES_ENCODING),
                    BytesLogFileTool.escape_log_bytes(conformEntry["message"])
                ]
                line = b"\t".join(columns) + b"\n"
        except Exception:
            line = False

        return line

    @staticmethod
    def convert_line_to_log_entry(line: bytes):
        """
            method used for convert a line of the file to a log entry (the message is never decoded: it can contain any byte)

                return:
                    dict (False if the line is damaged)
        """
        entry = False

        try:
            columns = line.split(b"\t")

            if len(columns) == 4:
                entry = BytesLogFileTool.create_log_entry(
                    message=BytesLogFileTool.unescape_log_bytes(columns[3]),
                    level=columns[1].decode(BYTES_ENCODING),
                    sourceName=BytesLogFileTool.unescape_log_text(columns[2].decode(BYTES_ENCODING)),
                    entryDatetime=datetime.fromisoformat(columns[0].decode(BYTES_ENCODING))
                )
        except Exception:
            entry = False

        return entry

    """read methods"""
    @staticmethod
    def read_log_entries(filePath: str, minimumLevel: str = MINIMUM_LOG_LEVEL, startDatetime: datetime = None, endDatetime: datetime = None, sourceName: str = None, searchedMessage: bytes = None, maxEntries: int = 0, defaultValue=False):
        """
            method used for read the entries of the log, with optional filters
            (startDatetime and endDatetime are included, maxEntries keeps only the last entries, 0: all the entries)
            (a log without entry return []: compare with defaultValue for recognize a failure)

                return:
                    list of dict (defaultValue if the reading failed)
        """
        entries = defaultValue

        if searchedMessage is None or BytesLogFileTool.check_attribute_type_conformity(searchedMessage, bytes):
            entries = BytesLogFileTool.search_log_entries(filePath, BytesLogFileTool.convert_line_to_log_entry, minimumLevel=minimumLevel, startDatetime=startDatetime, endDatetime=endDatetime, sourceName=sourceName, searchedMessage=searchedMessage, maxEntries=maxEntries, defaultValue=defaultValue)

        return entries

    @staticmethod
    def read_log_summary(filePath: str):
        """
            method used for know the number of entries, of damaged lines, the levels and the dates of the log, never the messages

                return:
                    dict (entryCount, damagedLineCount, levelCounts, firstDatetime, lastDatetime) (False if the reading failed)
        """
        return BytesLogFileTool.summarize_log_file(filePath, BytesLogFileTool.convert_line_to_log_entry)

    """write methods"""
    @staticmethod
    def append_log_entry(filePath: str, message: bytes, level: str = BASIC_LOG_LEVEL, sourceName: str = BASIC_SOURCE_NAME, entryDatetime: datetime = None):
        """
            method used for append an entry with a message in bytes at the end of the log, dated now if entryDatetime is None
            (the file is created if it does not exist, but not its directory)

                return:
                    bool
        """
        success = False
        entry = BytesLogFileTool.create_log_entry(message, level=level, sourceName=sourceName, entryDatetime=entryDatetime)

        if BytesLogFileTool.check_attribute_type_conformity(entry, dict):
            success = BytesLogFileTool.append_log_line(filePath, BytesLogFileTool.convert_log_entry_to_line(entry))

        return success
