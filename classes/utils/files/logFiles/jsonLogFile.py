"""extra import"""
import copy
import json
from datetime import datetime

"""core imports"""
from classes.utils.files.jsonFile import *
from classes.utils.files.logFiles.logFile import *
from classes.tools.fileTools.logFileTools.jsonLogFileTool import JsonLogFileTool

"""basic values"""
BASIC_DESCRIPTION = "instance of json log file"
BASIC_CLASS_DESCRIPTION = "class contained all informations of a json log file of the disk"

class JsonLogFile(JsonFile, LogFile):
    """
        class contained all informations of a json log file of the disk, searched with the FileTool and the JsonLogFileTool:
            heritage:
                MainClass
                File
                JsonFile
                LogFile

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

                json informations (they describe the lines of the log: a json log contains one json object by line, the complete file is not one json document):
                    jsonIsValid: allow to know if all the lines are a conform json entry, same value as logIsValid (bool) (readonly)
                    jsonRootType: always "lines", "" if the log is not analyzed (str) (readonly)
                    jsonKeys: always empty, the lines have no common root (list(str)) (readonly)
                    jsonLength: number of entries of the log, same value as logEntryCount (int) (readonly)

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
                    __init_from_dict__: method used for initialize the class from a dict, without search on the disk (return: JsonLogFile)
                    __init_from_json__: method used for initialize the class from json value, without search on the disk (return: JsonLogFile)
                    __init_from_bytes__: method used for initialize the class from bytes value, without search on the disk (return: JsonLogFile)
                    normalize_path: method used for get the absolute path of a file without follow the link (return: str)
                    convert_log_to_json_informations: method used for get the json informations of the log from its log informations (return: dict)
                    search_json_informations: method used for search the json informations of a json log on the disk, line by line (return: dict)
                    search_log_informations: method used for search the informations of the log of a file on the disk (return: dict)
                    search_file_informations: method used for search all the informations of a json log file on the disk (return: dict)

                check methods:
                    check_attributes_conformity: method used for check the conformity of all attributes of the class (return: bool)

                restore methods:
                    restore_file_informations: method used for set the informations of the file and of the log from a dict (return: bool)

                trans type methods:
                    to_dict: used for trans type the class in dict (return: dict ({} if the class is not conform))

                base methods:
                    __str__: text of the class (return: str (NOT_CONFORM_TEXT if the class is not conform))
    """

    def __init__(self, filePath: str = "", includeChecksum: bool = True, id: int = 0, readOnly: bool = True, classType: str = "JsonLogFile", description: str = BASIC_DESCRIPTION, extraData: dict = None, classId: int = 0, classLevel: int = 0, classCode: int = 0, className: str = "JsonLogFile", isActive: bool = True, instanceVersion: int = 1, classDescription: str = BASIC_CLASS_DESCRIPTION, tags: list = None, sourceName: str = BASIC_SOURCE_NAME, timeToLive: int = 0, priority: int = 0):
        try:
            JsonFile.__init__(self,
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
                    JsonLogFile
        """
        self = False

        try:
            if JsonLogFile.check_attribute_type_conformity(data, dict):
                try:
                    self = JsonLogFile(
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
                    JsonLogFile
        """
        self = dictData = False

        try:
            dictData = json.loads(data)

            self = JsonLogFile.__init_from_dict__(dictData)

        except Exception as error:
            raise error

        return self

    @staticmethod
    def __init_from_bytes__(data):
        """
            method used for init the class from a bytes value

                return:
                    JsonLogFile
        """
        self = dictData = False

        try:
            if JsonLogFile.check_attribute_type_conformity(data, bytes):
                self = JsonLogFile.__init_from_json__(data.decode(BYTES_ENCODING))
            else:
                raise TypeError("data must be bytes")

        except Exception as error:
            raise error

        return self

    @staticmethod
    def convert_log_to_json_informations(logInformations: dict):
        """
            method used for get the json informations of the log from its log informations
            (a json log contains one json object by line: the complete file is not one json document, so the json informations describe the lines)

                return:
                    dict
        """
        return {
            'jsonIsValid': logInformations["logIsAnalyzed"] and logInformations["logDamagedLineCount"] == 0,
            'jsonRootType': "lines" if logInformations["logIsAnalyzed"] else "",
            'jsonKeys': [],
            'jsonLength': logInformations["logEntryCount"]
        }

    @staticmethod
    def search_json_informations(filePath: str):
        """
            method used for search the json informations of a json log on the disk, line by line
            (JsonFile.search_json_informations load all the content in memory and refuse a file with several json objects)

                return:
                    dict
        """
        return JsonLogFile.convert_log_to_json_informations(JsonLogFile.search_log_informations(filePath))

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
            summary = JsonLogFileTool.read_log_summary(filePath)

        return JsonLogFile.convert_log_summary(summary)

    @staticmethod
    def search_file_informations(filePath: str, includeChecksum: bool = True):
        """
            method used for search all the informations of a json log file on the disk with the FileTool and the JsonLogFileTool

                return:
                    dict
        """
        informations = File.search_file_informations(filePath, includeChecksum)
        logInformations = JsonLogFile.search_log_informations(informations["filePath"], includeChecksum)

        # the file is read only once: the json informations come from the log informations
        informations.update(JsonLogFile.convert_log_to_json_informations(logInformations))
        informations.update(logInformations)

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

        if JsonFile.check_attributes_conformity(self):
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

        if JsonFile.restore_file_informations(self, data):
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
            superData = JsonFile.to_dict(self, excludeChecksum)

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
            return (f"{JsonFile.__str__(self)}\
                logIsAnalyzed: {self.logIsAnalyzed}\n\
                logIsValid: {self.logIsValid}\n\
                logEntryCount: {self.logEntryCount}\n\
                logDamagedLineCount: {self.logDamagedLineCount}\n\
                logLevelCounts: {self.logLevelCounts}\n\
                logFirstDatetimeIsoFormat: {self.logFirstDatetimeIsoFormat}\n\
                logLastDatetimeIsoFormat: {self.logLastDatetimeIsoFormat}\n")
        else:
            return NOT_CONFORM_TEXT
