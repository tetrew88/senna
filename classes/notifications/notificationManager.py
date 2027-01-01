"""extra import"""
import os

"""core imports"""
from globalValues import MAX_NOTIFICATIONS
from globalValues import NOTIFICATION_LEVEL_INFORMATION
from globalValues import NOTIFICATIONS_FILE_NAME
from globalValues import NOTIFICATIONS_LOG_FILE_NAME
from classes.notifications.notification import Notification
from classes.storages.elementManager import *
from classes.storages.elementStorage import ElementStorage
from classes.storages.encryptedElementStorage import EncryptedElementStorage
from classes.tools.notificationTools.notificationTool import NotificationTool

"""basic values"""
BASIC_DESCRIPTION = "instance of notification manager"
BASIC_CLASS_DESCRIPTION = "class which sends, keeps and gives the notifications shown to the users"

class NotificationManager(ElementManager):
    """
        class which sends, keeps and gives the notifications shown to the users

            the storage is the meeting point of the programs of the computer: an application or a scenario sends a notification,
            the home page reads it in the same storage, on the screen and in the browsers. Each one has its own manager

            the same message sent again before its reading does not take another place: its count increases and its date changes
            only the MAX_NOTIFICATIONS newest ones are kept, and those whose timeToLive is exceeded disappear

            each user has its own unread notifications, but a removed notification disappears for everybody

            example:
                manager = NotificationManager.create_computer_manager(notificationsDirectory)

                manager.notify("Pile faible", "Capteur du couloir", NOTIFICATION_LEVEL_WARNING, "domotique")
                manager.get_unread_notifications("tetrew")       -> [the notification]
                manager.read_notifications("tetrew")             -> 1: everything is read

                scenarioManager.add_program_manager(NOTIFICATION_MANAGER, manager)       # the scenarios can send notifications

            security:
                the text of a notification is never in the log, in an event or in an error
                it is in the storage: it must be encrypted

            heritage:
                MainClass
                ElementManager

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

                managerName: str
                logFilePath: str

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

                manager informations:
                    managerName: name of the manager, written in its log (str)
                    logFilePath: path of the log where the events are written, "" for write nothing (str)
                    managerIsOpen: allow to know if the manager received its storage, see open (bool) (readonly)

                notifications informations:
                    notificationsCount: number of notifications kept (int) (readonly)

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
                    create_computer_manager: method used by the programs for share the notifications kept in a folder of this computer (return: NotificationManager)
                    __init_from_dict__: method used for initialize the class from a dict, written in MainClass (return: NotificationManager)
                    __init_from_json__: method used for initialize the class from json value, written in MainClass (return: NotificationManager)
                    __init_from_bytes__: method used for initialize the class from bytes value, written in MainClass (return: NotificationManager)

                get methods:
                    get_notifications: method used for get the notifications, the newest first (return: list(Notification))
                    get_notification: method used for get a notification (return: Notification (None if it is unknown))
                    get_unread_notifications: method used for get the notifications that a user has not read, the newest first (return: list(Notification))

                sending methods:
                    notify: method used for create a notification and send it (return: bool (False if a value is not conform or if it can not be saved))
                    send_notification: method used for send a notification (return: bool (False if it is locked or not conform, if it was already sent, or if it can not be saved))

                reading methods:
                    read_notification: method used for note that a user has read a notification (return: bool (False if it is unknown, if the name is not conform, or if it can not be saved))
                    read_notifications: method used for note that a user has read all the notifications (return: int (number of notifications which were unread))

                removing methods:
                    remove_notification: method used for remove a notification for everybody (return: bool (False if it is unknown or if the storage can not be written))
                    remove_notifications: method used for remove all the notifications for everybody (return: int (number of removed notifications))

                storage methods:
                    put_notification: method used by send_notification for change the data of the storage (return: bool)
                    note_reader: method used by the reading methods for change the data of the storage (return: bool)
                    take_notifications: method used by the removing methods for change the data of the storage (return: bool)
                    save_reader: method used by the reading methods for save the name of a reader, with only one writing (return: bool)
                    erase_notifications: method used by the removing methods for erase notifications with only one writing (return: bool)

                event methods:
                    get_event_classes: method used for get the classes of the events and of the errors created by the manager (return: dict ({operation: class}))
                    get_event_text: method used for get the text of an event written in the log, with the title of the notification (return: str)
                    emit_notification_event: method used for create an event about a notification and emit it (return: bool (False if on_event failed))

                base methods:
                    __str__: method used for get the text of the class (return: str (NOT_CONFORM_TEXT if the class is not conform))
    """

    def __init__(self, managerName: str = "", logFilePath: str = "", id: int = 0, readOnly: bool = True, classType: str = "NotificationManager", description: str = BASIC_DESCRIPTION, extraData: dict = None, classId: int = 0, classLevel: int = 0, classCode: int = 0, className: str = "NotificationManager", isActive: bool = True, instanceVersion: int = 1, classDescription: str = BASIC_CLASS_DESCRIPTION, tags: list = None, sourceName: str = BASIC_SOURCE_NAME, timeToLive: int = 0, priority: int = 0):
        try:
            ElementManager.__init__(self,
                                    managerName=managerName,
                                    logFilePath=logFilePath,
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

            # last reading of the storage: (version of its data, notifications). Never saved
            self._lastReading = (None, [])

        except Exception as error:
            raise error

    ###static methods###
    @staticmethod
    def create_computer_manager(notificationsDirectory: str):
        """
            method used by the programs (home page, applications, scenarios...) for share the notifications kept in a folder of this computer
            (if they can not be read, nothing is sent: see is_available)

                return:
                    NotificationManager
        """
        storage = EncryptedElementStorage(storageName="notifications", storagePath=os.path.join(notificationsDirectory, NOTIFICATIONS_FILE_NAME))
        manager = NotificationManager(managerName="notifications", logFilePath=os.path.join(notificationsDirectory, NOTIFICATIONS_LOG_FILE_NAME), readOnly=False)
        storage.open()
        manager.open(storage)

        return manager

    ###Properties###
    @property
    def notificationsCount(self):
        return len(self.get_notifications())

    @notificationsCount.setter
    def notificationsCount(self, value):
        raise PermissionError("readOnly attribute")

    ###methods###
    """get methods"""
    def get_notifications(self):
        """
            method used for get the notifications, the newest first, with the ones sent by the other programs
            (the storage is only read again if it changed: it can be called every second)

                return:
                    list(Notification) ([] if they can not be read, see is_available)
        """
        notifications = []

        if self.managerIsOpen:
            # before the reading: if another program writes at the same time, the next call reads again
            version = self._elementStorage.get_data_version()
            lastVersion, notifications = self._lastReading

            if version is None or version != lastVersion:
                records = self._elementStorage.read_elements()

                if records is None:
                    notifications = []
                else:
                    notifications = NotificationTool.sort_notifications([NotificationTool.build_notification(record) for record in records])
                    self._lastReading = (version, notifications)

        return [notification for notification in notifications if notification.isExpired == False]

    def get_notification(self, notificationUuid: str):
        """
            method used for get a notification

                return:
                    Notification (None if it is unknown)
        """
        foundNotification = None

        for notification in self.get_notifications():
            if notification.uuid == notificationUuid:
                foundNotification = notification

        return foundNotification

    def get_unread_notifications(self, readerName: str):
        """
            method used for get the notifications that a user has not read, the newest first

                return:
                    list(Notification)
        """
        return [notification for notification in self.get_notifications() if notification.is_read(readerName) == False]

    """sending methods"""
    def notify(self, title: str, text: str = "", level: str = NOTIFICATION_LEVEL_INFORMATION, senderName: str = "", timeToLive: int = 0):
        """
            method used for create a notification and send it

                example:
                    manager.notify("Mouvement détecté", "Dans le couloir", NOTIFICATION_LEVEL_WARNING, "domotique")

                return:
                    bool (False if a value is not conform or if it can not be saved)
        """
        return self.send_notification(NotificationTool.create_notification(title, text, level, senderName, timeToLive))

    def send_notification(self, notification: Notification):
        """
            method used for send a notification: all the home pages of the computer show it

                return:
                    bool (False if it is locked or not conform, if it was already sent, or if it can not be saved)
        """
        success = False

        if self.readOnly == False:
            if self.check_attribute_type_conformity(notification, Notification) == False or notification.check_conformity() == False:
                self.emit_notification_event("failedSend", None, "notification not conform")
            elif notification.notificationTitle == "":
                self.emit_notification_event("failedSend", notification, "no title")
            elif notification.readOnly:
                self.emit_notification_event("failedSend", notification, "notification locked")
            elif self.managerIsOpen == False:
                self.emit_notification_event("failedSend", notification, "storage not ready")
            else:
                count = notification.notificationCount
                # filled by put_notification
                answer = {"isKnown": False}
                success = self._elementStorage.change_data(self.put_notification, notification, answer)

                if success:
                    if notification.notificationCount > count:
                        self.emit_notification_event("repeated", notification)
                    else:
                        self.emit_notification_event("sent", notification)
                else:
                    # nothing is written: it takes back its own count
                    notification.notificationCount = count

                    if answer["isKnown"]:
                        self.emit_notification_event("alreadyExists", notification)
                    else:
                        self.emit_notification_event("failedSend", notification, "notification not saved")

        return success

    """reading methods"""
    def read_notification(self, notificationUuid: str, readerName: str):
        """
            method used for note that a user has read a notification

                return:
                    bool (False if it is unknown, if the name is not conform, or if it can not be saved)
        """
        success = False

        if self.readOnly == False:
            notification = self.get_notification(notificationUuid)

            if notification is None:
                self.emit_notification_event("notFound")
            elif notification.is_read(readerName) and readerName != "":
                success = True
            else:
                success = self.save_reader([notification], readerName)

        return success

    def read_notifications(self, readerName: str):
        """
            method used for note that a user has read all the notifications

                return:
                    int (number of notifications which were unread, 0 if they can not be saved)
        """
        readCount = 0

        if self.readOnly == False:
            notifications = self.get_unread_notifications(readerName)

            if notifications != [] and self.save_reader(notifications, readerName):
                readCount = len(notifications)

        return readCount

    def save_reader(self, notifications: list, readerName: str):
        """
            method used by the reading methods for save the name of a reader, with only one writing

                return:
                    bool
        """
        success = False

        if Notification.check_name_conformity(readerName) == False:
            self.emit_notification_event("failedRead", None, "name not conform")
        else:
            success = self._elementStorage.change_data(self.note_reader, [notification.uuid for notification in notifications], readerName)

            for notification in notifications:
                if success:
                    self.emit_notification_event("read", notification, notificationReader=readerName)
                else:
                    self.emit_notification_event("failedRead", notification, "notification not saved")

        return success

    """removing methods"""
    def remove_notification(self, notificationUuid: str):
        """
            method used for remove a notification for everybody

                return:
                    bool (False if it is unknown or if the storage can not be written)
        """
        success = False

        if self.readOnly == False:
            notification = self.get_notification(notificationUuid)

            if notification is None:
                self.emit_notification_event("notFound")
            else:
                success = self.erase_notifications([notification])

        return success

    def remove_notifications(self):
        """
            method used for remove all the notifications for everybody
            (one which is sent during the removal stays: nobody has seen it)

                return:
                    int (number of removed notifications, 0 if the storage can not be written)
        """
        removedCount = 0

        if self.readOnly == False:
            notifications = self.get_notifications()

            if notifications != [] and self.erase_notifications(notifications):
                removedCount = len(notifications)

        return removedCount

    def erase_notifications(self, notifications: list):
        """
            method used by the removing methods for erase notifications with only one writing

                return:
                    bool
        """
        success = self._elementStorage.change_data(self.take_notifications, [notification.uuid for notification in notifications])

        for notification in notifications:
            if success:
                self.emit_notification_event("unregistered", notification)
            else:
                self.emit_notification_event("failedUnregister", notification, "storage not written")

        return success

    """storage methods"""
    def put_notification(self, data: dict, notification: Notification, answer: dict):
        """
            method used by send_notification for change the data of the storage, without another change at the same time
            (the same unread message leaves its place to the new one, which takes its count)

                return:
                    bool (False if nothing must be written)
        """
        success = False
        keptRecords = []

        for record in data["elements"]:
            savedNotification = NotificationTool.build_notification(record)

            if record["uuid"] == notification.uuid:
                answer["isKnown"] = True
            elif savedNotification is not None and savedNotification.isExpired == False:
                if savedNotification.is_read() == False and savedNotification.is_same(notification):
                    notification.notificationCount = notification.notificationCount + savedNotification.notificationCount
                else:
                    keptRecords.append(record)

        if answer["isKnown"] == False:
            newRecord = NotificationTool.get_notification_record(notification)

            if newRecord != {}:
                # the oldest ones are at the beginning
                data["elements"] = (keptRecords + [newRecord])[-MAX_NOTIFICATIONS:]
                success = True

        return success

    def note_reader(self, data: dict, notificationsUuids: list, readerName: str):
        """
            method used by save_reader for change the data of the storage, without another change at the same time

                return:
                    bool (False if nothing must be written: another program has removed them)
        """
        success = False

        for index, record in enumerate(data["elements"]):
            if record["uuid"] in notificationsUuids:
                notification = NotificationTool.build_notification(record)

                if notification is not None:
                    # a notification locked before its sending can still be read
                    notification.unlock()

                    if notification.add_reader(readerName):
                        newRecord = NotificationTool.get_notification_record(notification, record)

                        if newRecord != {}:
                            data["elements"][index] = newRecord
                            success = True

        return success

    def take_notifications(self, data: dict, notificationsUuids: list):
        """
            method used by erase_notifications for change the data of the storage, without another change at the same time

                return:
                    bool (False if nothing must be written: another program has already removed them)
        """
        notificationsCount = len(data["elements"])
        data["elements"] = [record for record in data["elements"] if record["uuid"] not in notificationsUuids]

        return len(data["elements"]) < notificationsCount

    """event methods"""
    def get_event_classes(self):
        """
            method used for get the classes of the events and of the errors created by the manager
            (imported here: these classes import Notification)

                return:
                    dict ({operation: class})
        """
        from classes.events.notificationEvents.notificationOperationEvents.notificationRead import NotificationRead
        from classes.events.notificationEvents.notificationOperationEvents.notificationRepeated import NotificationRepeated
        from classes.events.notificationEvents.notificationOperationEvents.notificationSent import NotificationSent
        from classes.events.notificationEvents.notificationStorageEvents.notificationUnregistered import NotificationUnregistered
        from classes.events.errors.notificationErrors.notificationOperationErrors.failedReadNotification import FailedReadNotification
        from classes.events.errors.notificationErrors.notificationOperationErrors.failedSendNotification import FailedSendNotification
        from classes.events.errors.notificationErrors.notificationOperationErrors.notificationAlreadyExists import NotificationAlreadyExists
        from classes.events.errors.notificationErrors.notificationOperationErrors.notificationNotFound import NotificationNotFound
        from classes.events.errors.notificationErrors.notificationStorageErrors.failedUnregisterNotification import FailedUnregisterNotification

        return {
            **ElementManager.get_event_classes(self),
            "sent": NotificationSent,
            "repeated": NotificationRepeated,
            "read": NotificationRead,
            "unregistered": NotificationUnregistered,
            "failedSend": FailedSendNotification,
            "failedRead": FailedReadNotification,
            "failedUnregister": FailedUnregisterNotification,
            "alreadyExists": NotificationAlreadyExists,
            "notFound": NotificationNotFound
        }

    def get_event_text(self, event: Event):
        """
            method used for get the text of an event written in the log, with the title of the notification
            (never its text: it can be private)

                return:
                    str
        """
        text = ElementManager.get_event_text(self, event)
        title = getattr(event, "targetNotificationTitle", "")

        if title != "":
            text = f"{event.event}: {title}"

            if event.subEvent != "":
                text = f"{text} ({event.subEvent})"

        return text

    def emit_notification_event(self, operation: str, notification: Notification = None, subEvent: str = "", **values):
        """
            method used for create an event about a notification and emit it: it is written in the log and given to on_event
                - notification: None if it is unknown
                - values: attributes which only exist in this event, for example notificationReader

                return:
                    bool (False if on_event failed)
        """
        event = self.get_event_classes()[operation](subEvent=subEvent, sourceName=self.sourceName, readOnly=False, **values)

        if notification is not None:
            event.set_target_from_instance(notification)

        return self.emit_event(event)

    """base methods"""
    def __str__(self):
        """
            method used for get the text of the class

                return:
                    str (NOT_CONFORM_TEXT if the class is not conform)
        """
        if self.check_conformity():
            return (f"{ElementManager.__str__(self)}\
                notificationsCount: {self.notificationsCount}\n")
        else:
            return NOT_CONFORM_TEXT
