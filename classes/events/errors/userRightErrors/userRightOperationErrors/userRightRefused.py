"""extra import"""

"""core imports"""
from classes.events.errors.userRightErrors.userRightOperationErrors.userRightOperationError import *

"""basic values"""
BASIC_DESCRIPTION = "instance of user right refused error"
BASIC_CLASS_DESCRIPTION = "class contained all basic information/functinality of a user right refused error"

class UserRightRefused(UserRightOperationError):
    """
        class contained all basic information/functionality of a user right refused error:
            heritage:
                MainClass
                Exception
                Event
                Error
                ClassEvent
                ClassError
                UserRightEvent
                UserRightError
                UserRightOperationEvent
                UserRightOperationError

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

                targetUserRightName: str
                targetUserRightText: str

                userRightAction: str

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
                    targetId: id of the target user right concerned by the operation (int)
                    targetClassUuid: uuid of the user right concerned by the operation (str)
                    targetClassName: class name of the user right concerned by the operation (str)
                    targetClassId: class id of the user right concerned by the operation (int)
                    targetClassCode: class code of the user right concerned by the operation (int)

                target user right information:
                    targetUserRightName: userRightName of the target user right (str)
                    targetUserRightText: userRightText of the target user right (str)

                user right information:
                    userRightAction: user right operation that failed (str: check)
                    refusedUserName: name of the user who does not have the right, "" if nobody is connected (str)
                    refusedUserCategory: category of this user, "" if nobody is connected (str)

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
                    __init_from_dict__: method used for initialize the class from a dict, written in MainClass (return: UserRightRefused)
                    __init_from_json__: method used for initialize the class from json value, written in MainClass (return: UserRightRefused)
                    __init_from_bytes__: method used for initialize the class from bytes value, written in MainClass (return: UserRightRefused)

                check methods:
                    check_refusedUserName_conformity: method used for check the conformity of the refusedUserName attribute (return: bool)
                    check_refusedUserCategory_conformity: method used for check the conformity of the refusedUserCategory attribute (return: bool)
                    check_attributes_conformity: method used for check the conformity of all attributes of the class (return: bool)

                update methods:
                    update: used for update the class from a dict, the unknown keys are ignored (return: bool)

                trans type methods:
                    to_dict: used for trans type the class in dict (return: dict ({} if the class is not conform))
                    from_dict: used for set the class from dict, the class does not change if a data is bad (return: bool)

                base methods:
                    __str__: text of the class (return: str (NOT_CONFORM_TEXT if the class is not conform))
    """

    def __init__(self, refusedUserName: str = "", refusedUserCategory: str = "", userRightAction: str = "check", targetUserRightName: str = "", targetUserRightText: str = "", targetId: int = 0, targetClassUuid: str = "", targetClassName: str = "", targetClassId: int = 0, targetClassCode: int = 0, eventId: int = 0, eventType: str = "userRightOperationError", event: str = "user right refused", subEvent: str = "", eventDatetime: datetime = None, eventCode: int = CODE_ACCESS_DENIED, eventLevel: int = LEVEL_MEDIUM, processed: bool = False, id: int = 0, readOnly: bool = True, classType: str = "UserRightRefused", description: str = BASIC_DESCRIPTION, extraData: dict = None, classId: int = 0, classLevel: int = 0, classCode: int = 0, className: str = "UserRightRefused", isActive: bool = True, instanceVersion: int = 1, classDescription: str = BASIC_CLASS_DESCRIPTION, tags: list = None, sourceName: str = BASIC_SOURCE_NAME, timeToLive: int = 0, priority: int = 0):
        try:
            UserRightOperationError.__init__(self,
                                        userRightAction=userRightAction,
                                        targetUserRightName=targetUserRightName,
                                        targetUserRightText=targetUserRightText,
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

            if self.check_attribute_type_conformity(refusedUserName, str):
                if self.check_attribute_type_conformity(refusedUserCategory, str):
                    self._refusedUserName = refusedUserName
                    self._refusedUserCategory = refusedUserCategory
                else:
                    raise TypeError("refusedUserCategory must be str")
            else:
                raise TypeError("refusedUserName must be str")

        except Exception as error:
            raise error

    ###Properties###
    @property
    def refusedUserName(self):
        return self._refusedUserName

    @refusedUserName.setter
    def refusedUserName(self, value):
        if self.readOnly == False:
            if self.check_attribute_type_conformity(value, str):
                self._refusedUserName = value
                self.update_update_informations()
            else:
                raise TypeError("refusedUserName must be str")
        else:
            raise PermissionError("readOnly class")

    @property
    def refusedUserCategory(self):
        return self._refusedUserCategory

    @refusedUserCategory.setter
    def refusedUserCategory(self, value):
        if self.readOnly == False:
            if self.check_attribute_type_conformity(value, str):
                self._refusedUserCategory = value
                self.update_update_informations()
            else:
                raise TypeError("refusedUserCategory must be str")
        else:
            raise PermissionError("readOnly class")

    ###methods###
    """check methods"""
    def check_refusedUserName_conformity(self):
        """
            method used for check the refusedUserName attribute conformity

                return:
                    bool
        """
        refusedUserNameIsConform = False

        if self.check_attribute_type_conformity(self.refusedUserName, str):
            refusedUserNameIsConform = True

        return refusedUserNameIsConform

    def check_refusedUserCategory_conformity(self):
        """
            method used for check the refusedUserCategory attribute conformity

                return:
                    bool
        """
        refusedUserCategoryIsConform = False

        if self.check_attribute_type_conformity(self.refusedUserCategory, str):
            refusedUserCategoryIsConform = True

        return refusedUserCategoryIsConform

    def check_attributes_conformity(self):
        attributesAreConform = False

        if UserRightOperationError.check_attributes_conformity(self):
            if self.check_refusedUserName_conformity() and self.check_refusedUserCategory_conformity():
                attributesAreConform = True

        return attributesAreConform

    """update methods"""
    def update(self, updateData: dict):
        success = False

        if self.readOnly == False:
            if self.check_attribute_type_conformity(updateData, dict):
                for key in updateData.keys():
                    if key == "refusedUserName":
                        self.refusedUserName = updateData[key]
                        success = True

                    elif key == "refusedUserCategory":
                        self.refusedUserCategory = updateData[key]
                        success = True

                    else:
                        pass

                # the mother updates its own attributes
                if UserRightOperationError.update(self, updateData):
                    success = True

        return success

    """trans type methods"""
    def to_dict(self, excludeChecksum: bool = False):
        superData = False
        data = {}

        if self.check_conformity():
            superData = UserRightOperationError.to_dict(self, excludeChecksum)

            if self.check_attribute_type_conformity(superData, dict):
                data = {
                    'refusedUserName': self.refusedUserName,
                    'refusedUserCategory': self.refusedUserCategory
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
                    self.refusedUserName = data['refusedUserName']
                    self.refusedUserCategory = data['refusedUserCategory']

                    if UserRightOperationError.from_dict(self, data):
                        success = True

                except Exception as error:
                    success = False

                if not success:
                    self.__dict__.update(backup)

        return success

    """base methods"""
    def __str__(self):
        if self.check_conformity():
            return (f"{UserRightOperationError.__str__(self)}\
                refusedUserName: {self.refusedUserName}\n\
                refusedUserCategory: {self.refusedUserCategory}\n")
        else:
            return NOT_CONFORM_TEXT
