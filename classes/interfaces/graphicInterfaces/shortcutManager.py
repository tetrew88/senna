"""extra import"""
import os

"""core imports"""
from globalValues import MAX_SHORTCUTS
from globalValues import SHORTCUT_ALREADY_CHOSEN
from globalValues import SHORTCUT_BAD_ORDER
from globalValues import SHORTCUT_NOT_CONFORM
from globalValues import SHORTCUT_NOT_SAVED
from globalValues import SHORTCUT_TOO_MANY
from globalValues import SHORTCUTS_FILE_NAME
from globalValues import SHORTCUTS_LOG_FILE_NAME
from classes.interfaces.graphicInterfaces.shortcut import Shortcut
from classes.storages.encryptedElementStorage import EncryptedElementStorage
from classes.storages.elementManager import *

"""basic values"""
BASIC_DESCRIPTION = "instance of shortcut manager"
BASIC_CLASS_DESCRIPTION = "class which keeps the shortcuts of the task bar, chosen by each user"

class ShortcutManager(ElementManager):
    """
        class which keeps the shortcuts of the task bar, chosen by each user:

            example:
                manager = ShortcutManager.create_computer_manager(directory)
                manager.add_shortcut(Shortcut(shortcutTitle="Musique", shortcutKind="application", shortcutTarget="Musique", shortcutIcon="music", shortcutOwner="tetrew", readOnly=False))
                manager.get_shortcuts("tetrew")

            the storage is shared: an interface on the screen and another one in a browser show the same shortcuts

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
                    __init_from_dict__: method used for initialize the class from a dict, written in MainClass (return: ShortcutManager)
                    __init_from_json__: method used for initialize the class from json value, written in MainClass (return: ShortcutManager)
                    __init_from_bytes__: method used for initialize the class from bytes value, written in MainClass (return: ShortcutManager)
                    create_computer_manager: method used by the interfaces for share the shortcuts kept in a folder of this computer (return: ShortcutManager)
                    build_shortcut: method used for build again a shortcut from what was saved (return: Shortcut (None if the record is damaged))

                get methods:
                    get_shortcuts: method used for get the shortcuts of a user, in the order of its bar (return: list(Shortcut) ([] if they can not be read, see is_available))
                    get_shortcut: method used for get a shortcut (return: Shortcut (None if it is unknown))
                    find_shortcuts: method used for get the shortcuts of a user from the data of the storage, a damaged one is ignored (return: list(Shortcut))

                change methods:
                    add_shortcut: method used for add a shortcut at the end of the bar of its user (return: bool (False if it is not conform or locked, if the user already has it, if the bar is full or if it can not be saved))
                    remove_shortcut: method used for remove a shortcut from the bar of its user (return: bool (False if it is unknown or if the storage can not be written))
                    move_shortcuts: method used for change the order of the bar of a user (return: bool (False if the list is not conform or if the storage can not be written))

                storage methods:
                    put_shortcut: method used by add_shortcut for change the data of the storage, without another change at the same time (return: bool (False if nothing must be written: the reason is then in answer))
                    take_shortcut: method used by remove_shortcut for change the data of the storage (return: bool (False if another program has already removed it))
                    put_order: method used by move_shortcuts for change the data of the storage (return: bool (False if another program has changed the shortcuts at the same time))

                event methods:
                    get_event_classes: method used for get the classes of the events and of the errors created by the manager (return: dict ({operation: class}))
                    get_event_text: method used for get the text of an event written in the log, with the title of the shortcut (return: str)
                    emit_shortcut_event: method used for create an event about a shortcut and emit it: it is written in the log and given to on_event (return: bool (False if on_event failed))
    """

    def __init__(self, managerName: str = "", logFilePath: str = "", id: int = 0, readOnly: bool = True, classType: str = "ShortcutManager", description: str = BASIC_DESCRIPTION, extraData: dict = None, classId: int = 0, classLevel: int = 0, classCode: int = 0, className: str = "ShortcutManager", isActive: bool = True, instanceVersion: int = 1, classDescription: str = BASIC_CLASS_DESCRIPTION, tags: list = None, sourceName: str = BASIC_SOURCE_NAME, timeToLive: int = 0, priority: int = 0):
        try:
            # only the default values are different: the mother checks and keeps all the attributes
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
        except Exception as error:
            raise error

    ###static methods###
    @staticmethod
    def create_computer_manager(shortcutsDirectory: str):
        """
            method used by the interfaces for share the shortcuts kept in a folder of this computer
            (if they can not be read, nothing is changed: see is_available)

                return:
                    ShortcutManager
        """
        storage = EncryptedElementStorage(storageName="shortcuts", storagePath=os.path.join(shortcutsDirectory, SHORTCUTS_FILE_NAME))
        manager = ShortcutManager(managerName="shortcuts", logFilePath=os.path.join(shortcutsDirectory, SHORTCUTS_LOG_FILE_NAME), readOnly=False)
        storage.open()
        manager.open(storage)

        return manager

    @staticmethod
    def build_shortcut(record: dict):
        """
            method used for build again a shortcut from what was saved

                return:
                    Shortcut (None if the record is damaged)
        """
        shortcut = None

        try:
            shortcut = Shortcut.__init_from_dict__(record["shortcutData"])

            # another uuid: the record is mixed with another one
            if shortcut.uuid != record["uuid"]:
                shortcut = None
        except Exception as error:
            shortcut = None

        return shortcut

    ###methods###
    """get methods"""
    def get_shortcuts(self, ownerName: str):
        """
            method used for get the shortcuts of a user, in the order of its bar

                return:
                    list(Shortcut) ([] if they can not be read, see is_available)
        """
        shortcuts = []

        if self.managerIsOpen:
            records = self._elementStorage.read_elements()

            if records is not None:
                shortcuts = self.find_shortcuts(records, ownerName)

        return shortcuts

    def get_shortcut(self, shortcutUuid: str):
        """
            method used for get a shortcut

                return:
                    Shortcut (None if it is unknown)
        """
        foundShortcut = None

        if self.managerIsOpen:
            for record in self._elementStorage.read_elements() or []:
                if record["uuid"] == shortcutUuid:
                    foundShortcut = ShortcutManager.build_shortcut(record)

        return foundShortcut

    def find_shortcuts(self, records: list, ownerName: str):
        """
            method used for get the shortcuts of a user from the data of the storage, a damaged one is ignored

                return:
                    list(Shortcut)
        """
        shortcuts = [ShortcutManager.build_shortcut(record) for record in records]

        return sorted([shortcut for shortcut in shortcuts if shortcut is not None and shortcut.shortcutOwner == ownerName], key=lambda shortcut: shortcut.shortcutPosition)

    """change methods"""
    def add_shortcut(self, shortcut: Shortcut):
        """
            method used for add a shortcut at the end of the bar of its user

                return:
                    bool (False if it is not conform or locked, if the user already has it, if the bar is full or if it can not be saved)
        """
        success = False

        if self.readOnly == False:
            # filled by put_shortcut
            answer = {"reason": SHORTCUT_NOT_SAVED}

            if self.check_attribute_type_conformity(shortcut, Shortcut) == False or shortcut.check_conformity() == False:
                self.emit_shortcut_event("failedRegister", None, SHORTCUT_NOT_CONFORM)
            elif shortcut.readOnly or "" in (shortcut.shortcutTitle, shortcut.shortcutTarget, shortcut.shortcutOwner):
                self.emit_shortcut_event("failedRegister", shortcut, SHORTCUT_NOT_CONFORM)
            else:
                success = self.managerIsOpen and self._elementStorage.change_data(self.put_shortcut, shortcut, answer)

                if success:
                    self.emit_shortcut_event("registered", shortcut)
                elif answer["reason"] == SHORTCUT_ALREADY_CHOSEN:
                    self.emit_shortcut_event("alreadyExists", shortcut)
                else:
                    self.emit_shortcut_event("failedRegister", shortcut, answer["reason"])

        return success

    def remove_shortcut(self, shortcutUuid: str):
        """
            method used for remove a shortcut from the bar of its user

                return:
                    bool (False if it is unknown or if the storage can not be written)
        """
        success = False

        if self.readOnly == False:
            shortcut = self.get_shortcut(shortcutUuid)

            if shortcut is None:
                self.emit_shortcut_event("notFound")
            elif self._elementStorage.change_data(self.take_shortcut, shortcutUuid):
                success = True
                self.emit_shortcut_event("unregistered", shortcut)
            else:
                self.emit_shortcut_event("failedUnregister", shortcut, SHORTCUT_NOT_SAVED)

        return success

    def move_shortcuts(self, ownerName: str, shortcutsUuids: list):
        """
            method used for change the order of the bar of a user
            (shortcutsUuids: all its shortcuts, in their new order)

                return:
                    bool (False if the list is not conform or if the storage can not be written)
        """
        success = False

        if self.readOnly == False:
            oldPositions = {shortcut.uuid: shortcut.shortcutPosition for shortcut in self.get_shortcuts(ownerName)}

            if self.check_attribute_type_conformity(shortcutsUuids, list) and shortcutsUuids != [] and all(self.check_attribute_type_conformity(shortcutUuid, str) for shortcutUuid in shortcutsUuids) and sorted(shortcutsUuids) == sorted(oldPositions):
                if self._elementStorage.change_data(self.put_order, ownerName, shortcutsUuids):
                    success = True

                    for shortcut in self.get_shortcuts(ownerName):
                        if shortcut.shortcutPosition != oldPositions.get(shortcut.uuid):
                            self.emit_shortcut_event("moved", shortcut)
                else:
                    self.emit_shortcut_event("failedMove", None, SHORTCUT_NOT_SAVED)
            else:
                self.emit_shortcut_event("failedMove", None, SHORTCUT_BAD_ORDER)

        return success

    """storage methods"""
    def put_shortcut(self, data: dict, shortcut: Shortcut, answer: dict):
        """
            method used by add_shortcut for change the data of the storage, without another change at the same time

                return:
                    bool (False if nothing must be written: the reason is then in answer)
        """
        success = False
        shortcuts = self.find_shortcuts(data["elements"], shortcut.shortcutOwner)

        if any(savedShortcut.is_same(shortcut) for savedShortcut in shortcuts) or shortcut.uuid in [record["uuid"] for record in data["elements"]]:
            answer["reason"] = SHORTCUT_ALREADY_CHOSEN
        elif len(shortcuts) >= MAX_SHORTCUTS:
            answer["reason"] = SHORTCUT_TOO_MANY
        else:
            shortcut.shortcutPosition = max([savedShortcut.shortcutPosition for savedShortcut in shortcuts], default=-1) + 1
            data["elements"].append({"uuid": shortcut.uuid, "shortcutData": shortcut.to_dict()})
            success = True

        return success

    def take_shortcut(self, data: dict, shortcutUuid: str):
        """
            method used by remove_shortcut for change the data of the storage

                return:
                    bool (False if another program has already removed it)
        """
        shortcutsCount = len(data["elements"])
        data["elements"] = [record for record in data["elements"] if record["uuid"] != shortcutUuid]

        return len(data["elements"]) < shortcutsCount

    def put_order(self, data: dict, ownerName: str, shortcutsUuids: list):
        """
            method used by move_shortcuts for change the data of the storage

                return:
                    bool (False if another program has changed the shortcuts at the same time)
        """
        success = False
        shortcuts = {shortcut.uuid: shortcut for shortcut in self.find_shortcuts(data["elements"], ownerName)}

        if sorted(shortcuts) == sorted(shortcutsUuids):
            for record in data["elements"]:
                if record["uuid"] in shortcuts:
                    shortcut = shortcuts[record["uuid"]]
                    # a shortcut locked before its saving can still be moved
                    shortcut.unlock()
                    shortcut.shortcutPosition = shortcutsUuids.index(shortcut.uuid)
                    record["shortcutData"] = shortcut.to_dict()

            success = True

        return success

    """event methods"""
    def get_event_classes(self):
        """
            method used for get the classes of the events and of the errors created by the manager
            (imported here: these classes import Shortcut)

                return:
                    dict ({operation: class})
        """
        from classes.events.shortcutEvents.shortcutOperationEvents.shortcutMoved import ShortcutMoved
        from classes.events.shortcutEvents.shortcutStorageEvents.shortcutRegistered import ShortcutRegistered
        from classes.events.shortcutEvents.shortcutStorageEvents.shortcutUnregistered import ShortcutUnregistered
        from classes.events.errors.shortcutErrors.shortcutOperationErrors.failedMoveShortcut import FailedMoveShortcut
        from classes.events.errors.shortcutErrors.shortcutOperationErrors.shortcutAlreadyExists import ShortcutAlreadyExists
        from classes.events.errors.shortcutErrors.shortcutOperationErrors.shortcutNotFound import ShortcutNotFound
        from classes.events.errors.shortcutErrors.shortcutStorageErrors.failedRegisterShortcut import FailedRegisterShortcut
        from classes.events.errors.shortcutErrors.shortcutStorageErrors.failedUnregisterShortcut import FailedUnregisterShortcut

        return {
            **ElementManager.get_event_classes(self),
            "registered": ShortcutRegistered,
            "unregistered": ShortcutUnregistered,
            "moved": ShortcutMoved,
            "failedRegister": FailedRegisterShortcut,
            "failedUnregister": FailedUnregisterShortcut,
            "failedMove": FailedMoveShortcut,
            "alreadyExists": ShortcutAlreadyExists,
            "notFound": ShortcutNotFound
        }

    def get_event_text(self, event: Event):
        """
            method used for get the text of an event written in the log, with the title of the shortcut

                return:
                    str
        """
        text = ElementManager.get_event_text(self, event)
        title = getattr(event, "targetShortcutTitle", "")

        if title != "":
            text = f"{event.event}: {title}"

            if event.subEvent != "":
                text = f"{text} ({event.subEvent})"

        return text

    def emit_shortcut_event(self, operation: str, shortcut: Shortcut = None, subEvent: str = ""):
        """
            method used for create an event about a shortcut and emit it: it is written in the log and given to on_event
            (shortcut: None if it is unknown)

                return:
                    bool (False if on_event failed)
        """
        event = self.get_event_classes()[operation](subEvent=subEvent, sourceName=self.sourceName, readOnly=False)

        if shortcut is not None:
            event.set_target_from_instance(shortcut)

        return self.emit_event(event)
