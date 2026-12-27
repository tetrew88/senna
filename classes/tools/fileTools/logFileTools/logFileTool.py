"""extra import"""
import codecs
import json
import os
from collections import deque
from datetime import datetime, timezone
from pathlib import Path

"""core imports"""
from globalValues import LOG_LEVELS
from globalValues import BASIC_LOG_LEVEL
from globalValues import MINIMUM_LOG_LEVEL
from globalValues import MAX_LOG_ARCHIVES
from classes.tools.fileTools.fileTool import *

"""basic values"""
BASIC_DESCRIPTION = "instance of log file tool"
BASIC_CLASS_DESCRIPTION = "class contained all basic information/functinality of a log file tool"

class LogFileTool(FileTool):
    """
        class contained all basic information/functionality of a log file tool:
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
                    toolType: category/type of the tool (str: logFileTool)
                    toolName: name of the tool (str: LogFileTool)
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
                        __init_from_dict__: method used for initialize the class from a dict (return: LogFileTool)
                        __init_from_json__: method used for initialize the class from json value (return: LogFileTool)
                        __init_from_bytes__: method used for initialize the class from bytes value (return: LogFileTool)

                    check methods:
                        check_log_level_conformity: method used for check if a level is one of LOG_LEVELS (return: bool)

                    entry methods:
                        normalize_log_datetime: method used for get a datetime in UTC, with its timezone, a datetime without timezone is in the local time of the computer (return: datetime, None if the value is not usable)
                        escape_log_text: method used for write a text on only one line, without tabulation (return: str)
                        unescape_log_text: method used for find the original text of an escaped text (return: str)
                        create_log_entry: method used for create a conform log entry (return: dict, False if a value is not conform)
                        convert_log_entry_to_line: method used for convert a log entry to a line of the file (return: bytes, False if the entry is not conform)
                        convert_line_to_log_entry: method used for convert a line of the file to a log entry (return: dict, False if the line is damaged)
                        clean_log_line: method used for remove the end of a line and the BOM of the file (return: bytes)
                        is_log_entry_wanted: method used for know if a log entry respects all the filters (return: bool)

                    read methods:
                        search_log_entries: method used for read the entries of a log line by line with the converter of its format (return: list, defaultValue if the reading failed)
                        summarize_log_file: method used for count the entries of a log line by line with the converter of its format (return: dict, False if the reading failed)
                        read_log_entries: method used for read the entries of the log, with optional filters (return: list, defaultValue if the reading failed)
                        read_log_summary: method used for know the number of entries, of damaged lines, the levels and the dates of the log, never the messages (return: dict, False if the reading failed)

                    write methods:
                        append_log_line: method used for append one line at the end of the log, the rest of the file is never read or written again (return: bool)
                        append_log_entry: method used for append an entry at the end of the log, the file is created if it does not exist (return: bool)

                    rotation methods:
                        is_log_rotation_needed: method used for know if the log reached its maximum size (return: bool)
                        get_log_archive_path: method used for get the path of an archive of the log (return: str)
                        get_log_archives: method used for get the path of the existing archives of the log, from the newest to the oldest (return: list)
                        rotate_log_file: method used for transform the log into an archive (return: bool)
    """

    def __init__(self, toolId: int = 4, toolType: str = "logFileTool", toolName: str = "LogFileTool", toolVersion: str = "1.0.0", toolConfig: dict = None, id: int = 0, readOnly: bool = True, classType: str = "LogFileTool", description: str = BASIC_DESCRIPTION, extraData: dict = None, classId: int = 0, classLevel: int = 0, classCode: int = 0, className: str = "LogFileTool", isActive: bool = True, instanceVersion: int = 1, classDescription: str = BASIC_CLASS_DESCRIPTION, tags: list = None, sourceName: str = BASIC_SOURCE_NAME, timeToLive: int = 0, priority: int = 0):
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
                    LogFileTool
        """
        self = False

        try:
            if LogFileTool.check_attribute_type_conformity(data, dict):
                try:
                    self = LogFileTool(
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
                    LogFileTool
        """
        self = dictData = False

        try:
            dictData = json.loads(data)

            self = LogFileTool.__init_from_dict__(dictData)

        except Exception as error:
            raise error

        return self

    @staticmethod
    def __init_from_bytes__(data):
        """
            method used for init the class from a bytes value

                return:
                    LogFileTool
        """
        self = dictData = False

        try:
            if LogFileTool.check_attribute_type_conformity(data, bytes):
                self = LogFileTool.__init_from_json__(data.decode(BYTES_ENCODING))
            else:
                raise TypeError("data must be bytes")

        except Exception as error:
            raise error

        return self

    """check methods"""
    @staticmethod
    def check_log_level_conformity(level: str):
        """
            method used for check if a level is one of LOG_LEVELS, in upper case or in lower case

                return:
                    bool
        """
        levelIsConform = False

        if LogFileTool.check_attribute_type_conformity(level, str):
            if level.upper() in LOG_LEVELS:
                levelIsConform = True

        return levelIsConform

    """entry methods"""
    @staticmethod
    def normalize_log_datetime(value: datetime):
        """
            method used for get a datetime in UTC, with its timezone, like all the datetime of the core
            (a datetime without timezone is in the local time of the computer: it is the case of the lines written by the old versions of the core)
            (python can't compare a datetime with a timezone and a datetime without timezone)

                return:
                    datetime (None if the value is not usable)
        """
        return MainClass.get_utc_datetime(value)

    @staticmethod
    def escape_log_text(text: str):
        """
            method used for write a text on only one line, without tabulation:
            a new line in a message never creates a false entry, and a tabulation never creates a false column

                return:
                    str
        """
        # the backslash is always the first: the backslash added by the other replacements must not be doubled
        escapedText = text.replace("\\", "\\\\")
        escapedText = escapedText.replace("\n", "\\n")
        escapedText = escapedText.replace("\r", "\\r")
        escapedText = escapedText.replace("\t", "\\t")

        return escapedText

    @staticmethod
    def unescape_log_text(escapedText: str):
        """
            method used for find the original text of a text escaped by escape_log_text

                return:
                    str
        """
        pieces = []

        # a double backslash is a real backslash: the text is cut there, so only the escaped characters stay in the pieces
        for piece in escapedText.split("\\\\"):
            piece = piece.replace("\\n", "\n")
            piece = piece.replace("\\r", "\r")
            piece = piece.replace("\\t", "\t")
            pieces.append(piece)

        return "\\".join(pieces)

    @staticmethod
    def create_log_entry(message: str, level: str = BASIC_LOG_LEVEL, sourceName: str = BASIC_SOURCE_NAME, entryDatetime: datetime = None):
        """
            method used for create a conform log entry, dated now if entryDatetime is None

                return:
                    dict (datetime, level, sourceName, message) (False if a value is not conform)
        """
        entry = False

        if entryDatetime is None:
            entryDatetime = datetime.now(timezone.utc)

        normalizedDatetime = LogFileTool.normalize_log_datetime(entryDatetime)

        if (LogFileTool.check_attribute_type_conformity(message, str)
                and LogFileTool.check_log_level_conformity(level)
                and LogFileTool.check_attribute_type_conformity(sourceName, str)
                and normalizedDatetime is not None):
            entry = {
                "datetime": normalizedDatetime,
                "level": level.upper(),
                "sourceName": sourceName,
                "message": message
            }

        return entry

    @staticmethod
    def convert_log_entry_to_line(entry: dict):
        """
            method used for convert a log entry to a line of the file: datetime, level, sourceName and message, separated by a tabulation

                return:
                    bytes (False if the entry is not conform)
        """
        line = False

        try:
            conformEntry = LogFileTool.create_log_entry(entry["message"], entry["level"], entry["sourceName"], entry["datetime"])

            if LogFileTool.check_attribute_type_conformity(conformEntry, dict):
                columns = [
                    conformEntry["datetime"].isoformat(timespec="microseconds"),
                    conformEntry["level"],
                    LogFileTool.escape_log_text(conformEntry["sourceName"]),
                    LogFileTool.escape_log_text(conformEntry["message"])
                ]
                line = ("\t".join(columns) + "\n").encode(BYTES_ENCODING)
        except Exception:
            line = False

        return line

    @staticmethod
    def convert_line_to_log_entry(line: bytes):
        """
            method used for convert a line of the file to a log entry

                return:
                    dict (False if the line is damaged)
        """
        entry = False

        try:
            columns = line.decode(BYTES_ENCODING).split("\t")

            if len(columns) == 4:
                entry = LogFileTool.create_log_entry(
                    message=LogFileTool.unescape_log_text(columns[3]),
                    level=columns[1],
                    sourceName=LogFileTool.unescape_log_text(columns[2]),
                    entryDatetime=datetime.fromisoformat(columns[0])
                )
        except Exception:
            entry = False

        return entry

    @staticmethod
    def clean_log_line(line: bytes):
        """
            method used for remove the end of a line, and the BOM that some Windows editors add at the beginning of the file

                return:
                    bytes
        """
        cleanedLine = line.removeprefix(codecs.BOM_UTF8)
        cleanedLine = cleanedLine.removesuffix(b"\n")
        cleanedLine = cleanedLine.removesuffix(b"\r")

        return cleanedLine

    @staticmethod
    def is_log_entry_wanted(entry: dict, minimumLevel: str = MINIMUM_LOG_LEVEL, startDatetime: datetime = None, endDatetime: datetime = None, sourceName: str = None, searchedMessage=None):
        """
            method used for know if a log entry respects all the filters (a filter with the value None is not used)

                return:
                    bool
        """
        entryIsWanted = True

        if LOG_LEVELS.index(entry["level"]) < LOG_LEVELS.index(minimumLevel.upper()):
            entryIsWanted = False

        if startDatetime is not None and entry["datetime"] < LogFileTool.normalize_log_datetime(startDatetime):
            entryIsWanted = False

        if endDatetime is not None and entry["datetime"] > LogFileTool.normalize_log_datetime(endDatetime):
            entryIsWanted = False

        if sourceName is not None and entry["sourceName"] != sourceName:
            entryIsWanted = False

        if searchedMessage is not None and searchedMessage not in entry["message"]:
            entryIsWanted = False

        return entryIsWanted

    """read methods"""
    @staticmethod
    def search_log_entries(filePath: str, lineConverter, minimumLevel: str = MINIMUM_LOG_LEVEL, startDatetime: datetime = None, endDatetime: datetime = None, sourceName: str = None, searchedMessage=None, maxEntries: int = 0, defaultValue=False):
        """
            method used for read the entries of a log line by line, with the converter of its format (lineConverter: the method convert_line_to_log_entry of the tool)
            (a damaged line is ignored and never prevents the reading of the others, only the wanted entries are kept in memory)

                return:
                    list of dict, in the order of the file (defaultValue if the reading failed or if a filter is not conform)
        """
        entries = defaultValue
        filtersAreConform = False

        if (LogFileTool.check_log_level_conformity(minimumLevel)
                and (sourceName is None or LogFileTool.check_attribute_type_conformity(sourceName, str))
                and LogFileTool.check_attribute_type_conformity(maxEntries, int) and maxEntries >= 0):
            filtersAreConform = True

        # the datetime are normalized one time, before the reading
        if startDatetime is not None:
            startDatetime = LogFileTool.normalize_log_datetime(startDatetime)
            if startDatetime is None:
                filtersAreConform = False

        if endDatetime is not None:
            endDatetime = LogFileTool.normalize_log_datetime(endDatetime)
            if endDatetime is None:
                filtersAreConform = False

        if filtersAreConform and LogFileTool.file_exists(filePath):
            # with a maximum, the deque forgets the oldest entry when a new one arrives: only the last entries stay
            wantedEntries = deque(maxlen=maxEntries if maxEntries > 0 else None)

            try:
                with Path(filePath).open("rb") as fileHandle:
                    for line in fileHandle:
                        entry = lineConverter(LogFileTool.clean_log_line(line))

                        if LogFileTool.check_attribute_type_conformity(entry, dict):
                            if LogFileTool.is_log_entry_wanted(entry, minimumLevel, startDatetime, endDatetime, sourceName, searchedMessage):
                                wantedEntries.append(entry)
                entries = list(wantedEntries)
            except Exception:
                entries = defaultValue

        return entries

    @staticmethod
    def summarize_log_file(filePath: str, lineConverter):
        """
            method used for count the entries of a log line by line, with the converter of its format (lineConverter: the method convert_line_to_log_entry of the tool)
            (no entry is kept in memory, an empty line is not an entry and not a damaged line)

                return:
                    dict (entryCount, damagedLineCount, levelCounts, firstDatetime, lastDatetime) (False if the reading failed)
        """
        summary = False

        if LogFileTool.file_exists(filePath):
            entryCount = 0
            damagedLineCount = 0
            levelCounts = {level: 0 for level in LOG_LEVELS}
            firstDatetime = None
            lastDatetime = None

            try:
                with Path(filePath).open("rb") as fileHandle:
                    for line in fileHandle:
                        cleanedLine = LogFileTool.clean_log_line(line)

                        if cleanedLine != b"":
                            entry = lineConverter(cleanedLine)

                            if LogFileTool.check_attribute_type_conformity(entry, dict):
                                entryCount += 1
                                levelCounts[entry["level"]] += 1

                                # the entries are not always in the order of the dates
                                if firstDatetime is None or entry["datetime"] < firstDatetime:
                                    firstDatetime = entry["datetime"]
                                if lastDatetime is None or entry["datetime"] > lastDatetime:
                                    lastDatetime = entry["datetime"]
                            else:
                                damagedLineCount += 1

                summary = {
                    "entryCount": entryCount,
                    "damagedLineCount": damagedLineCount,
                    "levelCounts": levelCounts,
                    "firstDatetime": firstDatetime,
                    "lastDatetime": lastDatetime
                }
            except Exception:
                summary = False

        return summary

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

        if searchedMessage is None or LogFileTool.check_attribute_type_conformity(searchedMessage, str):
            entries = LogFileTool.search_log_entries(filePath, LogFileTool.convert_line_to_log_entry, minimumLevel=minimumLevel, startDatetime=startDatetime, endDatetime=endDatetime, sourceName=sourceName, searchedMessage=searchedMessage, maxEntries=maxEntries, defaultValue=defaultValue)

        return entries

    @staticmethod
    def read_log_summary(filePath: str):
        """
            method used for know the number of entries, of damaged lines, the levels and the dates of the log, never the messages

                return:
                    dict (entryCount, damagedLineCount, levelCounts, firstDatetime, lastDatetime) (False if the reading failed)
        """
        return LogFileTool.summarize_log_file(filePath, LogFileTool.convert_line_to_log_entry)

    """write methods"""
    @staticmethod
    def append_log_line(filePath: str, line: bytes):
        """
            method used for append one line at the end of the log, the rest of the file is never read or written again
            (the file is created if it does not exist, but not its directory)

                return:
                    bool
        """
        success = False
        originalSize = -1

        if (LogFileTool.check_attribute_type_conformity(filePath, str) and filePath.strip() != ""
                and LogFileTool.check_attribute_type_conformity(line, bytes)
                and line.endswith(b"\n") and line.count(b"\n") == 1):
            try:
                # "a": the writing is always at the end of the file, "+": the last byte can be read
                with Path(filePath).open("ab+") as fileHandle:
                    originalSize = fileHandle.seek(0, os.SEEK_END)

                    # the last line was cut (computer stopped during a writing): the new entry must not be glued to it
                    if originalSize > 0:
                        fileHandle.seek(-1, os.SEEK_END)
                        if fileHandle.read(1) != b"\n":
                            line = b"\n" + line

                    fileHandle.write(line)
                success = True
            except Exception:
                success = False

                # a part of the line can be written before the failure (disk full): the file takes back its original size
                try:
                    if originalSize >= 0 and LogFileTool.get_file_size(filePath) > originalSize:
                        os.truncate(filePath, originalSize)
                except Exception:
                    success = False

        return success

    @staticmethod
    def append_log_entry(filePath: str, message: str, level: str = BASIC_LOG_LEVEL, sourceName: str = BASIC_SOURCE_NAME, entryDatetime: datetime = None):
        """
            method used for append an entry at the end of the log, dated now if entryDatetime is None
            (the file is created if it does not exist, but not its directory)

                return:
                    bool
        """
        success = False
        entry = LogFileTool.create_log_entry(message, level=level, sourceName=sourceName, entryDatetime=entryDatetime)

        if LogFileTool.check_attribute_type_conformity(entry, dict):
            success = LogFileTool.append_log_line(filePath, LogFileTool.convert_log_entry_to_line(entry))

        return success

    """rotation methods"""
    @staticmethod
    def is_log_rotation_needed(filePath: str, maxSize: int):
        """
            method used for know if the log reached its maximum size in bytes

                return:
                    bool
        """
        rotationIsNeeded = False

        if LogFileTool.check_attribute_type_conformity(maxSize, int) and maxSize > 0:
            if LogFileTool.get_file_size(filePath) >= maxSize:
                rotationIsNeeded = True

        return rotationIsNeeded

    @staticmethod
    def get_log_archive_path(filePath: str, archiveNumber: int):
        """
            method used for get the path of an archive of the log: app.log gives app.1.log, app.2.log...
            (the number is before the extension: the archive opens with the same program as the log)

                return:
                    str ("" if a value is not conform)
        """
        archivePath = ""

        if (LogFileTool.check_attribute_type_conformity(filePath, str) and filePath.strip() != ""
                and LogFileTool.check_attribute_type_conformity(archiveNumber, int) and archiveNumber > 0):
            try:
                # the link is followed: the archives are next to the real log
                realPath = Path(filePath).resolve(strict=False)
                archivePath = str(realPath.with_name(f"{realPath.stem}.{archiveNumber}{realPath.suffix}"))
            except Exception:
                archivePath = ""

        return archivePath

    @staticmethod
    def get_log_archives(filePath: str):
        """
            method used for get the path of the existing archives of the log, from the newest (number 1) to the oldest

                return:
                    list of str
        """
        archives = []
        archivePaths = {}

        if LogFileTool.check_attribute_type_conformity(filePath, str) and filePath.strip() != "":
            try:
                realPath = Path(filePath).resolve(strict=False)

                # all the directory is searched: a number can be missing after an interrupted rotation
                for path in realPath.parent.iterdir():
                    number = path.name.removeprefix(f"{realPath.stem}.").removesuffix(realPath.suffix)

                    if number.isascii() and number.isdecimal():
                        archivePath = LogFileTool.get_log_archive_path(filePath, int(number))

                        # another name (app.01.log, app.0.log) is not an archive created by rotate_log_file
                        if path.name == Path(archivePath).name and LogFileTool.file_exists(archivePath):
                            archivePaths[int(number)] = archivePath

                for archiveNumber in sorted(archivePaths.keys()):
                    archives.append(archivePaths[archiveNumber])
            except Exception:
                archives = []

        return archives

    @staticmethod
    def rotate_log_file(filePath: str, maxArchives: int = MAX_LOG_ARCHIVES):
        """
            method used for transform the log into an archive: app.log becomes app.1.log, app.1.log becomes app.2.log...
            (the oldest archive is deleted only when maxArchives is reached, the next entry creates a new log)

                return:
                    bool
        """
        success = False

        if (LogFileTool.file_exists(filePath)
                and LogFileTool.check_attribute_type_conformity(maxArchives, int) and maxArchives > 0):
            # first free number: the archives after it don't need to move, and an interrupted rotation can be restarted without loss
            freeNumber = 1
            while freeNumber < maxArchives and LogFileTool.file_exists(LogFileTool.get_log_archive_path(filePath, freeNumber)):
                freeNumber += 1

            # from the oldest to the newest: an archive is never replaced before it was moved
            success = True
            for archiveNumber in range(freeNumber, 1, -1):
                if success:
                    success = LogFileTool.move_file(LogFileTool.get_log_archive_path(filePath, archiveNumber - 1),
                                                    LogFileTool.get_log_archive_path(filePath, archiveNumber), overwrite=True)

            if success:
                try:
                    # the link is followed: the real log is moved, not the link
                    realPath = str(Path(filePath).resolve(strict=False))
                    success = LogFileTool.move_file(realPath, LogFileTool.get_log_archive_path(filePath, 1), overwrite=True)
                except Exception:
                    success = False

        return success
