"""extra import"""

"""core imports"""
from classes.events.errors.classErrors.classComparisonErrors.classComparisonError import *
from classes.events.errors.measureHistoryErrors.measureHistoryError import *

"""basic values"""
BASIC_DESCRIPTION = "instance of measure history comparison error"
BASIC_CLASS_DESCRIPTION = "class contained all basic information/functinality of all measure history comparison error of the core"

class MeasureHistoryComparisonError(ClassComparisonError, MeasureHistoryError):
    """
        class contained all basic information/functionality of all measure history comparison error of the core:
            heritage:
                MainClass
                Exception
                Event
                Error
                ClassEvent
                ClassError
                ClassComparisonEvent
                ClassComparisonError
                MeasureHistoryEvent
                MeasureHistoryError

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

                targetMeasureHistoryType: str
                targetMeasureHistoryPointsCount: int
                targetMeasureHistoryUnit: str
                targetMeasureHistorySourceId: str
                targetMeasureHistorySourceName: str
                targetMeasureHistoryPlaceId: str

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
                    targetId: id of the primary target measure history involved in the comparison error (int)
                    targetClassUuid: uuid of the primary target measure history (str)
                    targetClassName: class name of the primary target measure history (str)
                    targetClassId: class id of the primary target measure history (int)
                    targetClassCode: class code of the primary target measure history (int)

                target measure history information:
                    targetMeasureHistoryType: measureHistoryType of the target measure history: what is measured (str)
                    targetMeasureHistoryPointsCount: measureHistoryPointsCount of the target measure history: number of points (int)
                    targetMeasureHistoryUnit: measureHistoryUnit of the target measure history (str)
                    targetMeasureHistorySourceId: measureHistorySourceId of the target measure history: what measures, example: the uuid of a device (str)
                    targetMeasureHistorySourceName: measureHistorySourceName of the target measure history (str)
                    targetMeasureHistoryPlaceId: measureHistoryPlaceId of the target measure history: place where the source was (str)

                compared information:
                    comparedId: id of the secondary compared measure history (int)
                    comparedClassUuid: uuid of the secondary compared measure history (str)
                    comparedClassName: class name of the secondary compared measure history (str)
                    comparedClassId: class id of the secondary compared measure history (int)
                    comparedClassCode: class code of the secondary compared measure history (int)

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
                    __init_from_dict__: method used for initialize the class from a dict, written in MainClass (return: MeasureHistoryComparisonError)
                    __init_from_json__: method used for initialize the class from json value, written in MainClass (return: MeasureHistoryComparisonError)
                    __init_from_bytes__: method used for initialize the class from bytes value, written in MainClass (return: MeasureHistoryComparisonError)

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

    def __init__(self, comparedId: int = 0, comparedClassUuid: str = "", comparedClassName: str = "", comparedClassId: int = 0, comparedClassCode: int = 0, targetMeasureHistoryType: str = "", targetMeasureHistoryPointsCount: int = 0, targetMeasureHistoryUnit: str = "", targetMeasureHistorySourceId: str = "", targetMeasureHistorySourceName: str = "", targetMeasureHistoryPlaceId: str = "", targetId: int = 0, targetClassUuid: str = "", targetClassName: str = "", targetClassId: int = 0, targetClassCode: int = 0, eventId: int = 0, eventType: str = "measureHistoryComparisonError", event: str = "measure history comparison error", subEvent: str = "", eventDatetime: datetime = None, eventCode: int = CODE_FAILURE, eventLevel: int = LEVEL_MEDIUM, processed: bool = False, id: int = 0, readOnly: bool = True, classType: str = "MeasureHistoryComparisonError", description: str = BASIC_DESCRIPTION, extraData: dict = None, classId: int = 0, classLevel: int = 0, classCode: int = 0, className: str = "MeasureHistoryComparisonError", isActive: bool = True, instanceVersion: int = 1, classDescription: str = BASIC_CLASS_DESCRIPTION, tags: list = None, sourceName: str = BASIC_SOURCE_NAME, timeToLive: int = 0, priority: int = 0):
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

            if self.check_attribute_type_conformity(targetMeasureHistoryType, str):
                if self.check_attribute_type_conformity(targetMeasureHistoryPointsCount, int):
                    if self.check_attribute_type_conformity(targetMeasureHistoryUnit, str):
                        if self.check_attribute_type_conformity(targetMeasureHistorySourceId, str):
                            if self.check_attribute_type_conformity(targetMeasureHistorySourceName, str):
                                if self.check_attribute_type_conformity(targetMeasureHistoryPlaceId, str):
                                    self._targetMeasureHistoryType = targetMeasureHistoryType
                                    self._targetMeasureHistoryPointsCount = targetMeasureHistoryPointsCount
                                    self._targetMeasureHistoryUnit = targetMeasureHistoryUnit
                                    self._targetMeasureHistorySourceId = targetMeasureHistorySourceId
                                    self._targetMeasureHistorySourceName = targetMeasureHistorySourceName
                                    self._targetMeasureHistoryPlaceId = targetMeasureHistoryPlaceId
                                else:
                                    raise TypeError("targetMeasureHistoryPlaceId must be str")
                            else:
                                raise TypeError("targetMeasureHistorySourceName must be str")
                        else:
                            raise TypeError("targetMeasureHistorySourceId must be str")
                    else:
                        raise TypeError("targetMeasureHistoryUnit must be str")
                else:
                    raise TypeError("targetMeasureHistoryPointsCount must be int")
            else:
                raise TypeError("targetMeasureHistoryType must be str")

        except Exception as error:
            raise error

    ###methods###
    """check methods"""
    def check_attributes_conformity(self):
        attributesAreConform = False

        if ClassComparisonError.check_attributes_conformity(self):
            if (self.check_targetMeasureHistoryType_conformity()
                    and self.check_targetMeasureHistoryPointsCount_conformity()
                    and self.check_targetMeasureHistoryUnit_conformity()
                    and self.check_targetMeasureHistorySourceId_conformity()
                    and self.check_targetMeasureHistorySourceName_conformity()
                    and self.check_targetMeasureHistoryPlaceId_conformity()):
                attributesAreConform = True

        return attributesAreConform

    """update methods"""
    def update(self, updateData: dict):
        success = False

        if self.readOnly == False:
            if self.check_attribute_type_conformity(updateData, dict):
                for key in updateData.keys():
                    if key == "targetMeasureHistoryType":
                        self.targetMeasureHistoryType = updateData[key]
                        success = True

                    elif key == "targetMeasureHistoryPointsCount":
                        self.targetMeasureHistoryPointsCount = updateData[key]
                        success = True

                    elif key == "targetMeasureHistoryUnit":
                        self.targetMeasureHistoryUnit = updateData[key]
                        success = True

                    elif key == "targetMeasureHistorySourceId":
                        self.targetMeasureHistorySourceId = updateData[key]
                        success = True

                    elif key == "targetMeasureHistorySourceName":
                        self.targetMeasureHistorySourceName = updateData[key]
                        success = True

                    elif key == "targetMeasureHistoryPlaceId":
                        self.targetMeasureHistoryPlaceId = updateData[key]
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
                    'targetMeasureHistoryType': self.targetMeasureHistoryType,
                    'targetMeasureHistoryPointsCount': self.targetMeasureHistoryPointsCount,
                    'targetMeasureHistoryUnit': self.targetMeasureHistoryUnit,
                    'targetMeasureHistorySourceId': self.targetMeasureHistorySourceId,
                    'targetMeasureHistorySourceName': self.targetMeasureHistorySourceName,
                    'targetMeasureHistoryPlaceId': self.targetMeasureHistoryPlaceId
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
                    self.targetMeasureHistoryType = data['targetMeasureHistoryType']
                    self.targetMeasureHistoryPointsCount = data['targetMeasureHistoryPointsCount']
                    self.targetMeasureHistoryUnit = data['targetMeasureHistoryUnit']
                    self.targetMeasureHistorySourceId = data['targetMeasureHistorySourceId']
                    self.targetMeasureHistorySourceName = data['targetMeasureHistorySourceName']
                    self.targetMeasureHistoryPlaceId = data['targetMeasureHistoryPlaceId']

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
                targetMeasureHistoryType: {self.targetMeasureHistoryType}\n\
                targetMeasureHistoryPointsCount: {self.targetMeasureHistoryPointsCount}\n\
                targetMeasureHistoryUnit: {self.targetMeasureHistoryUnit}\n\
                targetMeasureHistorySourceId: {self.targetMeasureHistorySourceId}\n\
                targetMeasureHistorySourceName: {self.targetMeasureHistorySourceName}\n\
                targetMeasureHistoryPlaceId: {self.targetMeasureHistoryPlaceId}\n")
        else:
            return NOT_CONFORM_TEXT
