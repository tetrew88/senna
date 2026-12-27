"""extra import"""
import copy
import json
from datetime import datetime

"""core imports"""
from classes.utils.files.file import *
from classes.tools.fileTools.logFileTools.logFileTool import LogFileTool

"""basic values"""
BASIC_DESCRIPTION = "instance of log file"
BASIC_CLASS_DESCRIPTION = "class contained all informations of a log file of the disk"

class LogFile(File):
    """
        class contained all informations of a log file of the disk, searched with the FileTool and the LogFileTool:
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

                log informations (snapshot of the log at the last search, the messages and the sources of the entries are never kept):
                    (the log is read line by line only if includeChecksum is True: with False, a big log is never entirely read)
                    logIsAnalyzed: allow to know if the log was read at the last search (bool) (readonly)
                    logIsValid: allow to know if the log was read and has no damaged line (bool) (readonly)
                    logEntryCount: number of entries of the log, -1 if the log is not analyzed (int) (readonly)
                    logDamagedLineCount: number of lines who are not a conform entry, -1 if the log is not analyzed (int) (readonly)
                    logLevelCounts: number of entries of each level (DEBUG, INFO, WARNING, ERROR, CRITICAL), {} if the log is not analyzed (dict) (readonly)
                    logFirstDatetime: datetime of the oldest entry, in UTC (datetime or None) (readonly)
                    logFirstDatetimeIsoFormat (str) (readonly)
                    logLastDatetime: datetime of the newest entry, in UTC (datetime or None) (readonly)
                    logLastDatetimeIsoFormat (str) (readonly)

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
                    __init_from_dict__: method used for initialize the class from a dict, without search on the disk (return: LogFile)
                    __init_from_json__: method used for initialize the class from json value, without search on the disk (return: LogFile)
                    __init_from_bytes__: method used for initialize the class from bytes value, without search on the disk (return: LogFile)
                    normalize_path: method used for get the absolute path of a file without follow the link (return: str)
                    convert_log_summary: method used for convert the summary of a LogFileTool to the informations of the class (return: dict)
                    search_log_informations: method used for search the informations of the log of a file on the disk (return: dict)
                    search_file_informations: method used for search all the informations of a log file on the disk (return: dict)

                check methods:
                    check_logIsAnalyzed_conformity: method used for check the conformity of the logIsAnalyzed attribute (return: bool)
                    check_logIsValid_conformity: method used for check the conformity of the logIsValid attribute (return: bool)
                    check_logEntryCount_conformity: method used for check the conformity of the logEntryCount attribute (return: bool)
                    check_logDamagedLineCount_conformity: method used for check the conformity of the logDamagedLineCount attribute (return: bool)
                    check_logLevelCounts_conformity: method used for check the conformity of the logLevelCounts attribute (return: bool)
                    check_logFirstDatetime_conformity: method used for check the conformity of the logFirstDatetime attribute (return: bool)
                    check_logLastDatetime_conformity: method used for check the conformity of the logLastDatetime attribute (return: bool)
                    check_logFirstDatetimeIsoFormat_conformity: method used for check the conformity of the logFirstDatetimeIsoFormat attribute (return: bool)
                    check_logLastDatetimeIsoFormat_conformity: method used for check the conformity of the logLastDatetimeIsoFormat attribute (return: bool)
                    check_attributes_conformity: method used for check the conformity of all attributes of the class (return: bool)

                restore methods:
                    restore_file_informations: method used for set the informations of the file and of the log from a dict (return: bool)

                trans type methods:
                    to_dict: used for trans type the class in dict (return: dict ({} if the class is not conform))

                base methods:
                    __str__: text of the class (return: str (NOT_CONFORM_TEXT if the class is not conform))
    """

    def __init__(self, filePath: str = "", includeChecksum: bool = True, id: int = 0, readOnly: bool = True, classType: str = "LogFile", description: str = BASIC_DESCRIPTION, extraData: dict = None, classId: int = 0, classLevel: int = 0, classCode: int = 0, className: str = "LogFile", isActive: bool = True, instanceVersion: int = 1, classDescription: str = BASIC_CLASS_DESCRIPTION, tags: list = None, sourceName: str = BASIC_SOURCE_NAME, timeToLive: int = 0, priority: int = 0):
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

        except Exception as error:
            raise error

    ###static methods###
    @staticmethod
    def __init_from_dict__(data: dict):
        """
            method used for init the class from a dict

                return:
                    LogFile
        """
        self = False

        try:
            if LogFile.check_attribute_type_conformity(data, dict):
                try:
                    self = LogFile(
                        id=data["id"],
                        includeChecksum=data["includeChecksum"],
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
                    LogFile
        """
        self = dictData = False

        try:
            dictData = json.loads(data)

            self = LogFile.__init_from_dict__(dictData)

        except Exception as error:
            raise error

        return self

    @staticmethod
    def __init_from_bytes__(data):
        """
            method used for init the class from a bytes value

                return:
                    LogFile
        """
        self = dictData = False

        try:
            if LogFile.check_attribute_type_conformity(data, bytes):
                self = LogFile.__init_from_json__(data.decode(BYTES_ENCODING))
            else:
                raise TypeError("data must be bytes")

        except Exception as error:
            raise error

        return self

    @staticmethod
    def convert_log_summary(summary: dict):
        """
            method used for convert the summary of a LogFileTool (False if the log was not read) to the informations of the class

                return:
                    dict
        """
        informations = {
            'logIsAnalyzed': False,
            'logEntryCount': -1,
            'logDamagedLineCount': -1,
            'logLevelCounts': {},
            'logFirstDatetimeIsoFormat': "",
            'logLastDatetimeIsoFormat': ""
        }

        if LogFile.check_attribute_type_conformity(summary, dict):
            informations["logIsAnalyzed"] = True
            informations["logEntryCount"] = summary["entryCount"]
            informations["logDamagedLineCount"] = summary["damagedLineCount"]
            informations["logLevelCounts"] = copy.deepcopy(summary["levelCounts"])

            # a log without entry has no datetime
            if summary["firstDatetime"] is not None:
                informations["logFirstDatetimeIsoFormat"] = summary["firstDatetime"].isoformat()
                informations["logLastDatetimeIsoFormat"] = summary["lastDatetime"].isoformat()

        return informations

    @staticmethod
    def search_log_informations(filePath: str, withAnalysis: bool = True):
        """
            method used for search the informations of the log of a file on the disk, line by line
            (withAnalysis: False for never read the content of the file)

                return:
                    dict
        """
        summary = False

        if withAnalysis:
            summary = LogFileTool.read_log_summary(filePath)

        return LogFile.convert_log_summary(summary)

    @staticmethod
    def search_file_informations(filePath: str, includeChecksum: bool = True):
        """
            method used for search all the informations of a log file on the disk with the FileTool and the LogFileTool

                return:
                    dict
        """
        informations = File.search_file_informations(filePath, includeChecksum)
        informations.update(LogFile.search_log_informations(informations["filePath"], includeChecksum))

        return informations

    ###Properties###
    @property
    def logIsAnalyzed(self):
        return self._logIsAnalyzed

    @logIsAnalyzed.setter
    def logIsAnalyzed(self, value):
        raise PermissionError("readOnly attribute")

    @property
    def logIsValid(self):
        return self.logIsAnalyzed and self.logDamagedLineCount == 0

    @logIsValid.setter
    def logIsValid(self, value):
        raise PermissionError("readOnly attribute")

    @property
    def logEntryCount(self):
        return self._logEntryCount

    @logEntryCount.setter
    def logEntryCount(self, value):
        raise PermissionError("readOnly attribute")

    @property
    def logDamagedLineCount(self):
        return self._logDamagedLineCount

    @logDamagedLineCount.setter
    def logDamagedLineCount(self, value):
        raise PermissionError("readOnly attribute")

    @property
    def logLevelCounts(self):
        return copy.deepcopy(self._logLevelCounts)

    @logLevelCounts.setter
    def logLevelCounts(self, value):
        raise PermissionError("readOnly attribute")

    @property
    def logFirstDatetime(self):
        return self._logFirstDatetime

    @logFirstDatetime.setter
    def logFirstDatetime(self, value):
        raise PermissionError("readOnly attribute")

    @property
    def logLastDatetime(self):
        return self._logLastDatetime

    @logLastDatetime.setter
    def logLastDatetime(self, value):
        raise PermissionError("readOnly attribute")

    @property
    def logFirstDatetimeIsoFormat(self):
        isoFormat = ""

        if self.logFirstDatetime is not None:
            isoFormat = self.logFirstDatetime.isoformat()

        return isoFormat

    @logFirstDatetimeIsoFormat.setter
    def logFirstDatetimeIsoFormat(self, value):
        raise PermissionError("readOnly attribute")

    @property
    def logLastDatetimeIsoFormat(self):
        isoFormat = ""

        if self.logLastDatetime is not None:
            isoFormat = self.logLastDatetime.isoformat()

        return isoFormat

    @logLastDatetimeIsoFormat.setter
    def logLastDatetimeIsoFormat(self, value):
        raise PermissionError("readOnly attribute")

    ###methods###
    """check methods"""
    def check_logIsAnalyzed_conformity(self):
        """
            method used for check the logIsAnalyzed attribute conformity

                return:
                    bool
        """
        logIsAnalyzedIsConform = False

        if self.check_attribute_type_conformity(self.logIsAnalyzed, bool):
            logIsAnalyzedIsConform = True

        return logIsAnalyzedIsConform

    def check_logIsValid_conformity(self):
        """
            method used for check the logIsValid attribute conformity

                return:
                    bool
        """
        logIsValidIsConform = False

        if self.check_attribute_type_conformity(self.logIsValid, bool):
            logIsValidIsConform = True

        return logIsValidIsConform

    def check_logEntryCount_conformity(self):
        """
            method used for check the logEntryCount attribute conformity

                return:
                    bool
        """
        logEntryCountIsConform = False

        if self.check_attribute_type_conformity(self.logEntryCount, int):
            logEntryCountIsConform = True

        return logEntryCountIsConform

    def check_logDamagedLineCount_conformity(self):
        """
            method used for check the logDamagedLineCount attribute conformity

                return:
                    bool
        """
        logDamagedLineCountIsConform = False

        if self.check_attribute_type_conformity(self.logDamagedLineCount, int):
            logDamagedLineCountIsConform = True

        return logDamagedLineCountIsConform

    def check_logLevelCounts_conformity(self):
        """
            method used for check the logLevelCounts attribute conformity

                return:
                    bool
        """
        logLevelCountsIsConform = False

        if (self.check_attribute_type_conformity(self.logLevelCounts, dict)
                and all(self.check_attribute_type_conformity(level, str) for level in self.logLevelCounts.keys())
                and all(self.check_attribute_type_conformity(count, int) for count in self.logLevelCounts.values())):
            logLevelCountsIsConform = True

        return logLevelCountsIsConform

    def check_logFirstDatetime_conformity(self):
        """
            method used for check the logFirstDatetime attribute conformity

                return:
                    bool
        """
        logFirstDatetimeIsConform = False

        if self.logFirstDatetime is None or self.check_attribute_type_conformity(self.logFirstDatetime, datetime):
            logFirstDatetimeIsConform = True

        return logFirstDatetimeIsConform

    def check_logLastDatetime_conformity(self):
        """
            method used for check the logLastDatetime attribute conformity

                return:
                    bool
        """
        logLastDatetimeIsConform = False

        if self.logLastDatetime is None or self.check_attribute_type_conformity(self.logLastDatetime, datetime):
            logLastDatetimeIsConform = True

        return logLastDatetimeIsConform

    def check_logFirstDatetimeIsoFormat_conformity(self):
        """
            method used for check the logFirstDatetimeIsoFormat attribute conformity

                return:
                    bool
        """
        logFirstDatetimeIsoFormatIsConform = False

        if self.check_attribute_type_conformity(self.logFirstDatetimeIsoFormat, str):
            logFirstDatetimeIsoFormatIsConform = True

        return logFirstDatetimeIsoFormatIsConform

    def check_logLastDatetimeIsoFormat_conformity(self):
        """
            method used for check the logLastDatetimeIsoFormat attribute conformity

                return:
                    bool
        """
        logLastDatetimeIsoFormatIsConform = False

        if self.check_attribute_type_conformity(self.logLastDatetimeIsoFormat, str):
            logLastDatetimeIsoFormatIsConform = True

        return logLastDatetimeIsoFormatIsConform

    def check_attributes_conformity(self):
        """
            method used for check the conformity of all attributes of the class

                return:
                    bool
        """
        attributesAreConform = False

        if File.check_attributes_conformity(self):
            if (self.check_logIsAnalyzed_conformity() and self.check_logIsValid_conformity()
                    and self.check_logEntryCount_conformity() and self.check_logDamagedLineCount_conformity()
                    and self.check_logLevelCounts_conformity()
                    and self.check_logFirstDatetime_conformity() and self.check_logLastDatetime_conformity()
                    and self.check_logFirstDatetimeIsoFormat_conformity() and self.check_logLastDatetimeIsoFormat_conformity()):
                attributesAreConform = True

        return attributesAreConform

    """restore methods"""
    def restore_file_informations(self, data: dict):
        """
            method used for set the informations of the file and of the log from a dict, without search on the disk

                return:
                    bool
        """
        success = False
        logDatetimes = {}

        if self.check_attribute_type_conformity(data["logIsAnalyzed"], bool) == False:
            raise TypeError("logIsAnalyzed must be bool")

        for key in ["logEntryCount", "logDamagedLineCount"]:
            if self.check_attribute_type_conformity(data[key], int) == False:
                raise TypeError(f"{key} must be int")

        if (self.check_attribute_type_conformity(data["logLevelCounts"], dict) == False
                or not all(self.check_attribute_type_conformity(level, str) for level in data["logLevelCounts"].keys())
                or not all(self.check_attribute_type_conformity(count, int) for count in data["logLevelCounts"].values())):
            raise TypeError("logLevelCounts must be dict with str keys and int values")

        for key in ["logFirstDatetimeIsoFormat", "logLastDatetimeIsoFormat"]:
            if self.check_attribute_type_conformity(data[key], str) == False:
                raise TypeError(f"{key} must be str")

            logDatetimes[key] = self.get_utc_datetime_from_iso_format(data[key]) if data[key] != "" else None

        if File.restore_file_informations(self, data):
            self._logIsAnalyzed = data["logIsAnalyzed"]
            self._logEntryCount = data["logEntryCount"]
            self._logDamagedLineCount = data["logDamagedLineCount"]
            self._logLevelCounts = copy.deepcopy(data["logLevelCounts"])
            self._logFirstDatetime = logDatetimes["logFirstDatetimeIsoFormat"]
            self._logLastDatetime = logDatetimes["logLastDatetimeIsoFormat"]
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
                    'logIsAnalyzed': self.logIsAnalyzed,
                    'logIsValid': self.logIsValid,
                    'logEntryCount': self.logEntryCount,
                    'logDamagedLineCount': self.logDamagedLineCount,
                    'logLevelCounts': self.logLevelCounts,
                    'logFirstDatetimeIsoFormat': self.logFirstDatetimeIsoFormat,
                    'logLastDatetimeIsoFormat': self.logLastDatetimeIsoFormat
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
            return (f"{File.__str__(self)}\
                logIsAnalyzed: {self.logIsAnalyzed}\n\
                logIsValid: {self.logIsValid}\n\
                logEntryCount: {self.logEntryCount}\n\
                logDamagedLineCount: {self.logDamagedLineCount}\n\
                logLevelCounts: {self.logLevelCounts}\n\
                logFirstDatetimeIsoFormat: {self.logFirstDatetimeIsoFormat}\n\
                logLastDatetimeIsoFormat: {self.logLastDatetimeIsoFormat}\n")
        else:
            return NOT_CONFORM_TEXT
