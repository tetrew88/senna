"""extra import"""
import os

"""core imports"""
from globalValues import MAX_TIMERS
from globalValues import NOTIFICATION_LEVEL_GOOD
from globalValues import TIMER_FINISHED_TITLE
from globalValues import TIMER_STATE_RUNNING
from globalValues import TIMERS_FILE_NAME
from globalValues import TIMERS_LOG_FILE_NAME
from classes.notifications.notificationManager import NotificationManager
from classes.storages.sharedElementManager import *
from classes.timers.timer import Timer

"""basic values"""
BASIC_DESCRIPTION = "instance of timer manager"
BASIC_CLASS_DESCRIPTION = "class which keeps, shares and watches the timers of the inhabitants"

class TimerManager(SharedElementManager):
    """
        class which keeps, shares and watches the timers of the inhabitants:

            a timer started on a screen is seen on all the others, and it stays right after a restart of senna
            a program calls finish_timers regularly (every second for example): only the first one which sees the end of a timer says it

            example:
                manager = TimerManager.create_computer_manager(timersDirectory)

                manager.launch_timer("Pâtes", 600)
                manager.pause_timer(timer.uuid)
                manager.finish_timers(notificationManager)        # [the finished timers]: a notification is sent for each one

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
                    __init_from_dict__: method used for initialize the class from a dict, written in MainClass (return: TimerManager)
                    __init_from_json__: method used for initialize the class from json value, written in MainClass (return: TimerManager)
                    __init_from_bytes__: method used for initialize the class from bytes value, written in MainClass (return: TimerManager)
                    create_computer_manager: method used by the programs for share the timers kept in a folder of this computer (return: TimerManager)

                methods of the mother:
                    get_element_class: method used for get the class of the elements kept by the manager (its daughters are accepted with it) (return: class)
                    get_max_elements_count: method used for get the maximum number of timers kept: a new one is refused after it (return: int)

                get methods:
                    get_timers: method used for get the timers, in the order of their creation (return: list(Timer))
                    get_running_timers: method used for get the timers whose countdown is in progress, the first finished at the beginning (return: list(Timer))
                    get_timer: method used for get a timer (return: Timer (None if it is unknown))

                timers methods:
                    launch_timer: method used for create a timer and start it at once (duration: in seconds) (return: Timer (None if a value is not conform or if it can not be saved))
                    add_timer: method used for keep a timer without starting it (return: bool (False if it is not conform, already kept, if there are too many timers, or if it can not be saved))
                    start_timer: method used for start a timer, or continue it after a pause (return: bool (False if it is unknown, already running, or if it can not be saved))
                    pause_timer: method used for pause a timer (return: bool (False if it is unknown, not running, or if it can not be saved))
                    reset_timer: method used for stop a timer and come back to its complete duration (return: bool (False if it is unknown or if it can not be saved))
                    remove_timer: method used for remove a timer for everybody (return: bool (False if it is unknown or if the storage can not be written))
                    finish_timers: method called regularly by the programs for finish the timers which have no time left (return: list(Timer) (timers finished by this call))
                    write_action: method used by the other methods for change a timer (action: name of a method of Timer: start, pause, reset, finish) (return: bool)

                event methods:
                    get_event_classes: method used for get the classes of the events and of the errors created by the manager (return: dict ({operation: class}))
                    get_event_text: method used for get the text of an event written in the log, with the name of the timer (return: str)
    """

    def __init__(self, managerName: str = "", logFilePath: str = "", id: int = 0, readOnly: bool = True, classType: str = "TimerManager", description: str = BASIC_DESCRIPTION, extraData: dict = None, classId: int = 0, classLevel: int = 0, classCode: int = 0, className: str = "TimerManager", isActive: bool = True, instanceVersion: int = 1, classDescription: str = BASIC_CLASS_DESCRIPTION, tags: list = None, sourceName: str = BASIC_SOURCE_NAME, timeToLive: int = 0, priority: int = 0):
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
    def create_computer_manager(timersDirectory: str):
        """
            method used by the programs for share the timers kept in a folder of this computer
            (if they can not be read, nothing is kept: see is_available)

                return:
                    TimerManager
        """
        manager = TimerManager(managerName="timers", logFilePath=os.path.join(timersDirectory, TIMERS_LOG_FILE_NAME), readOnly=False)
        manager.open_encrypted_storage(os.path.join(timersDirectory, TIMERS_FILE_NAME))

        return manager

    ###methods###
    """methods of the mother"""
    def get_element_class(self):
        """
            method used for get the class of the elements kept by the manager (its daughters are accepted with it)

                return:
                    class
        """
        return Timer

    def get_max_elements_count(self):
        """
            method used for get the maximum number of timers kept: a new one is refused after it

                return:
                    int
        """
        return MAX_TIMERS

    """get methods"""
    def get_timers(self):
        """
            method used for get the timers, in the order of their creation

                return:
                    list(Timer)
        """
        return self.get_elements()

    def get_running_timers(self):
        """
            method used for get the timers whose countdown is in progress, the first finished at the beginning

                return:
                    list(Timer)
        """
        return sorted([timer for timer in self.get_timers() if timer.timerState == TIMER_STATE_RUNNING], key=lambda timer: timer.get_remaining_time())

    def get_timer(self, timerUuid: str):
        """
            method used for get a timer

                return:
                    Timer (None if it is unknown)
        """
        return self.get_element(timerUuid)

    """timers methods"""
    def launch_timer(self, name: str, duration: int):
        """
            method used for create a timer and start it at once (duration: in seconds)

                return:
                    Timer (None if a value is not conform or if it can not be saved)
        """
        timer = None

        try:
            timer = Timer(timerName=name, timerDuration=duration, readOnly=False)
        except Exception as error:
            # add_timer refuses None and says it
            timer = None

        if self.add_timer(timer) and self.start_timer(timer.uuid):
            timer = self.get_timer(timer.uuid)
        else:
            timer = None

        return timer

    def add_timer(self, timer: Timer):
        """
            method used for keep a timer without starting it

                return:
                    bool (False if it is not conform, already kept, if there are too many timers, or if it can not be saved)
        """
        return self.add_element(timer)

    def start_timer(self, timerUuid: str):
        """
            method used for start a timer, or continue it after a pause

                return:
                    bool (False if it is unknown, already running, or if it can not be saved)
        """
        return self.execute_element_change(timerUuid, "started", "failedStart", self.write_action, "start")

    def pause_timer(self, timerUuid: str):
        """
            method used for pause a timer

                return:
                    bool (False if it is unknown, not running, or if it can not be saved)
        """
        return self.execute_element_change(timerUuid, "paused", "failedPause", self.write_action, "pause")

    def reset_timer(self, timerUuid: str):
        """
            method used for stop a timer and come back to its complete duration

                return:
                    bool (False if it is unknown or if it can not be saved)
        """
        return self.execute_element_change(timerUuid, "resetted", "failedReset", self.write_action, "reset")

    def remove_timer(self, timerUuid: str):
        """
            method used for remove a timer for everybody

                return:
                    bool (False if it is unknown or if the storage can not be written)
        """
        return self.remove_element(timerUuid)

    def finish_timers(self, notificationManager: NotificationManager = None):
        """
            method called regularly by the programs for finish the timers which have no time left
            (several programs can call it: only the first one changes the timer, sends the event and the notification)

                return:
                    list(Timer) (timers finished by this call)
        """
        finishedTimers = []

        for timer in self.get_running_timers():
            if timer.is_time_over():
                finishedTimer = self.change_element(timer.uuid, self.write_action, "finish")

                if finishedTimer is not None:
                    finishedTimers.append(finishedTimer)
                    self.emit_element_event("finished", finishedTimer)

                    if self.check_attribute_type_conformity(notificationManager, NotificationManager):
                        notificationManager.notify(TIMER_FINISHED_TITLE, finishedTimer.timerName, NOTIFICATION_LEVEL_GOOD, self.managerName)

        return finishedTimers

    def write_action(self, timer: Timer, action: str):
        """
            method used by the other methods for change a timer (action: name of a method of Timer: start, pause, reset, finish)

                return:
                    bool
        """
        return getattr(timer, action)()

    """event methods"""
    def get_event_classes(self):
        """
            method used for get the classes of the events and of the errors created by the manager
            (imported here: these classes import Timer)

                return:
                    dict ({operation: class})
        """
        from classes.events.timerEvents.timerStorageEvents.timerRegistered import TimerRegistered
        from classes.events.timerEvents.timerLifeCycleEvents.timerUpdated import TimerUpdated
        from classes.events.timerEvents.timerStorageEvents.timerUnregistered import TimerUnregistered
        from classes.events.errors.timerErrors.timerStorageErrors.failedRegisterTimer import FailedRegisterTimer
        from classes.events.errors.timerErrors.timerLifeCycleErrors.failedUpdateTimer import FailedUpdateTimer
        from classes.events.errors.timerErrors.timerStorageErrors.failedUnregisterTimer import FailedUnregisterTimer
        from classes.events.errors.timerErrors.timerOperationErrors.timerNotFound import TimerNotFound
        from classes.events.timerEvents.timerOperationEvents.timerStarted import TimerStarted
        from classes.events.timerEvents.timerOperationEvents.timerPaused import TimerPaused
        from classes.events.timerEvents.timerOperationEvents.timerResetted import TimerResetted
        from classes.events.timerEvents.timerOperationEvents.timerFinished import TimerFinished
        from classes.events.errors.timerErrors.timerOperationErrors.failedStartTimer import FailedStartTimer
        from classes.events.errors.timerErrors.timerOperationErrors.failedPauseTimer import FailedPauseTimer
        from classes.events.errors.timerErrors.timerOperationErrors.failedResetTimer import FailedResetTimer

        return {
            **SharedElementManager.get_event_classes(self),
            "registered": TimerRegistered,
            "updated": TimerUpdated,
            "unregistered": TimerUnregistered,
            "failedRegister": FailedRegisterTimer,
            "failedUpdate": FailedUpdateTimer,
            "failedUnregister": FailedUnregisterTimer,
            "notFound": TimerNotFound,
            "started": TimerStarted,
            "paused": TimerPaused,
            "resetted": TimerResetted,
            "finished": TimerFinished,
            "failedStart": FailedStartTimer,
            "failedPause": FailedPauseTimer,
            "failedReset": FailedResetTimer
        }

    def get_event_text(self, event: Event):
        """
            method used for get the text of an event written in the log, with the name of the timer

                return:
                    str
        """
        text = SharedElementManager.get_event_text(self, event)
        name = getattr(event, "targetTimerName", "")

        if name != "":
            text = f"{text} ({name})"

        return text
