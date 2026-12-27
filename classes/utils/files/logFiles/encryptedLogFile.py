"""extra import"""
import base64
import copy
from datetime import datetime

"""core imports"""
from globalValues import BASIC_LOG_LEVEL
from globalValues import MINIMUM_LOG_LEVEL
from classes.utils.files.encryptedFile import *
from classes.utils.files.logFiles.logFile import *
from classes.tools.encryptionTools.encryptionTool import EncryptionTool
from classes.tools.fileTools.logFileTools.encryptedLogFileTool import EncryptedLogFileTool

"""basic values"""
BASIC_DESCRIPTION = "instance of encrypted log file"
BASIC_CLASS_DESCRIPTION = "class contained all informations of an encrypted log file of the disk"

class EncryptedLogFile(EncryptedFile, LogFile):
    """
        class contained all informations of an encrypted log file of the disk, searched with the FileTool, the EncryptedFileTool and the EncryptedLogFileTool:
            heritage:
                MainClass
                File
                EncryptedFile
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

                encrypted informations (the content of the file and the secret key are never kept):
                    encryptedIsAnalyzed: allow to know if the content was decrypted with the good secret key at the last search, see analyze (bool) (readonly)
                    encryptedFormat: method of encryption recognized with the first line (SEN1: see ENCRYPTION_MARK), "" if the file is not encrypted by senna (str) (readonly)
                    encryptedIsValid: allow to know if the file begins with a complete encrypted line, it does not say if the content can be decrypted (bool) (readonly)

                log informations (known only after analyze, which needs the secret key, the messages and the sources of the entries are never kept):
                    (the log is read line by line by analyze, whatever includeChecksum)
                    logIsAnalyzed: allow to know if the log was decrypted at the last search (bool) (readonly)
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

            (each entry is encrypted alone, on its own line: see EncryptedLogFileTool)
            (without the secret key, only the outside of the file is known: analyze reads the log with the secret key)
            (the secret key is never kept by the class: it is given to each method, and it is never in to_dict)
            (a locked class can read the log, but it can not write it: see readOnly)

            methods:
                __init__: init of the class, search the informations of the file on the disk

                static methods:
                    check_attribute_type_conformity: method used for check if an attribute has the awaited type (return: bool)
                    __init_from_dict__: method used for initialize the class from a dict, without search on the disk, written in MainClass (return: EncryptedLogFile)
                    __init_from_json__: method used for initialize the class from json value, without search on the disk, written in MainClass (return: EncryptedLogFile)
                    __init_from_bytes__: method used for initialize the class from bytes value, without search on the disk, written in MainClass (return: EncryptedLogFile)
                    normalize_path: method used for get the absolute path of a file without follow the link (return: str)
                    search_encrypted_informations: method used for search the informations known without the secret key, with the first line (return: dict)
                    search_log_informations: method used for get the informations of a log not decrypted (return: dict)
                    search_content_informations: method used for search the informations known only with the secret key (return: dict)
                    search_file_informations: method used for search all the informations of an encrypted log file on the disk (return: dict)

                check methods:
                    check_attributes_conformity: method used for check the conformity of all attributes of the class (return: bool)

                restore methods:
                    restore_file_informations: method used for set the informations of the file and of the log from a dict (return: bool)

                content methods:
                    read_content: method used for read and decrypt all the log, in the format of the LogFileTool (return: bytes, defaultValue if the reading failed)
                    write_content: always refused, a log is completed entry by entry (return: bool)
                    read_log_entries: method used for read and decrypt the entries of the log, with optional filters (return: list, defaultValue if the reading failed)
                    append_log_entry: method used for append an encrypted entry at the end of the log (return: bool)

                trans type methods:
                    to_dict: used for trans type the class in dict (return: dict ({} if the class is not conform))

                base methods:
                    __str__: text of the class (return: str (NOT_CONFORM_TEXT if the class is not conform))
    """

    def __init__(self, filePath: str = "", includeChecksum: bool = True, id: int = 0, readOnly: bool = True, classType: str = "EncryptedLogFile", description: str = BASIC_DESCRIPTION, extraData: dict = None, classId: int = 0, classLevel: int = 0, classCode: int = 0, className: str = "EncryptedLogFile", isActive: bool = True, instanceVersion: int = 1, classDescription: str = BASIC_CLASS_DESCRIPTION, tags: list = None, sourceName: str = BASIC_SOURCE_NAME, timeToLive: int = 0, priority: int = 0):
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

        except Exception as error:
            raise error

    ###static methods###
    @staticmethod
    def search_encrypted_informations(filePath: str):
        """
            method used for search the informations known without the secret key, with only the beginning of the file
            (the encrypted lines are written in base64: the first one is converted before the search of the mark of senna)

                return:
                    dict
        """
        firstData = False
        sample = BytesFile.read_bytes_sample(filePath)

        if EncryptedLogFile.check_attribute_type_conformity(sample, bytes):
            firstLine = EncryptedLogFileTool.clean_log_line(sample.split(b"\n")[0])

            # a very long line is cut by the sample: base64 works by groups of 4 characters, the last incomplete group is removed
            firstLine = firstLine[:len(firstLine) // 4 * 4]

            try:
                firstData = base64.b64decode(firstLine, validate=True)
            except Exception:
                firstData = False

        return {
            'encryptedIsAnalyzed': False,
            'encryptedFormat': EncryptedLogFile.search_encrypted_format(firstData),
            'encryptedIsValid': EncryptionTool.check_encrypted_data_conformity(firstData)
        }

    @staticmethod
    def search_log_informations(filePath: str, withAnalysis: bool = True):
        """
            method used for get the informations of a log not decrypted: without the secret key, nothing is known

                return:
                    dict
        """
        return EncryptedLogFile.convert_log_summary(False)

    @staticmethod
    def search_content_informations(filePath: str, secretKey: str):
        """
            method used for search the informations known only with the secret key: the log is read line by line

                return:
                    dict
        """
        informations = EncryptedLogFile.convert_log_summary(EncryptedLogFileTool.read_log_summary(filePath, secretKey))
        informations["encryptedIsAnalyzed"] = informations["logIsAnalyzed"]

        return informations

    @staticmethod
    def search_file_informations(filePath: str, includeChecksum: bool = True):
        """
            method used for search all the informations of an encrypted log file on the disk with the FileTool, the EncryptedFileTool and the EncryptedLogFileTool

                return:
                    dict
        """
        informations = EncryptedFile.search_file_informations(filePath, includeChecksum)
        informations.update(EncryptedLogFile.search_encrypted_informations(informations["filePath"]))
        informations.update(EncryptedLogFile.search_log_informations(informations["filePath"], includeChecksum))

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

        if EncryptedFile.restore_file_informations(self, data):
            self._logIsAnalyzed = data["logIsAnalyzed"]
            self._logEntryCount = data["logEntryCount"]
            self._logDamagedLineCount = data["logDamagedLineCount"]
            self._logLevelCounts = copy.deepcopy(data["logLevelCounts"])
            self._logFirstDatetime = logDatetimes["logFirstDatetimeIsoFormat"]
            self._logLastDatetime = logDatetimes["logLastDatetimeIsoFormat"]
            success = True

        return success

    """content methods"""
    def read_content(self, secretKey: str, defaultValue=False):
        """
            method used for read and decrypt all the log, in the format of the LogFileTool: one line by entry
            (the damaged lines are ignored)

                return:
                    bytes (defaultValue if the reading failed)
        """
        content = defaultValue
        entries = self.read_log_entries(secretKey)

        if self.check_attribute_type_conformity(entries, list):
            content = b"".join(LogFileTool.convert_log_entry_to_line(entry) for entry in entries)

        return content

    def write_content(self, content: bytes, secretKey: str):
        """
            method used for refuse to replace all the log: a log is completed entry by entry, see append_log_entry

                return:
                    bool (always False)
        """
        return False

    def read_log_entries(self, secretKey: str, minimumLevel: str = MINIMUM_LOG_LEVEL, startDatetime: datetime = None, endDatetime: datetime = None, sourceName: str = None, searchedMessage: str = None, maxEntries: int = 0, defaultValue=False):
        """
            method used for read and decrypt the entries of the log, with the optional filters of the EncryptedLogFileTool, the entries are not kept by the class
            (a log without entry return []: compare with defaultValue for recognize a failure)

                return:
                    list of dict (defaultValue if the reading failed)
        """
        return EncryptedLogFileTool.read_log_entries(self.filePath, secretKey, minimumLevel=minimumLevel, startDatetime=startDatetime, endDatetime=endDatetime, sourceName=sourceName, searchedMessage=searchedMessage, maxEntries=maxEntries, defaultValue=defaultValue)

    def append_log_entry(self, message: str, secretKey: str, level: str = BASIC_LOG_LEVEL, sourceName: str = BASIC_SOURCE_NAME, entryDatetime: datetime = None):
        """
            method used for append an encrypted entry at the end of the log, dated now if entryDatetime is None
            (the informations of the class do not change: read all the log at each entry would be too slow, use analyze for update them)

                return:
                    bool (False if the class is locked or if the writing failed)
        """
        success = False

        if self.readOnly == False:
            success = EncryptedLogFileTool.append_log_entry(self.filePath, message, secretKey, level=level, sourceName=sourceName, entryDatetime=entryDatetime)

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
            superData = EncryptedFile.to_dict(self, excludeChecksum)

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
            return (f"{EncryptedFile.__str__(self)}\
                logIsAnalyzed: {self.logIsAnalyzed}\n\
                logIsValid: {self.logIsValid}\n\
                logEntryCount: {self.logEntryCount}\n\
                logDamagedLineCount: {self.logDamagedLineCount}\n\
                logLevelCounts: {self.logLevelCounts}\n\
                logFirstDatetimeIsoFormat: {self.logFirstDatetimeIsoFormat}\n\
                logLastDatetimeIsoFormat: {self.logLastDatetimeIsoFormat}\n")
        else:
            return NOT_CONFORM_TEXT
