"""extra import"""
import json
from datetime import datetime

"""core imports"""
from classes.events.fileEvents.configFileEvents.encryptedConfigFileEvents.encryptedConfigFileEvent import *
from classes.events.errors.fileErrors.encryptedFileErrors.encryptedFileError import *
from classes.events.errors.fileErrors.configFileErrors.configFileError import *

"""basic values"""
BASIC_DESCRIPTION = "instance of encrypted config file error"
BASIC_CLASS_DESCRIPTION = "class contained all basic information/functinality of all encrypted config file error of the core"

class EncryptedConfigFileError(EncryptedConfigFileEvent, EncryptedFileError, ConfigFileError):
    """
        class contained all basic information/functionality of all encrypted config file error of the core:
            heritage:
                MainClass
                Exception
                Event
                Error
                ClassEvent
                ClassError
                FileEvent
                FileError
                EncryptedFileEvent
                EncryptedFileError
                ConfigFileEvent
                ConfigFileError
                EncryptedConfigFileEvent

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

                eventId: int
                eventType: str
                event: str
                subEvent: str
                eventDatetime: datetime
                eventCode: int
                eventLevel: int (0: default, 1: low, 2: medium, 3: high)
                processed: bool

                targetId: int
                targetClassUuid: str
                targetClassName: str
                targetClassId: int
                targetClassCode: int

                targetFilePath: str
                targetFileName: str
                targetFileSize: int
                targetFileChecksum: str

                targetEncryptedIsAnalyzed: bool
                targetEncryptedFormat: str
                targetEncryptedIsValid: bool

                targetConfigIsValid: bool
                targetConfigFormat: str
                targetConfigIsComplete: bool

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

                event informations:
                    eventId: id of the event (int)
                    eventType: type of the event, by default its family (str)
                    event: short text of what happened, it is also the message of the exception (str)
                    subEvent: free text used for give more precision on the event (str)
                    eventDatetime: datetime of the event, in UTC (datetime) (readonly)
                    strEventDatetime: text in the local time of the computer (str) (readonly)
                    eventDatetimeIsoFormat: iso text in UTC, used for save and transmit the datetime (str) (readonly)
                    eventCode: code of the event, see the error code values of globalValues.py (int (0: no code))
                    eventLevel: level of the event (int (0: default, 1: low, 2: medium, 3: high))
                    processed: allow to know if the event was processed, see treat and untreat (bool)

                target information:
                    targetId: id of the encrypted config file who raised the error (int)
                    targetClassUuid: uuid of the encrypted config file who raised the error (str)
                    targetClassName: class name of the encrypted config file who raised the error (str)
                    targetClassId: class id of the encrypted config file who raised the error (int)
                    targetClassCode: class code of the encrypted config file who raised the error (int)

                target file information:
                    targetFilePath: filePath of the target file (str)
                    targetFileName: fileName of the target file (str)
                    targetFileSize: fileSize of the target file (int(-1: file not found))
                    targetFileChecksum: fileChecksum of the target file (str)

                target encrypted information (never the content of the file, never the secret key):
                    targetEncryptedIsAnalyzed: encryptedIsAnalyzed of the target encrypted config file (bool)
                    targetEncryptedFormat: encryptedFormat of the target encrypted config file (str("": format not recognized))
                    targetEncryptedIsValid: encryptedIsValid of the target encrypted config file (bool)

                target config information (never the values of the config):
                    targetConfigIsValid: configIsValid of the target encrypted config file (bool)
                    targetConfigFormat: configFormat of the target encrypted config file (str: encrypted)
                    targetConfigIsComplete: configIsComplete of the target encrypted config file (bool)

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
                    check_attribute_type_conformity: method used for check if an attribute has the awaited type (return: bool)
                    __init_from_dict__: method used for initialize the class from a dict, written in MainClass (return: EncryptedConfigFileError)
                    __init_from_json__: method used for initialize the class from json value, written in MainClass (return: EncryptedConfigFileError)
                    __init_from_bytes__: method used for initialize the class from bytes value, written in MainClass (return: EncryptedConfigFileError)
    """

    def __init__(self, targetEncryptedIsAnalyzed: bool = False, targetEncryptedFormat: str = "", targetEncryptedIsValid: bool = False, targetConfigIsValid: bool = False, targetConfigFormat: str = "", targetConfigIsComplete: bool = False, targetFilePath: str = "", targetFileName: str = "", targetFileSize: int = -1, targetFileChecksum: str = "", targetId: int = 0, targetClassUuid: str = "", targetClassName: str = "", targetClassId: int = 0, targetClassCode: int = 0, eventId: int = 0, eventType: str = "encryptedConfigFileError", event: str = "encrypted config file error", subEvent: str = "", eventDatetime: datetime = None, eventCode: int = 0, eventLevel: int = 0, processed: bool = False, id: int = 0, readOnly: bool = True, classType: str = "EncryptedConfigFileError", description: str = BASIC_DESCRIPTION, extraData: dict = None, classId: int = 0, classLevel: int = 0, classCode: int = 0, className: str = "EncryptedConfigFileError", isActive: bool = True, instanceVersion: int = 1, classDescription: str = BASIC_CLASS_DESCRIPTION, tags: list = None, sourceName: str = BASIC_SOURCE_NAME, timeToLive: int = 0, priority: int = 0):
        try:
            # only the default values are different: the mother checks and keeps all the attributes
            EncryptedConfigFileEvent.__init__(self,
                                              targetEncryptedIsAnalyzed=targetEncryptedIsAnalyzed,
                                              targetEncryptedFormat=targetEncryptedFormat,
                                              targetEncryptedIsValid=targetEncryptedIsValid,
                                              targetConfigIsValid=targetConfigIsValid,
                                              targetConfigFormat=targetConfigFormat,
                                              targetConfigIsComplete=targetConfigIsComplete,
                                              targetFilePath=targetFilePath,
                                              targetFileName=targetFileName,
                                              targetFileSize=targetFileSize,
                                              targetFileChecksum=targetFileChecksum,
                                              targetId=targetId,
                                              targetClassUuid=targetClassUuid,
                                              targetClassName=targetClassName,
                                              targetClassId=targetClassId,
                                              targetClassCode=targetClassCode,
                                              eventId=eventId,
                                              eventType=eventType,
                                              event=event,
                                              subEvent=subEvent,
                                              eventDatetime=eventDatetime,
                                              eventCode=eventCode,
                                              eventLevel=eventLevel,
                                              processed=processed,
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
