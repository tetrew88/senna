"""core imports"""
from globalValues import NOTIFICATION_LEVEL_INFORMATION
from classes.notifications.notification import Notification
from classes.tools.tool import *

"""basic values"""
BASIC_DESCRIPTION = "instance of notification tool"
BASIC_CLASS_DESCRIPTION = "class contained all basic information/functinality of a notification tool"

class NotificationTool(Tool):
    """
        class contained all basic information/functinality of a notification tool

            (it creates, saves and loads the notifications: it keeps nothing and sends nothing, see NotificationManager)

            example:
                notification = NotificationTool.create_notification("Pile faible", "Capteur du couloir", NOTIFICATION_LEVEL_WARNING)
                record = NotificationTool.get_notification_record(notification)      # dict to save, or to send
                notification = NotificationTool.build_notification(record)           # the same notification

            heritage:
                MainClass
                Tool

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
                    toolType: category/type of the tool (str)
                    toolName: name of the tool (str)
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
                    create_notification: method used for create a notification (return: Notification (None if a value is not conform))
                    get_class: method used for get a class from its name: Notification, or one of its daughters (return: class (None if the name is unknown))
                    get_notification_record: method used for get the dict to save for a notification: its data and the names of its classes (return: dict ({} if it is not conform))
                    build_notification: method used for build again a notification from its record, with the first of its classes which is known (return: Notification (None if the record is damaged))
                    sort_notifications: method used for sort notifications, the newest first (return: list(Notification))
                    __init_from_dict__: method used for initialize the class from a dict, written in MainClass (return: NotificationTool)
                    __init_from_json__: method used for initialize the class from json value, written in MainClass (return: NotificationTool)
                    __init_from_bytes__: method used for initialize the class from bytes value, written in MainClass (return: NotificationTool)
    """

    def __init__(self, toolId: int = 1, toolType: str = "notificationTool", toolName: str = "NotificationTool", toolVersion: str = "1.0.0", toolConfig: dict = None, id: int = 0, readOnly: bool = True, classType: str = "NotificationTool", description: str = BASIC_DESCRIPTION, extraData: dict = None, classId: int = 0, classLevel: int = 0, classCode: int = 0, className: str = "NotificationTool", isActive: bool = True, instanceVersion: int = 1, classDescription: str = BASIC_CLASS_DESCRIPTION, tags: list = None, sourceName: str = BASIC_SOURCE_NAME, timeToLive: int = 0, priority: int = 0):
        try:
            Tool.__init__(self,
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
    """creation methods"""
    @staticmethod
    def create_notification(title: str, text: str = "", level: str = NOTIFICATION_LEVEL_INFORMATION, senderName: str = "", timeToLive: int = 0):
        """
            method used for create a notification
            (timeToLive: duration in seconds after which it is useless, 0 for keep it)

                return:
                    Notification (None if a value is not conform)
        """
        notification = None

        try:
            notification = Notification(notificationTitle=title, notificationText=text, notificationLevel=level, notificationSender=senderName, timeToLive=timeToLive, readOnly=False)
        except Exception as error:
            notification = None

        return notification

    """class methods"""
    @staticmethod
    def get_class(className: str):
        """
            method used for get a class from its name: Notification, or one of its daughters
            (a daughter written by a mod is found as soon as the mod is loaded)

                return:
                    class (None if the name is unknown)
        """
        foundClass = None
        classesToSearch = [Notification]

        while classesToSearch != [] and foundClass is None:
            currentClass = classesToSearch.pop(0)

            if currentClass.__name__ == className:
                foundClass = currentClass
            else:
                # __subclasses__: gives the direct daughters of a class, their own daughters are searched after
                classesToSearch = classesToSearch + currentClass.__subclasses__()

        return foundClass

    """record methods"""
    @staticmethod
    def get_notification_record(notification: Notification, lastRecord: dict = None):
        """
            method used for get the dict to save for a notification: its data and the names of its classes
                - lastRecord: record from which it was built. If its class was unknown (mod of another program), its name and its own informations are kept
                - the text can be private: the record must be saved in an encrypted file

                return:
                    dict ({} if it is not conform)
        """
        record = {}

        try:
            notificationData = notification.to_dict()
            # __mro__: the class, then its mother, then the mother of its mother...
            classesNames = [currentClass.__name__ for currentClass in type(notification).__mro__ if issubclass(currentClass, Notification)]

            if classesNames != [] and notificationData != {}:
                # class of a mod loaded with one of its mothers: nothing of the mod is lost
                if lastRecord is not None and classesNames[0] in lastRecord["notificationClassesNames"][1:]:
                    classesNames = lastRecord["notificationClassesNames"].copy()
                    notificationData = {**lastRecord["notificationData"], **notificationData}

                record = {
                    "uuid": notification.uuid,
                    "notificationClassesNames": classesNames,
                    "notificationData": notificationData
                }
        except Exception as error:
            # damaged lastRecord, or error in the to_dict of a mod
            record = {}

        return record

    @staticmethod
    def build_notification(record: dict):
        """
            method used for build again a notification from its record, with the first of its classes which is known
            (the class of a mod of another program is replaced by its mother: its title and its text are shown)

                return:
                    Notification (None if the record is damaged)
        """
        notification = None

        try:
            # copy: the record of the caller does not change
            notificationData = {**record["notificationData"]}

            for className in record["notificationClassesNames"]:
                foundClass = NotificationTool.get_class(className)

                if foundClass is not None and notification is None:
                    try:
                        notification = foundClass.__init_from_dict__(notificationData)
                    except Exception as error:
                        notification = None

            # another uuid: the record is mixed with another one
            if notification is not None and notification.uuid != record["uuid"]:
                notification = None
        except Exception as error:
            notification = None

        return notification

    """sort methods"""
    @staticmethod
    def sort_notifications(notifications: list):
        """
            method used for sort notifications, the newest first, for show them (the other values are ignored)

                return:
                    list(Notification)
        """
        conformNotifications = []

        if NotificationTool.check_attribute_type_conformity(notifications, list):
            conformNotifications = [notification for notification in notifications if NotificationTool.check_attribute_type_conformity(notification, Notification)]

        return sorted(conformNotifications, key=lambda notification: notification.instantiationDatetime, reverse=True)
