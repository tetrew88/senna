"""extra import"""
import os

"""core imports"""
from globalValues import CHILD_MODE_NO_LIMIT
from globalValues import CHILD_MODES_FILE_NAME
from globalValues import CHILD_MODES_LOG_FILE_NAME
from globalValues import MAX_CHILD_MODES
from classes.childModes.childMode import ChildMode
from classes.storages.sharedElementManager import *

"""basic values"""
BASIC_DESCRIPTION = "instance of child mode manager"
BASIC_CLASS_DESCRIPTION = "class which keeps the child mode of each account, and counts the time in front of the screen"

class ChildModeManager(SharedElementManager):
    """
        class which keeps the child mode of each account, and counts the time in front of the screen:

            the methods do not check who calls them: the program checks the right of the adult before

            example:
                manager = ChildModeManager.create_computer_manager(childModesDirectory)

                manager.set_child_mode("lea", {"childModeDailyTime": 60, "childModeWeekendTime": 120, "childModeEndHour": "20:00"})
                manager.count_time("lea", 30)                  # called regularly when lea uses the screen
                manager.get_refusal_reason("lea")              # "" if the screen is allowed
                manager.give_time("lea", 15)                   # a quarter of an hour in addition, from now

            heritage:
                MainClass
                ElementManager
                SharedElementManager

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
                    __init_from_dict__: method used for initialize the class from a dict, written in MainClass (return: ChildModeManager)
                    __init_from_json__: method used for initialize the class from json value, written in MainClass (return: ChildModeManager)
                    __init_from_bytes__: method used for initialize the class from bytes value, written in MainClass (return: ChildModeManager)
                    create_computer_manager: method used by the programs for share the child modes kept in a folder of this computer (return: ChildModeManager)

                methods of the mother:
                    get_element_class: method used for get the class of the elements kept by the manager (its daughters are accepted with it) (return: class)
                    get_max_elements_count: method used for get the maximum number of children (return: int)
                    check_element_before_adding: method used for check if a child mode is complete enough to be kept: the name of the account is needed (return: bool)

                get methods:
                    get_child_modes: method used for get the child modes of all the accounts (return: list(ChildMode))
                    get_child_mode: method used for get the child mode of an account, also if it is disabled (return: ChildMode (None if nothing was chosen for this account))
                    get_refusal_reason: method used for know if the screen is refused now to an account, and why (return: str ("" if it is allowed, see get_refusal_reason of ChildMode))
                    get_remaining_time: method used for get the time left of an account (return: float (in seconds, CHILD_MODE_NO_LIMIT without limit))

                choice methods:
                    set_child_mode: method used for choose the limits of an account: the keys are names of attributes of ChildMode, the other ones do not change (return: bool (False if a value is not conform or if it can not be saved))
                    remove_child_mode: method used for remove all the limits of an account, for example when it is deleted (return: bool (False if nothing was chosen for this account))

                time methods:
                    count_time: method called regularly when a child uses the screen: an event is sent when the time is finished (return: bool (False if there is nothing to count or if it can not be saved))
                    write_used_time: method used by count_time for change the child mode (return: bool)
                    give_time: method used by an adult for give a time in addition, from now (return: bool (False if the account has no limit, if the time is not conform, or if it can not be saved))
                    write_given_time: method used by give_time for change the child mode (return: bool)

                event methods:
                    get_event_classes: method used for get the classes of the events and of the errors created by the manager (return: dict ({operation: class}))
                    get_event_text: method used for get the text of an event written in the log, with the name of the account (return: str)
    """

    def __init__(self, managerName: str = "", logFilePath: str = "", id: int = 0, readOnly: bool = True, classType: str = "ChildModeManager", description: str = BASIC_DESCRIPTION, extraData: dict = None, classId: int = 0, classLevel: int = 0, classCode: int = 0, className: str = "ChildModeManager", isActive: bool = True, instanceVersion: int = 1, classDescription: str = BASIC_CLASS_DESCRIPTION, tags: list = None, sourceName: str = BASIC_SOURCE_NAME, timeToLive: int = 0, priority: int = 0):
        try:
            # only the default values are different: the mother checks and keeps all the attributes
            SharedElementManager.__init__(self,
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
    def create_computer_manager(childModesDirectory: str):
        """
            method used by the programs for share the child modes kept in a folder of this computer
            (if they can not be read, nothing is kept: see is_available)

                return:
                    ChildModeManager
        """
        manager = ChildModeManager(managerName="childModes", logFilePath=os.path.join(childModesDirectory, CHILD_MODES_LOG_FILE_NAME), readOnly=False)
        manager.open_encrypted_storage(os.path.join(childModesDirectory, CHILD_MODES_FILE_NAME))

        return manager

    ###methods###
    """methods of the mother"""
    def get_element_class(self):
        """
            method used for get the class of the elements kept by the manager (its daughters are accepted with it)

                return:
                    class
        """
        return ChildMode

    def get_max_elements_count(self):
        """
            method used for get the maximum number of children

                return:
                    int
        """
        return MAX_CHILD_MODES

    def check_element_before_adding(self, element: ChildMode):
        """
            method used for check if a child mode is complete enough to be kept: the name of the account is needed

                return:
                    bool
        """
        return element.childModeUserName != ""

    """get methods"""
    def get_child_modes(self):
        """
            method used for get the child modes of all the accounts

                return:
                    list(ChildMode)
        """
        return self.get_elements()

    def get_child_mode(self, userName: str):
        """
            method used for get the child mode of an account, also if it is disabled

                return:
                    ChildMode (None if nothing was chosen for this account)
        """
        foundChildMode = None

        for childMode in self.get_elements():
            if foundChildMode is None and childMode.childModeUserName == userName:
                foundChildMode = childMode

        return foundChildMode

    def get_refusal_reason(self, userName: str):
        """
            method used for know if the screen is refused now to an account, and why

                return:
                    str ("" if it is allowed, see get_refusal_reason of ChildMode)
        """
        reason = ""
        childMode = self.get_child_mode(userName)

        if childMode is not None:
            reason = childMode.get_refusal_reason()

        return reason

    def get_remaining_time(self, userName: str):
        """
            method used for get the time left of an account

                return:
                    float (in seconds, CHILD_MODE_NO_LIMIT without limit)
        """
        remainingTime = CHILD_MODE_NO_LIMIT
        childMode = self.get_child_mode(userName)

        if childMode is not None:
            remainingTime = childMode.get_remaining_time()

        return remainingTime

    """choice methods"""
    def set_child_mode(self, userName: str, updateData: dict):
        """
            method used for choose the limits of an account: the keys are names of attributes of ChildMode, the other ones do not change
            (the child mode is created the first time)

                return:
                    bool (False if a value is not conform or if it can not be saved)
        """
        success = False

        if self.readOnly == False:
            childMode = self.get_child_mode(userName)

            if childMode is not None:
                success = self.update_element(childMode.uuid, updateData)
            else:
                try:
                    childMode = ChildMode(childModeUserName=userName, readOnly=False)

                    if childMode.update(updateData) == False:
                        childMode = None
                except Exception as error:
                    # add_element refuses None and sends the error
                    childMode = None

                success = self.add_element(childMode)

        return success

    def remove_child_mode(self, userName: str):
        """
            method used for remove all the limits of an account, for example when it is deleted

                return:
                    bool (False if nothing was chosen for this account)
        """
        childMode = self.get_child_mode(userName)
        elementUuid = ""

        if childMode is not None:
            elementUuid = childMode.uuid

        return self.remove_element(elementUuid)

    """time methods"""
    def count_time(self, userName: str, seconds):
        """
            method called regularly when a child uses the screen: an event is sent when the time is finished

                return:
                    bool (False if there is nothing to count or if it can not be saved)
        """
        success = False
        childMode = self.get_child_mode(userName)

        if childMode is not None and childMode.is_enabled():
            wasAllowed = childMode.get_refusal_reason() == ""
            changedChildMode = self.change_element(childMode.uuid, self.write_used_time, seconds)

            if changedChildMode is not None:
                success = True

                if wasAllowed and changedChildMode.get_refusal_reason() != "":
                    self.emit_element_event("timeFinished", changedChildMode, changedChildMode.get_refusal_reason())

        return success

    def write_used_time(self, childMode: ChildMode, seconds):
        """
            method used by count_time for change the child mode

                return:
                    bool
        """
        return childMode.add_used_time(seconds)

    def give_time(self, userName: str, minutes: int):
        """
            method used by an adult for give a time in addition, from now

                return:
                    bool (False if the account has no limit, if the time is not conform, or if it can not be saved)
        """
        childMode = self.get_child_mode(userName)
        elementUuid = ""

        if childMode is not None:
            elementUuid = childMode.uuid

        return self.execute_element_change(elementUuid, "timeGiven", "failedGiveTime", self.write_given_time, minutes)

    def write_given_time(self, childMode: ChildMode, minutes: int):
        """
            method used by give_time for change the child mode

                return:
                    bool
        """
        return childMode.give_time(minutes)

    """event methods"""
    def get_event_classes(self):
        """
            method used for get the classes of the events and of the errors created by the manager
            (imported here: these classes import ChildMode)

                return:
                    dict ({operation: class})
        """
        from classes.events.childModeEvents.childModeStorageEvents.childModeRegistered import ChildModeRegistered
        from classes.events.childModeEvents.childModeLifeCycleEvents.childModeUpdated import ChildModeUpdated
        from classes.events.childModeEvents.childModeStorageEvents.childModeUnregistered import ChildModeUnregistered
        from classes.events.childModeEvents.childModeOperationEvents.childModeTimeFinished import ChildModeTimeFinished
        from classes.events.childModeEvents.childModeOperationEvents.childModeTimeGiven import ChildModeTimeGiven
        from classes.events.errors.childModeErrors.childModeStorageErrors.failedRegisterChildMode import FailedRegisterChildMode
        from classes.events.errors.childModeErrors.childModeLifeCycleErrors.failedUpdateChildMode import FailedUpdateChildMode
        from classes.events.errors.childModeErrors.childModeStorageErrors.failedUnregisterChildMode import FailedUnregisterChildMode
        from classes.events.errors.childModeErrors.childModeOperationErrors.childModeNotFound import ChildModeNotFound
        from classes.events.errors.childModeErrors.childModeOperationErrors.failedGiveChildModeTime import FailedGiveChildModeTime

        return {
            **SharedElementManager.get_event_classes(self),
            "registered": ChildModeRegistered,
            "updated": ChildModeUpdated,
            "unregistered": ChildModeUnregistered,
            "timeFinished": ChildModeTimeFinished,
            "timeGiven": ChildModeTimeGiven,
            "failedRegister": FailedRegisterChildMode,
            "failedUpdate": FailedUpdateChildMode,
            "failedUnregister": FailedUnregisterChildMode,
            "failedGiveTime": FailedGiveChildModeTime,
            "notFound": ChildModeNotFound
        }

    def get_event_text(self, event: Event):
        """
            method used for get the text of an event written in the log, with the name of the account

                return:
                    str
        """
        text = SharedElementManager.get_event_text(self, event)
        userName = getattr(event, "targetChildModeUserName", "")

        # a line break would write a false line
        if userName != "" and userName.isprintable():
            text = f"{text} ({userName})"

        return text
