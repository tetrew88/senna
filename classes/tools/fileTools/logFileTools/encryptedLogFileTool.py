"""extra import"""
import base64
from datetime import datetime

"""core imports"""
from classes.tools.encryptionTools.encryptionTool import EncryptionTool
from classes.tools.fileTools.encryptedFileTool import *
from classes.tools.fileTools.logFileTools.logFileTool import *

"""basic values"""
BASIC_DESCRIPTION = "instance of encrypted log file tool"
BASIC_CLASS_DESCRIPTION = "class contained all basic information/functinality of an encrypted log file tool"

class EncryptedLogFileTool(EncryptedFileTool, LogFileTool):
    """
        class contained all basic information/functionality of an encrypted log file tool:
            heritage:
                MainClass
                Tool
                FileTool
                EncryptedFileTool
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
                    toolType: category/type of the tool (str: encryptedLogFileTool)
                    toolName: name of the tool (str: EncryptedLogFileTool)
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

            (each entry is encrypted alone, on its own line: a new entry is added without read or write again the others)
            (the lines are hidden, and a modified line is recognized. But the number of lines is visible, and a line deleted, moved or copied is not recognized)
            (the secret key is never kept by the tool: it is given to each method)
            (all the entries of a log must be encrypted with the same secret key: the others are counted as damaged lines)

            methods:
                __init__: init of the class, raise an error if a value is not conform

                static methods:
                    check methods:
                        check_attribute_type_conformity: method used for check if an attribute has the awaited type (return: bool)

                    init methods:
                        __init_from_dict__: method used for initialize the class from a dict, written in MainClass (return: EncryptedLogFileTool)
                        __init_from_json__: method used for initialize the class from json value, written in MainClass (return: EncryptedLogFileTool)
                        __init_from_bytes__: method used for initialize the class from bytes value, written in MainClass (return: EncryptedLogFileTool)

                    entry methods:
                        convert_log_entry_to_line: method used for convert a log entry to an encrypted line of the file (return: bytes, False if the entry or the secret key is not conform)
                        convert_line_to_log_entry: method used for convert an encrypted line of the file to a log entry (return: dict, False if the line is damaged or if the secret key is not the good one)

                    read methods:
                        read_log_entries: method used for read the entries of the log, with optional filters (return: list, defaultValue if the reading failed)
                        read_log_summary: method used for know the number of entries, of damaged lines, the levels and the dates of the log, never the messages (return: dict, False if the reading failed)

                    write methods:
                        append_log_entry: method used for append an encrypted entry at the end of the log, the file is created if it does not exist (return: bool)
    """

    def __init__(self, toolId: int = 8, toolType: str = "encryptedLogFileTool", toolName: str = "EncryptedLogFileTool", toolVersion: str = "1.0.0", toolConfig: dict = None, id: int = 0, readOnly: bool = True, classType: str = "EncryptedLogFileTool", description: str = BASIC_DESCRIPTION, extraData: dict = None, classId: int = 0, classLevel: int = 0, classCode: int = 0, className: str = "EncryptedLogFileTool", isActive: bool = True, instanceVersion: int = 1, classDescription: str = BASIC_CLASS_DESCRIPTION, tags: list = None, sourceName: str = BASIC_SOURCE_NAME, timeToLive: int = 0, priority: int = 0):
        try:
            EncryptedFileTool.__init__(self,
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
    """entry methods"""
    @staticmethod
    def convert_log_entry_to_line(entry: dict, secretKey: str):
        """
            method used for convert a log entry to an encrypted line of the file
            (the line of the LogFileTool is encrypted, then written in base64: an encrypted data can contain a new line, a text in base64 never does)

                return:
                    bytes (False if the entry or the secret key is not conform)
        """
        encryptedLine = False
        line = LogFileTool.convert_log_entry_to_line(entry)

        if EncryptedLogFileTool.check_attribute_type_conformity(line, bytes):
            encryptedData = EncryptionTool.encrypt_data(line.removesuffix(b"\n"), secretKey)

            if encryptedData != b"":
                encryptedLine = base64.b64encode(encryptedData) + b"\n"

        return encryptedLine

    @staticmethod
    def convert_line_to_log_entry(line: bytes, secretKey: str):
        """
            method used for convert an encrypted line of the file to a log entry

                return:
                    dict (False if the line is damaged or if the secret key is not the good one)
        """
        entry = False

        try:
            # validate: a character which does not exist in base64 is refused, not ignored
            decryptedLine = EncryptionTool.decrypt_data(base64.b64decode(line, validate=True), secretKey)

            if decryptedLine is not None:
                entry = LogFileTool.convert_line_to_log_entry(decryptedLine)
        except Exception:
            entry = False

        return entry

    """read methods"""
    @staticmethod
    def read_log_entries(filePath: str, secretKey: str, minimumLevel: str = MINIMUM_LOG_LEVEL, startDatetime: datetime = None, endDatetime: datetime = None, sourceName: str = None, searchedMessage: str = None, maxEntries: int = 0, defaultValue=False):
        """
            method used for read the entries of the log, with optional filters
            (startDatetime and endDatetime are included, maxEntries keeps only the last entries, 0: all the entries)
            (the reading fails if the secret key is not the good one)
            (a log without entry return []: compare with defaultValue for recognize a failure)

                return:
                    list of dict (defaultValue if the reading failed)
        """
        entries = defaultValue

        # the LogFileTool gives only the line to its converter: this one adds the secret key
        def convert_line(line: bytes):
            return EncryptedLogFileTool.convert_line_to_log_entry(line, secretKey)

        if (EncryptionTool.check_secret_key_conformity(secretKey)
                and (searchedMessage is None or EncryptedLogFileTool.check_attribute_type_conformity(searchedMessage, str))):
            entries = EncryptedLogFileTool.search_log_entries(filePath, convert_line, minimumLevel=minimumLevel, startDatetime=startDatetime, endDatetime=endDatetime, sourceName=sourceName, searchedMessage=searchedMessage, maxEntries=maxEntries, defaultValue=defaultValue)

            # no entry found: the summary says if the log has no wanted entry, or if the secret key is not the good one
            if entries == [] and EncryptedLogFileTool.read_log_summary(filePath, secretKey) is False:
                entries = defaultValue

        return entries

    @staticmethod
    def read_log_summary(filePath: str, secretKey: str):
        """
            method used for know the number of entries, of damaged lines, the levels and the dates of the log, never the messages
            (the reading fails if the log has lines but if none of them can be decrypted: the secret key is not the good one)

                return:
                    dict (entryCount, damagedLineCount, levelCounts, firstDatetime, lastDatetime) (False if the reading failed)
        """
        summary = False

        # the LogFileTool gives only the line to its converter: this one adds the secret key
        def convert_line(line: bytes):
            return EncryptedLogFileTool.convert_line_to_log_entry(line, secretKey)

        if EncryptionTool.check_secret_key_conformity(secretKey):
            summary = EncryptedLogFileTool.summarize_log_file(filePath, convert_line)

            if EncryptedLogFileTool.check_attribute_type_conformity(summary, dict):
                if summary["entryCount"] == 0 and summary["damagedLineCount"] > 0:
                    summary = False

        return summary

    """write methods"""
    @staticmethod
    def append_log_entry(filePath: str, message: str, secretKey: str, level: str = BASIC_LOG_LEVEL, sourceName: str = BASIC_SOURCE_NAME, entryDatetime: datetime = None):
        """
            method used for append an encrypted entry at the end of the log, dated now if entryDatetime is None
            (the file is created if it does not exist, but not its directory)

                return:
                    bool
        """
        success = False
        entry = EncryptedLogFileTool.create_log_entry(message, level=level, sourceName=sourceName, entryDatetime=entryDatetime)

        if EncryptedLogFileTool.check_attribute_type_conformity(entry, dict):
            # False if the secret key is not conform: append_log_line refuses it
            success = EncryptedLogFileTool.append_log_line(filePath, EncryptedLogFileTool.convert_log_entry_to_line(entry, secretKey))

        return success
