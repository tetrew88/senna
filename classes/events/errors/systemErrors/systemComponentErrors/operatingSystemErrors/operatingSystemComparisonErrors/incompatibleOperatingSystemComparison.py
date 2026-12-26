"""extra import"""
import json
from datetime import datetime

"""core imports"""
from classes.events.errors.systemErrors.systemComponentErrors.systemComponentComparisonErrors.incompatibleSystemComponentComparison import *
from classes.events.errors.systemErrors.systemComponentErrors.operatingSystemErrors.operatingSystemComparisonErrors.operatingSystemComparisonError import *

"""basic values"""
BASIC_DESCRIPTION = "instance of incompatible operating system comparison error"
BASIC_CLASS_DESCRIPTION = "class contained all basic information/functinality of an incompatible operating system comparison error"

class IncompatibleOperatingSystemComparison(IncompatibleSystemComponentComparison, OperatingSystemComparisonError):
    """
        class contained all basic information/functinality of an incompatible operating system comparison error:
            heritage:
                MainClass
                Exception
                Event
                Error
                ClassEvent
                ClassError
                ClassComparisonEvent
                ClassComparisonError
                SystemComponentEvent
                SystemComponentError
                SystemComponentComparisonError
                IncompatibleSystemComponentComparison
                OperatingSystemEvent
                OperatingSystemError
                OperatingSystemComparisonError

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

                targetComponentName: str
                targetComponentType: str
                targetSystemId: int

                targetOperatingSystemRelease: str
                targetOperatingSystemVersion: str

                comparedId: int
                comparedClassUuid: str
                comparedClassName: str
                comparedClassId: int
                comparedClassCode: int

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

                event informations:
                    eventId: id of the event (int)
                    eventType: type of the event (str)
                    event: event (str)
                    subEvent: sub event (str)
                    eventDatetime: datetime of the event (datetime) (readonly)
                    strEventDatetime (str) (readonly)
                    eventDatetimeIsoFormat (str) (readonly)
                    eventCode: code of the event (int)
                    eventLevel: level of the event (int (0: default: 1: low, 2: medium, 3: high))
                    processed: allow to know if the event was processed (bool)

                target information:
                    targetId: id of the primary target operating system involved in the incompatible comparison (int)
                    targetClassUuid: uuid of the primary target operating system (str)
                    targetClassName: class name of the primary target operating system (str)
                    targetClassId: class id of the primary target operating system (int)
                    targetClassCode: class code of the primary target operating system (int)

                target system component information:
                    targetComponentName: componentName of the target operating system (str)
                    targetComponentType: componentType of the target operating system (str)
                    targetSystemId: systemId of the target operating system (int)

                target operating system information:
                    targetOperatingSystemRelease: operatingSystemRelease of the target operating system (str)
                    targetOperatingSystemVersion: operatingSystemVersion of the target operating system (str)

                compared information:
                    comparedId: id of the secondary compared operating system (int)
                    comparedClassUuid: uuid of the secondary compared operating system (str)
                    comparedClassName: class name of the secondary compared operating system (str)
                    comparedClassId: class id of the secondary compared operating system (int)
                    comparedClassCode: class code of the secondary compared operating system (int)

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
                    check_attribute_type_conformity: method used for check the conformity of an attribute (return: bool)
                    __init_from_dict__: method used for initialize the class from a dict (return: IncompatibleOperatingSystemComparison)
                    __init_from_json__: method used for initialize the class from json value (return: IncompatibleOperatingSystemComparison)
                    __init_from_bytes__: method used for initialize the class from bytes value (return: IncompatibleOperatingSystemComparison)

                check methods:
                    check_attributes_conformity: method used for check the conformity of all attributes of the class (return: bool)

                update methods:
                    update: used for update the class (return: bool)

                trans type methods:
                    to_dict: used for trans type the class in dict (return: dict)
                    from_dict: used for set the class from dict (return: bool)

                base methods:
                    __str__
    """

    def __init__(self, comparedId: int = 0, comparedClassUuid: str = "", comparedClassName: str = "", comparedClassId: int = 0, comparedClassCode: int = 0, targetOperatingSystemRelease: str = "", targetOperatingSystemVersion: str = "", targetComponentName: str = "", targetComponentType: str = "", targetSystemId: int = 0, targetId: int = 0, targetClassUuid: str = "", targetClassName: str = "", targetClassId: int = 0, targetClassCode: int = 0, eventId: int = 0, eventType: str = "operatingSystemComparisonError", event: str = "incompatible operating system comparison", subEvent: str = "", eventDatetime: datetime = None, eventCode: int = CODE_NOT_CONFORM, eventLevel: int = LEVEL_MEDIUM, processed: bool = False, id: int = 0, readOnly: bool = True, classType: str = "IncompatibleOperatingSystemComparison", description: str = BASIC_DESCRIPTION, extraData: dict = None, classId: int = 0, classLevel: int = 0, classCode: int = 0, className: str = "IncompatibleOperatingSystemComparison", isActive: bool = True, instanceVersion: int = 1, classDescription: str = BASIC_CLASS_DESCRIPTION, tags: list = None, sourceName: str = BASIC_SOURCE_NAME, timeToLive: int = 0, priority: int = 0):
        try:
            IncompatibleSystemComponentComparison.__init__(self,
                                                           comparedId=comparedId,
                                                           comparedClassUuid=comparedClassUuid,
                                                           comparedClassName=comparedClassName,
                                                           comparedClassId=comparedClassId,
                                                           comparedClassCode=comparedClassCode,
                                                           targetComponentName=targetComponentName,
                                                           targetComponentType=targetComponentType,
                                                           targetSystemId=targetSystemId,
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

            if self.check_attribute_type_conformity(targetOperatingSystemRelease, str):
                if self.check_attribute_type_conformity(targetOperatingSystemVersion, str):
                    self._targetOperatingSystemRelease = targetOperatingSystemRelease
                    self._targetOperatingSystemVersion = targetOperatingSystemVersion
                else:
                    raise TypeError("targetOperatingSystemVersion must be str")
            else:
                raise TypeError("targetOperatingSystemRelease must be str")

        except Exception as error:
            raise error

    ###static methods###
    @staticmethod
    def __init_from_dict__(data: dict):
        """
            method used for init the class from a dict

                return:
                    IncompatibleOperatingSystemComparison
        """
        self = False

        try:
            if IncompatibleOperatingSystemComparison.check_attribute_type_conformity(data, dict):
                try:
                    self = IncompatibleOperatingSystemComparison(
                        id=data["id"],
                        comparedId=data["comparedId"],
                        comparedClassUuid=data["comparedClassUuid"],
                        comparedClassName=data["comparedClassName"],
                        comparedClassId=data["comparedClassId"],
                        comparedClassCode=data["comparedClassCode"],
                        targetOperatingSystemRelease=data["targetOperatingSystemRelease"],
                        targetOperatingSystemVersion=data["targetOperatingSystemVersion"],
                        targetComponentName=data["targetComponentName"],
                        targetComponentType=data["targetComponentType"],
                        targetSystemId=data["targetSystemId"],
                        targetId=data["targetId"],
                        targetClassUuid=data["targetClassUuid"],
                        targetClassName=data["targetClassName"],
                        targetClassId=data["targetClassId"],
                        targetClassCode=data["targetClassCode"],
                        eventId=data["eventId"],
                        eventType=data["eventType"],
                        event=data["event"],
                        subEvent=data["subEvent"],
                        eventDatetime=datetime.fromisoformat(data["eventDatetimeIsoFormat"]),
                        eventCode=data["eventCode"],
                        eventLevel=data["eventLevel"],
                        processed=data["processed"],
                        readOnly=data["readOnly"],
                        classType=data["classType"],
                        description=data["description"],
                        extraData=data["extraData"],
                        classId=data["classId"],
                        classLevel=data["classLevel"],
                        classCode=data["classCode"],
                        className=data["className"],
                        isActive=data["isActive"],
                        instanceVersion=data["instanceVersion"],
                        classDescription=data["classDescription"],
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
                    IncompatibleOperatingSystemComparison
        """
        self = dictData = False

        try:
            dictData = json.loads(data)

            self = IncompatibleOperatingSystemComparison.__init_from_dict__(dictData)

        except Exception as error:
            raise error

        return self

    @staticmethod
    def __init_from_bytes__(data):
        """
            method used for init the class from a bytes value

                return:
                    IncompatibleOperatingSystemComparison
        """
        self = dictData = False

        try:
            if IncompatibleOperatingSystemComparison.check_attribute_type_conformity(data, bytes):
                self = IncompatibleOperatingSystemComparison.__init_from_json__(data.decode(BYTES_ENCODING))
            else:
                raise TypeError("data must be bytes")

        except Exception as error:
            raise error

        return self

    ###methods###
    """check methods"""
    def check_attributes_conformity(self):
        attributesAreConform = False

        if IncompatibleSystemComponentComparison.check_attributes_conformity(self):
            if self.check_targetOperatingSystemRelease_conformity() and self.check_targetOperatingSystemVersion_conformity():
                attributesAreConform = True

        return attributesAreConform

    """update methods"""
    def update(self, updateData: dict):
        success = False

        if self.readOnly == False:
            if self.check_attribute_type_conformity(updateData, dict):
                for key in updateData.keys():
                    if key == "targetOperatingSystemRelease":
                        self.targetOperatingSystemRelease = updateData[key]
                        success = True

                    elif key == "targetOperatingSystemVersion":
                        self.targetOperatingSystemVersion = updateData[key]
                        success = True

                    else:
                        pass

                if IncompatibleSystemComponentComparison.update(self, updateData):
                    success = True

        return success

    """trans type methods"""
    def to_dict(self, excludeChecksum: bool = False):
        superData = False
        data = {}

        if self.check_conformity():
            superData = IncompatibleSystemComponentComparison.to_dict(self, excludeChecksum)

            if self.check_attribute_type_conformity(superData, dict):
                data = {
                    'targetOperatingSystemRelease': self.targetOperatingSystemRelease,
                    'targetOperatingSystemVersion': self.targetOperatingSystemVersion
                }

                data.update(superData)

        return data

    def from_dict(self, data: dict):
        success = False

        if self.check_attribute_type_conformity(data, dict):
            if self.readOnly == False:
                backup = self.__dict__.copy()

                try:
                    self.targetOperatingSystemRelease = data['targetOperatingSystemRelease']
                    self.targetOperatingSystemVersion = data['targetOperatingSystemVersion']

                    if IncompatibleSystemComponentComparison.from_dict(self, data):
                        success = True

                except Exception as error:
                    success = False

                if not success:
                    self.__dict__.update(backup)

        return success

    """base methods"""
    def __str__(self):
        if self.check_conformity():
            return (f"{IncompatibleSystemComponentComparison.__str__(self)}\
                targetOperatingSystemRelease: {self.targetOperatingSystemRelease}\n\
                targetOperatingSystemVersion: {self.targetOperatingSystemVersion}\n")
        else:
            return NOT_CONFORM_TEXT
