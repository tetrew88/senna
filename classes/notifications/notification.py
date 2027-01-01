"""core imports"""
from globalValues import MAX_NOTIFICATION_TEXT_LENGTH
from globalValues import MAX_NOTIFICATION_TITLE_LENGTH
from globalValues import NOTIFICATION_LEVEL_INFORMATION
from globalValues import NOTIFICATION_LEVELS
from classes.mainClass import *

"""basic values"""
BASIC_DESCRIPTION = "instance of notification"
BASIC_CLASS_DESCRIPTION = "class which describes a message for the user: movement detected, low battery, music added..."

class Notification(MainClass):
    """
        class which describes a message for the user: movement detected, low battery, music added...

            it is only the message: NotificationManager sends it, keeps it, and knows who has read it
            its date is instantiationDatetime, and its timeToLive can erase it alone (example: 3600, useless after one hour)

            security:
                the text is never in the log, in an event or in an error: it can be private
                the title and the name of the sender are in them

            example:
                notification = Notification(notificationTitle="Pile faible", notificationText="Capteur du couloir", notificationLevel=NOTIFICATION_LEVEL_WARNING, readOnly=False)
                notificationManager.send_notification(notification)

            heritage:
                MainClass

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

                notificationTitle: str
                notificationText: str
                notificationLevel: str
                notificationSender: str
                notificationCount: int
                notificationReaders: list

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

                notification informations:
                    notificationTitle: short text of the message, a notification without title can not be sent (str)
                    notificationText: details of the message, several lines are accepted (str)
                    notificationLevel: importance of the message (str: information, good, warning, error)
                    notificationSender: name of the program or of the scenario which sends it, "" if it is unknown (str)
                    notificationCount: number of times that the same message was sent before its reading (int)
                    notificationReaders: names of the users who have read it (list(str))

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
                    check_name_conformity: method used for check if a value can be a title, or the name of a sender or of a reader (return: bool)
                    check_text_conformity: method used for check if a value can be the text of a notification (return: bool)
                    check_count_conformity: method used for check if a value can be a number of times (return: bool)
                    check_readers_conformity: method used for check if a value can be the list of the readers (return: bool)
                    get_hidden_attributes_names: method used for get the names of the attributes which are never written in an event (return: list(str))
                    __init_from_dict__: method used for initialize the class from a dict, written in MainClass (return: Notification)
                    __init_from_json__: method used for initialize the class from json value, written in MainClass (return: Notification)
                    __init_from_bytes__: method used for initialize the class from bytes value, written in MainClass (return: Notification)

                check methods:
                    check_notificationTitle_conformity: method used for check the conformity of the notificationTitle attribute (return: bool)
                    check_notificationText_conformity: method used for check the conformity of the notificationText attribute (return: bool)
                    check_notificationLevel_conformity: method used for check the conformity of the notificationLevel attribute (return: bool)
                    check_notificationSender_conformity: method used for check the conformity of the notificationSender attribute (return: bool)
                    check_notificationCount_conformity: method used for check the conformity of the notificationCount attribute (return: bool)
                    check_notificationReaders_conformity: method used for check the conformity of the notificationReaders attribute (return: bool)
                    check_attributes_conformity: method used for check the conformity of all attributes of the class (return: bool)

                reading methods:
                    is_read: method used for know if a user has read the notification (return: bool)
                    add_reader: method used for note that a user has read the notification (return: bool (False if the class is locked or if the name is not conform))
                    is_same: method used for know if another notification says the same thing (return: bool)

                update methods:
                    update: method used for update the class from a dict: the keys are the names of the attributes, the unknown keys are ignored (return: bool)

                trans type methods:
                    to_dict: method used for trans type the class in dict (return: dict ({} if the class is not conform))
                    from_dict: method used for set the class from dict, the class does not change if a data is bad (return: bool)

                base methods:
                    __str__: method used for get the text of the class (return: str (NOT_CONFORM_TEXT if the class is not conform))
    """

    def __init__(self, notificationTitle: str = "", notificationText: str = "", notificationLevel: str = NOTIFICATION_LEVEL_INFORMATION, notificationSender: str = "", notificationCount: int = 1, notificationReaders: list = None, id: int = 0, readOnly: bool = True, classType: str = "Notification", description: str = BASIC_DESCRIPTION, extraData: dict = None, classId: int = 0, classLevel: int = 0, classCode: int = 0, className: str = "Notification", isActive: bool = True, instanceVersion: int = 1, classDescription: str = BASIC_CLASS_DESCRIPTION, tags: list = None, sourceName: str = BASIC_SOURCE_NAME, timeToLive: int = 0, priority: int = 0):
        try:
            MainClass.__init__(self,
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

            # None: a list written in the parameters would be shared by all the instances
            if notificationReaders is None:
                notificationReaders = []

            if notificationTitle == "" or self.check_name_conformity(notificationTitle):
                if self.check_text_conformity(notificationText):
                    if notificationLevel in NOTIFICATION_LEVELS:
                        if notificationSender == "" or self.check_name_conformity(notificationSender):
                            if self.check_count_conformity(notificationCount):
                                if self.check_readers_conformity(notificationReaders):
                                    self._notificationTitle = notificationTitle
                                    self._notificationText = notificationText
                                    self._notificationLevel = notificationLevel
                                    self._notificationSender = notificationSender
                                    self._notificationCount = notificationCount
                                    self._notificationReaders = notificationReaders.copy()
                                else:
                                    raise TypeError("notificationReaders must be a list of different names")
                            else:
                                raise TypeError("notificationCount must be an int bigger than 0")
                        else:
                            raise TypeError("notificationSender must be a short text without invisible character")
                    else:
                        raise TypeError("notificationLevel must be one of NOTIFICATION_LEVELS")
                else:
                    raise TypeError("notificationText must be a text of 500 characters maximum")
            else:
                raise TypeError("notificationTitle must be a short text without invisible character")

        except Exception as error:
            raise error

    ###static methods###
    @staticmethod
    def check_name_conformity(name):
        """
            method used for check if a value can be a title, or the name of a sender or of a reader: a text of 1 to 100 visible characters
            (these texts are written in the logs: a line break would allow to write a false line)

                return:
                    bool
        """
        nameIsConform = False

        if MainClass.check_attribute_type_conformity(name, str):
            if 0 < len(name) <= MAX_NOTIFICATION_TITLE_LENGTH and name.isprintable() and name.strip() == name:
                nameIsConform = True

        return nameIsConform

    @staticmethod
    def check_text_conformity(text):
        """
            method used for check if a value can be the text of a notification: 500 characters maximum, the line breaks are accepted

                return:
                    bool
        """
        return MainClass.check_attribute_type_conformity(text, str) and len(text) <= MAX_NOTIFICATION_TEXT_LENGTH

    @staticmethod
    def check_count_conformity(count):
        """
            method used for check if a value can be a number of times: 1 or more
            (python accepts True as the number 1: it is refused here)

                return:
                    bool
        """
        countIsConform = False

        if MainClass.check_attribute_type_conformity(count, int) and MainClass.check_attribute_type_conformity(count, bool) == False:
            if count > 0:
                countIsConform = True

        return countIsConform

    @staticmethod
    def check_readers_conformity(readers):
        """
            method used for check if a value can be the list of the readers: names, all different

                return:
                    bool
        """
        readersAreConform = False

        if MainClass.check_attribute_type_conformity(readers, list):
            if all(Notification.check_name_conformity(reader) for reader in readers) and len(set(readers)) == len(readers):
                readersAreConform = True

        return readersAreConform

    @staticmethod
    def get_hidden_attributes_names():
        """
            method used for get the names of the attributes which are never written in an event: the text can be private
            (written again by a daughter or a mod which has another private information)

                return:
                    list(str)
        """
        return ["notificationText"]

    ###Properties###
    @property
    def notificationTitle(self):
        return self._notificationTitle

    @notificationTitle.setter
    def notificationTitle(self, value):
        if self.readOnly == False:
            if value == "" or self.check_name_conformity(value):
                self._notificationTitle = value
                self.update_update_informations()
            else:
                raise TypeError("notificationTitle must be a short text without invisible character")
        else:
            raise PermissionError("readOnly class")

    @property
    def notificationText(self):
        return self._notificationText

    @notificationText.setter
    def notificationText(self, value):
        if self.readOnly == False:
            if self.check_text_conformity(value):
                self._notificationText = value
                self.update_update_informations()
            else:
                raise TypeError("notificationText must be a text of 500 characters maximum")
        else:
            raise PermissionError("readOnly class")

    @property
    def notificationLevel(self):
        return self._notificationLevel

    @notificationLevel.setter
    def notificationLevel(self, value):
        if self.readOnly == False:
            if value in NOTIFICATION_LEVELS:
                self._notificationLevel = value
                self.update_update_informations()
            else:
                raise TypeError("notificationLevel must be one of NOTIFICATION_LEVELS")
        else:
            raise PermissionError("readOnly class")

    @property
    def notificationSender(self):
        return self._notificationSender

    @notificationSender.setter
    def notificationSender(self, value):
        if self.readOnly == False:
            if value == "" or self.check_name_conformity(value):
                self._notificationSender = value
                self.update_update_informations()
            else:
                raise TypeError("notificationSender must be a short text without invisible character")
        else:
            raise PermissionError("readOnly class")

    @property
    def notificationCount(self):
        return self._notificationCount

    @notificationCount.setter
    def notificationCount(self, value):
        if self.readOnly == False:
            if self.check_count_conformity(value):
                self._notificationCount = value
                self.update_update_informations()
            else:
                raise TypeError("notificationCount must be an int bigger than 0")
        else:
            raise PermissionError("readOnly class")

    @property
    def notificationReaders(self):
        # copy: only the setter and the methods of the class change the list
        return self._notificationReaders.copy()

    @notificationReaders.setter
    def notificationReaders(self, value):
        if self.readOnly == False:
            if self.check_readers_conformity(value):
                self._notificationReaders = value.copy()
                self.update_update_informations()
            else:
                raise TypeError("notificationReaders must be a list of different names")
        else:
            raise PermissionError("readOnly class")

    ###methods###
    """check methods"""
    def check_notificationTitle_conformity(self):
        """
            method used for check the notificationTitle attribute conformity

                return:
                    bool
        """
        notificationTitleIsConform = False

        if self.notificationTitle == "" or self.check_name_conformity(self.notificationTitle):
            notificationTitleIsConform = True

        return notificationTitleIsConform

    def check_notificationText_conformity(self):
        """
            method used for check the notificationText attribute conformity

                return:
                    bool
        """
        notificationTextIsConform = False

        if self.check_text_conformity(self.notificationText):
            notificationTextIsConform = True

        return notificationTextIsConform

    def check_notificationLevel_conformity(self):
        """
            method used for check the notificationLevel attribute conformity

                return:
                    bool
        """
        notificationLevelIsConform = False

        if self.notificationLevel in NOTIFICATION_LEVELS:
            notificationLevelIsConform = True

        return notificationLevelIsConform

    def check_notificationSender_conformity(self):
        """
            method used for check the notificationSender attribute conformity

                return:
                    bool
        """
        notificationSenderIsConform = False

        if self.notificationSender == "" or self.check_name_conformity(self.notificationSender):
            notificationSenderIsConform = True

        return notificationSenderIsConform

    def check_notificationCount_conformity(self):
        """
            method used for check the notificationCount attribute conformity

                return:
                    bool
        """
        notificationCountIsConform = False

        if self.check_count_conformity(self.notificationCount):
            notificationCountIsConform = True

        return notificationCountIsConform

    def check_notificationReaders_conformity(self):
        """
            method used for check the notificationReaders attribute conformity

                return:
                    bool
        """
        notificationReadersIsConform = False

        if self.check_readers_conformity(self._notificationReaders):
            notificationReadersIsConform = True

        return notificationReadersIsConform

    def check_attributes_conformity(self):
        """
            method used for check the conformity of all attributes of the class

                return:
                    bool
        """
        attributesAreConform = False

        if MainClass.check_attributes_conformity(self):
            if (self.check_notificationTitle_conformity()
                    and self.check_notificationText_conformity()
                    and self.check_notificationLevel_conformity()
                    and self.check_notificationSender_conformity()
                    and self.check_notificationCount_conformity()
                    and self.check_notificationReaders_conformity()):
                attributesAreConform = True

        return attributesAreConform

    """reading methods"""
    def is_read(self, readerName: str = ""):
        """
            method used for know if a user has read the notification
            (readerName: "" for know if at least one user has read it)

                return:
                    bool
        """
        if readerName == "":
            isRead = self.notificationReaders != []
        else:
            isRead = readerName in self.notificationReaders

        return isRead

    def add_reader(self, readerName: str):
        """
            method used for note that a user has read the notification
            (see read_notification of NotificationManager for save it)

                return:
                    bool (False if the class is locked or if the name is not conform)
        """
        success = False

        if self.readOnly == False and self.check_name_conformity(readerName):
            if self.is_read(readerName) == False:
                self.notificationReaders = self.notificationReaders + [readerName]

            success = True

        return success

    def is_same(self, notification):
        """
            method used for know if another notification says the same thing: same title, same text, same level and same sender

                return:
                    bool
        """
        isSame = False

        if self.check_attribute_type_conformity(notification, Notification):
            isSame = all(getattr(self, name) == getattr(notification, name) for name in ["notificationTitle", "notificationText", "notificationLevel", "notificationSender"])

        return isSame

    """update methods"""
    def update(self, updateData: dict):
        """
            method used for update the class from a dict: the keys are the names of the attributes, the unknown keys are ignored

                return:
                    bool
        """
        success = False

        if self.readOnly == False:
            if self.check_attribute_type_conformity(updateData, dict):
                for key in updateData.keys():
                    if key == "notificationTitle":
                        self.notificationTitle = updateData[key]
                        success = True

                    elif key == "notificationText":
                        self.notificationText = updateData[key]
                        success = True

                    elif key == "notificationLevel":
                        self.notificationLevel = updateData[key]
                        success = True

                    elif key == "notificationSender":
                        self.notificationSender = updateData[key]
                        success = True

                    elif key == "notificationCount":
                        self.notificationCount = updateData[key]
                        success = True

                    elif key == "notificationReaders":
                        self.notificationReaders = updateData[key]
                        success = True

                    else:
                        pass

                # the mother updates its own attributes
                if MainClass.update(self, updateData):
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
            superData = MainClass.to_dict(self, excludeChecksum)

            if self.check_attribute_type_conformity(superData, dict):
                data = {
                    'notificationTitle': self.notificationTitle,
                    'notificationText': self.notificationText,
                    'notificationLevel': self.notificationLevel,
                    'notificationSender': self.notificationSender,
                    'notificationCount': self.notificationCount,
                    'notificationReaders': self.notificationReaders
                }

                # add the attributes of the mother
                data.update(superData)

        return data

    def from_dict(self, data: dict):
        """
            method used for set the class from dict, the class does not change if a data is bad

                return:
                    bool
        """
        success = False

        if self.check_attribute_type_conformity(data, dict):
            if self.readOnly == False:
                # if a data is bad, the class takes back these values
                backup = self.__dict__.copy()

                try:
                    self.notificationTitle = data['notificationTitle']
                    self.notificationText = data['notificationText']
                    self.notificationLevel = data['notificationLevel']
                    self.notificationSender = data['notificationSender']
                    self.notificationCount = data['notificationCount']
                    self.notificationReaders = data['notificationReaders']

                    if MainClass.from_dict(self, data):
                        success = True

                except Exception as error:
                    success = False

                if not success:
                    self.__dict__.update(backup)

        return success

    """base methods"""
    def __str__(self):
        """
            method used for get the text of the class

                return:
                    str (NOT_CONFORM_TEXT if the class is not conform)
        """
        if self.check_conformity():
            return (f"{MainClass.__str__(self)}\
                notificationTitle: {self.notificationTitle}\n\
                notificationText: {self.notificationText}\n\
                notificationLevel: {self.notificationLevel}\n\
                notificationSender: {self.notificationSender}\n\
                notificationCount: {self.notificationCount}\n\
                notificationReaders: {self.notificationReaders}\n")
        else:
            return NOT_CONFORM_TEXT
