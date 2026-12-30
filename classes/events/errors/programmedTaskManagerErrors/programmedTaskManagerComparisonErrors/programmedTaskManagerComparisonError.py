"""extra import"""

"""core imports"""
from classes.events.errors.classErrors.classComparisonErrors.classComparisonError import *
from classes.events.errors.programmedTaskManagerErrors.programmedTaskManagerError import *

"""basic values"""
BASIC_DESCRIPTION = "instance of programmed task manager comparison error"
BASIC_CLASS_DESCRIPTION = "class contained all basic information/functinality of all programmed task manager comparison error of the core"

class ProgrammedTaskManagerComparisonError(ClassComparisonError, ProgrammedTaskManagerError):
    """
        class contained all basic information/functionality of all programmed task manager comparison error of the core:
            heritage:
                MainClass
                Exception
                Event
                Error
                ClassEvent
                ClassError
                ClassComparisonEvent
                ClassComparisonError
                ProgrammedTaskManagerEvent
                ProgrammedTaskManagerError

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

                targetProgrammedTaskManagerName: str
                targetProgrammedTaskManagerTasksCount: int
                targetProgrammedTaskManagerRunningTasksCount: int
                targetProgrammedTaskManagerIsRunning: bool

                comparedId: int
                comparedClassUuid: str
                comparedClassName: str
                comparedClassId: int
                comparedClassCode: int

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
                    eventCode: code of the event, see the error code values of globalValues (int (0: no code))
                    eventLevel: level of the event (int (0: default, 1: low, 2: medium, 3: high))
                    processed: allow to know if the event was processed, see treat and untreat (bool)

                target information:
                    targetId: id of the primary target programmed task manager involved in the comparison error (int)
                    targetClassUuid: uuid of the primary target programmed task manager (str)
                    targetClassName: class name of the primary target programmed task manager (str)
                    targetClassId: class id of the primary target programmed task manager (int)
                    targetClassCode: class code of the primary target programmed task manager (int)

                target programmed task manager information:
                    targetProgrammedTaskManagerName: programmedTaskManagerName of the target programmed task manager (str)
                    targetProgrammedTaskManagerTasksCount: programmedTasksCount of the target programmed task manager: number of tasks (int)
                    targetProgrammedTaskManagerRunningTasksCount: runningProgrammedTasksCount of the target programmed task manager: number of tasks whose action is in progress (int)
                    targetProgrammedTaskManagerIsRunning: programmedTaskManagerIsRunning of the target programmed task manager (bool)

                compared information:
                    comparedId: id of the secondary compared programmed task manager (int)
                    comparedClassUuid: uuid of the secondary compared programmed task manager (str)
                    comparedClassName: class name of the secondary compared programmed task manager (str)
                    comparedClassId: class id of the secondary compared programmed task manager (int)
                    comparedClassCode: class code of the secondary compared programmed task manager (int)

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
                    __init_from_dict__: method used for initialize the class from a dict, written in MainClass (return: ProgrammedTaskManagerComparisonError)
                    __init_from_json__: method used for initialize the class from json value, written in MainClass (return: ProgrammedTaskManagerComparisonError)
                    __init_from_bytes__: method used for initialize the class from bytes value, written in MainClass (return: ProgrammedTaskManagerComparisonError)

                check methods:
                    check_attributes_conformity: method used for check the conformity of all attributes of the class (return: bool)

                update methods:
                    update: used for update the class from a dict, the unknown keys are ignored (return: bool)

                trans type methods:
                    to_dict: used for trans type the class in dict (return: dict ({} if the class is not conform))
                    from_dict: used for set the class from dict, the class does not change if a data is bad (return: bool)

                base methods:
                    __str__: text of the class (return: str (NOT_CONFORM_TEXT if the class is not conform))
    """

    def __init__(self, comparedId: int = 0, comparedClassUuid: str = "", comparedClassName: str = "", comparedClassId: int = 0, comparedClassCode: int = 0, targetProgrammedTaskManagerName: str = "", targetProgrammedTaskManagerTasksCount: int = 0, targetProgrammedTaskManagerRunningTasksCount: int = 0, targetProgrammedTaskManagerIsRunning: bool = False, targetId: int = 0, targetClassUuid: str = "", targetClassName: str = "", targetClassId: int = 0, targetClassCode: int = 0, eventId: int = 0, eventType: str = "programmedTaskManagerComparisonError", event: str = "programmed task manager comparison error", subEvent: str = "", eventDatetime: datetime = None, eventCode: int = CODE_FAILURE, eventLevel: int = LEVEL_MEDIUM, processed: bool = False, id: int = 0, readOnly: bool = True, classType: str = "ProgrammedTaskManagerComparisonError", description: str = BASIC_DESCRIPTION, extraData: dict = None, classId: int = 0, classLevel: int = 0, classCode: int = 0, className: str = "ProgrammedTaskManagerComparisonError", isActive: bool = True, instanceVersion: int = 1, classDescription: str = BASIC_CLASS_DESCRIPTION, tags: list = None, sourceName: str = BASIC_SOURCE_NAME, timeToLive: int = 0, priority: int = 0):
        try:
            ClassComparisonError.__init__(self,
                                          comparedId=comparedId,
                                          comparedClassUuid=comparedClassUuid,
                                          comparedClassName=comparedClassName,
                                          comparedClassId=comparedClassId,
                                          comparedClassCode=comparedClassCode,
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

            if self.check_attribute_type_conformity(targetProgrammedTaskManagerName, str):
                if self.check_attribute_type_conformity(targetProgrammedTaskManagerTasksCount, int):
                    if self.check_attribute_type_conformity(targetProgrammedTaskManagerRunningTasksCount, int):
                        if self.check_attribute_type_conformity(targetProgrammedTaskManagerIsRunning, bool):
                            self._targetProgrammedTaskManagerName = targetProgrammedTaskManagerName
                            self._targetProgrammedTaskManagerTasksCount = targetProgrammedTaskManagerTasksCount
                            self._targetProgrammedTaskManagerRunningTasksCount = targetProgrammedTaskManagerRunningTasksCount
                            self._targetProgrammedTaskManagerIsRunning = targetProgrammedTaskManagerIsRunning
                        else:
                            raise TypeError("targetProgrammedTaskManagerIsRunning must be bool")
                    else:
                        raise TypeError("targetProgrammedTaskManagerRunningTasksCount must be int")
                else:
                    raise TypeError("targetProgrammedTaskManagerTasksCount must be int")
            else:
                raise TypeError("targetProgrammedTaskManagerName must be str")

        except Exception as error:
            raise error

    ###methods###
    """check methods"""
    def check_attributes_conformity(self):
        attributesAreConform = False

        if ClassComparisonError.check_attributes_conformity(self):
            if (self.check_targetProgrammedTaskManagerName_conformity()
                    and self.check_targetProgrammedTaskManagerTasksCount_conformity()
                    and self.check_targetProgrammedTaskManagerRunningTasksCount_conformity()
                    and self.check_targetProgrammedTaskManagerIsRunning_conformity()):
                attributesAreConform = True

        return attributesAreConform

    """update methods"""
    def update(self, updateData: dict):
        success = False

        if self.readOnly == False:
            if self.check_attribute_type_conformity(updateData, dict):
                for key in updateData.keys():
                    if key == "targetProgrammedTaskManagerName":
                        self.targetProgrammedTaskManagerName = updateData[key]
                        success = True

                    elif key == "targetProgrammedTaskManagerTasksCount":
                        self.targetProgrammedTaskManagerTasksCount = updateData[key]
                        success = True

                    elif key == "targetProgrammedTaskManagerRunningTasksCount":
                        self.targetProgrammedTaskManagerRunningTasksCount = updateData[key]
                        success = True

                    elif key == "targetProgrammedTaskManagerIsRunning":
                        self.targetProgrammedTaskManagerIsRunning = updateData[key]
                        success = True

                    else:
                        pass

                # the mother updates its own attributes
                if ClassComparisonError.update(self, updateData):
                    success = True

        return success

    """trans type methods"""
    def to_dict(self, excludeChecksum: bool = False):
        superData = False
        data = {}

        if self.check_conformity():
            superData = ClassComparisonError.to_dict(self, excludeChecksum)

            if self.check_attribute_type_conformity(superData, dict):
                data = {
                    'targetProgrammedTaskManagerName': self.targetProgrammedTaskManagerName,
                    'targetProgrammedTaskManagerTasksCount': self.targetProgrammedTaskManagerTasksCount,
                    'targetProgrammedTaskManagerRunningTasksCount': self.targetProgrammedTaskManagerRunningTasksCount,
                    'targetProgrammedTaskManagerIsRunning': self.targetProgrammedTaskManagerIsRunning
                }

                # add the attributes of the mother
                data.update(superData)

        return data

    def from_dict(self, data: dict):
        success = False

        if self.check_attribute_type_conformity(data, dict):
            if self.readOnly == False:
                # if a data is bad, the class takes back these values
                backup = self.__dict__.copy()

                try:
                    self.targetProgrammedTaskManagerName = data['targetProgrammedTaskManagerName']
                    self.targetProgrammedTaskManagerTasksCount = data['targetProgrammedTaskManagerTasksCount']
                    self.targetProgrammedTaskManagerRunningTasksCount = data['targetProgrammedTaskManagerRunningTasksCount']
                    self.targetProgrammedTaskManagerIsRunning = data['targetProgrammedTaskManagerIsRunning']

                    if ClassComparisonError.from_dict(self, data):
                        success = True

                except Exception as error:
                    success = False

                if not success:
                    self.__dict__.update(backup)

        return success

    """base methods"""
    def __str__(self):
        if self.check_conformity():
            return (f"{ClassComparisonError.__str__(self)}\
                targetProgrammedTaskManagerName: {self.targetProgrammedTaskManagerName}\n\
                targetProgrammedTaskManagerTasksCount: {self.targetProgrammedTaskManagerTasksCount}\n\
                targetProgrammedTaskManagerRunningTasksCount: {self.targetProgrammedTaskManagerRunningTasksCount}\n\
                targetProgrammedTaskManagerIsRunning: {self.targetProgrammedTaskManagerIsRunning}\n")
        else:
            return NOT_CONFORM_TEXT
