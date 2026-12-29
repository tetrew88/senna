"""core imports"""
from globalValues import MOD_CRASHED
from globalValues import MOD_SHEET_FILE_NAME
from classes.monitors.monitor import *
from classes.mods.mod import Mod
from classes.mods.modManager import ModManager
from classes.tools.applicationTools.applicationTool import ApplicationTool
from classes.tools.fileTools.fileTool import FileTool
from classes.tools.modTools.modTool import ModTool
from classes.events.modEvents.modEvent import ModEvent
from classes.events.modEvents.modOperationEvents.modCrashed import ModCrashed
from classes.events.modEvents.modOperationEvents.modDiscovered import ModDiscovered
from classes.events.modEvents.modOperationEvents.modFilesChanged import ModFilesChanged
from classes.events.modEvents.modOperationEvents.modRemoved import ModRemoved

"""basic values"""
BASIC_DESCRIPTION = "instance of mod monitor"
BASIC_CLASS_DESCRIPTION = "class which watches the mods of a ModManager and signals those which are new, changed, removed or crashed"

class ModMonitor(Monitor):
    """
        class which watches the mods of a ModManager and signals those which are new, changed, removed or crashed
        (it only signals: it never authorizes, enables or disables a mod, the user decides)
            heritage:
                MainClass
                Monitor

            example:
                class MyMonitor(ModMonitor):
                    def on_event(self, event):
                        if isinstance(event, (ModDiscovered, ModFilesChanged)):
                            # show the mod to the user, and keep the modChecksum shown with it
                            print(event.targetModName, "waits for your authorization")

                modManager = ModManager(modsDirectory="mods", readOnly=False)
                modManager.find_mods()
                modManager.enable_mods()

                monitor = MyMonitor(monitorName="mods", logFilePath="logs/mods.log", readOnly=False)
                monitor.set_mod_manager(modManager)
                monitor.start()

                # only if the user accepts:
                modManager.authorize_mod("weather", checksumShownToTheUser)
                modManager.enable_mod("weather")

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

                monitorName: str
                monitorInterval: int or float (in seconds)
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

                monitor informations:
                    monitorName: name of the monitor, written in its log (str)
                    monitorInterval: duration between two checks, in seconds (float)
                    logFilePath: path of the log where the events are written, "" for write nothing (str)

                monitor work informations (never saved: a monitor loaded from a dict is not started and has no manager):
                    monitorIsRunning: allow to know if the monitor works in the background (bool) (readonly)
                    monitorCheckCount: number of checks done (int) (readonly)
                    monitorLastCheckDatetime: datetime of the last check, in UTC (datetime (None: no check done)) (readonly)
                    monitorModCount: number of mods known by the manager (int) (readonly)
                    monitorEnabledModCount: number of enabled mods (int) (readonly)
                    modManager: manager of the watched mods, see set_mod_manager (ModManager (None: nothing is watched)) (readonly)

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

            events of a mod:
                ModDiscovered: new mod, never authorized (again if its files change before the authorization)
                ModFilesChanged: the files are not the authorized ones anymore, the user must authorize the mod again (again at each new content)
                ModCrashed: same event as the one of the ModManager, with the name of the error
                ModRemoved: the folder of the mod does not exist anymore

            limits:
                - a mod works in the program: its memory and its processor usage can not be measured, and a blocked mod can not be stopped
                - a mod already enabled continues with its old code when its files change:
                  disable it, wait for the next check, then authorize it and enable it again
                - the on_event of the ModManager must not call the monitor: each one could wait for the other without end
                - a mod which crashed is never enabled again by the monitor: only by enable_mod of the ModManager

            methods:
                __init__: init of the class, raise an error if a value is not conform

                static methods:
                    check_attribute_type_conformity: method used for check if an attribute has the awaited type (return: bool)
                    __init_from_dict__: method used for initialize the class from a dict, written in MainClass (return: ModMonitor)
                    __init_from_json__: method used for initialize the class from json value, written in MainClass (return: ModMonitor)
                    __init_from_bytes__: method used for initialize the class from bytes value, written in MainClass (return: ModMonitor)

                set methods:
                    set_mod_manager: method used for give the manager of the mods to watch (return: bool)

                get methods:
                    get_unauthorized_mods: method used for get the mods to show to the user (return: list of str (their names))

                mod check methods:
                    execute_check: work of the monitor, called at each check (return: bool (True if all is good))
                    find_mods: method used for ask to the manager to read the new mods and the changed ones, only if a file changed (return: list of str (names of the new mods))
                    is_search_needed: method used for know if the manager must read the mods again (return: bool)
                    find_removed_mods: method used for signal the mods whose folder does not exist anymore (return: list of str (their names))
                    check_mods: method used for check all the mods (return: bool (True if all is good))
                    check_mod: method used for check one mod (return: bool (True if it is authorized and if it did not crash))
                    check_mod_files: method used for signal a new mod, or a mod whose files changed (return: bool (True if the mod is authorized))
                    check_mod_crash: method used for signal the last crash of a mod, only one time (return: bool (True if the mod is not crashed))

                event methods:
                    get_event_classes: method used for get the classes of the events of the monitor (return: dict)
                    get_event_text: method used for get the text of an event written in the log (return: str)
                    get_event_log_level: method used for get the level of an event in the log (return: str)
                    emit_mod_event: method used for create an event about a mod and emit it (return: bool)

                base methods:
                    __str__: method used for get the text of the class (return: str (NOT_CONFORM_TEXT if the class is not conform))
    """

    def __init__(self, monitorName: str = "", monitorInterval: float = MONITOR_INTERVAL, logFilePath: str = "", id: int = 0, readOnly: bool = True, classType: str = "ModMonitor", description: str = BASIC_DESCRIPTION, extraData: dict = None, classId: int = 0, classLevel: int = 0, classCode: int = 0, className: str = "ModMonitor", isActive: bool = True, instanceVersion: int = 1, classDescription: str = BASIC_CLASS_DESCRIPTION, tags: list = None, sourceName: str = BASIC_SOURCE_NAME, timeToLive: int = 0, priority: int = 0):
        try:
            Monitor.__init__(self,
                             monitorName=monitorName,
                             monitorInterval=monitorInterval,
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

            # manager of the watched mods: never saved
            self._modManager = None

            # informations of the last check: {name of the mod: {"mod": Mod, "filesState": str, "modChecksum": str, "isAuthorized": bool, "signaledChecksums": tuple, "lastCrash": ModCrashed}}
            self._watchedMods = {}

            # files already read by the manager: {name of the folder: state of its files}
            self._readFilesStates = {}

            # names of the enabled mods whose folder does not exist anymore, already signaled
            self._removedMods = []

        except Exception as error:
            raise error

    ###Properties###
    @property
    def modManager(self):
        return self._modManager

    @modManager.setter
    def modManager(self, value):
        raise PermissionError("readOnly attribute, see set_mod_manager")

    @property
    def monitorModCount(self):
        count = 0

        if self._modManager is not None:
            count = len(self._modManager.modsNames)

        return count

    @monitorModCount.setter
    def monitorModCount(self, value):
        raise PermissionError("readOnly attribute")

    @property
    def monitorEnabledModCount(self):
        count = 0

        if self._modManager is not None:
            count = len(self._modManager.enabledModsNames)

        return count

    @monitorEnabledModCount.setter
    def monitorEnabledModCount(self, value):
        raise PermissionError("readOnly attribute")

    ###methods###
    """set methods"""
    def set_mod_manager(self, modManager: ModManager):
        """
            method used for give the manager of the mods to watch
            (the manager must not be locked: the monitor asks to it to read the new mods)

                return:
                    bool (False if the monitor is locked, or if the value is not a manager which can be used)
        """
        success = False

        if self.readOnly == False and self.check_attribute_type_conformity(modManager, ModManager) and modManager.readOnly == False:
            with self._monitorLock:
                self._modManager = modManager

                # the mods of the previous manager are forgotten
                self._watchedMods = {}
                self._readFilesStates = {}
                self._removedMods = []
                success = True

        return success

    """get methods"""
    def get_unauthorized_mods(self):
        """
            method used for get the mods to show to the user: at the last check they were not authorized, or a file changed

                return:
                    list of str (names of the mods)
        """
        # copy: the monitor can add a mod at the same time
        watchedMods = self._watchedMods.copy()

        return [name for name in watchedMods if watchedMods[name]["isAuthorized"] == False]

    """mod check methods"""
    def execute_check(self):
        """
            work of the monitor, called at each check

                return:
                    bool (True if all is good, False if a mod crashed, if it waits for the user or if the monitor has no manager)
        """
        success = False

        if self.modManager is not None:
            self.find_removed_mods()
            self.find_mods()
            success = self.check_mods()

        return success

    def find_mods(self):
        """
            method used for ask to the manager to read the new mods and the changed ones
            (the manager reads all the files: it is asked only if a name, a size or a date changed)

                return:
                    list of str (names of the new mods)
        """
        newNames = []

        with self._monitorLock:
            # a locked manager refuses the search: it is done when the manager is unlocked
            if self.modManager is not None and self.modManager.readOnly == False and self.is_search_needed():
                newNames = self.modManager.find_mods()

        return newNames

    def is_search_needed(self):
        """
            method used by find_mods for know if a mod must be read by the manager: it is new, or its files changed since the last search
            (an enabled mod is ignored, like in the manager: it is read when it is disabled)

                return:
                    bool
        """
        searchIsNeeded = False
        enabledDirectories = []

        for name in self.modManager.enabledModsNames:
            mod = self.modManager.get_mod(name)

            # None: the mod can be removed by another thread
            if mod is not None:
                enabledDirectories.append(ModTool.get_authorization_name(mod.modDirectory))

        for directory in ModTool.find_sheet_directories(self.modManager.modsDirectory):
            directoryName = ModTool.get_authorization_name(directory)

            if directoryName not in enabledDirectories:
                filesState = ModTool.get_mod_files_state(directory)

                if self._readFilesStates.get(directoryName) != filesState:
                    self._readFilesStates[directoryName] = filesState
                    searchIsNeeded = True

        return searchIsNeeded

    def find_removed_mods(self):
        """
            method used for signal the mods whose folder does not exist anymore, and remove them from the manager
            (an enabled mod continues: it is signaled immediately, and removed when it is disabled)

                return:
                    list of str (names of the signaled mods)
        """
        signaledNames = []

        with self._monitorLock:
            if self.modManager is not None:
                for name in self.modManager.modsNames:
                    mod = self.modManager.get_mod(name)

                    if mod is not None and FileTool.file_exists(ApplicationTool.join_path(mod.modDirectory, MOD_SHEET_FILE_NAME)) == False:
                        if name not in self._removedMods:
                            signaledNames.append(name)
                            self._removedMods.append(name)

                        # False if the mod is enabled
                        if self.modManager.remove_mod(name):
                            self._removedMods.remove(name)

                            # the name is free: a folder refused because of it can be accepted now
                            self._readFilesStates = {}

                        if name in signaledNames:
                            self.emit_mod_event(ModRemoved, mod)

                    elif name in self._removedMods:
                        # the folder came back
                        self._removedMods.remove(name)

        return signaledNames

    def check_mods(self):
        """
            method used for check all the mods known by the manager
            (an error on a mod does not prevent the check of the others)

                return:
                    bool (True if all is good)
        """
        success = True

        with self._monitorLock:
            if self.modManager is not None:
                names = self.modManager.modsNames

                # the mods which are not in the manager anymore are forgotten
                self._watchedMods = {name: watched for name, watched in self._watchedMods.items() if name in names}

                for name in names:
                    try:
                        if self.check_mod(name) == False:
                            success = False
                    except Exception as error:
                        # the text of the error can contain a secret: only its name is given
                        self.emit_monitor_event("failedCheck", f"{name}: {type(error).__name__}")
                        success = False

        return success

    def check_mod(self, name: str):
        """
            method used for check one mod: its files, then its crashes

                return:
                    bool (True if the mod is authorized and if it is not crashed, False if the name is unknown)
        """
        success = False

        with self._monitorLock:
            mod = None

            if self.modManager is not None:
                mod = self.modManager.get_mod(name)

            # a removed mod is already signaled
            if mod is not None and name not in self._removedMods:
                # another mod can take the name of a removed one: it is new for the monitor
                if name not in self._watchedMods or self._watchedMods[name]["mod"] is not mod:
                    # None: never checked
                    self._watchedMods[name] = {"mod": mod, "filesState": None, "modChecksum": "", "isAuthorized": None, "signaledChecksums": None, "lastCrash": None}

                watched = self._watchedMods[name]
                isAuthorized = self.check_mod_files(mod, watched)
                isNotCrashed = self.check_mod_crash(mod, watched)
                success = isAuthorized and isNotCrashed

        return success

    def check_mod_files(self, mod: Mod, watched: dict):
        """
            method used by check_mod for signal a new mod, or a mod whose files are not the authorized ones anymore
            (an authorization given or removed by the user is not signaled: the ModManager already does it)
            (a file can be read while it is written: the mod is signaled again if its content changes after the event, the authorization of the first content is refused)

                return:
                    bool (True if the mod is authorized)
        """
        filesState = ModTool.get_mod_files_state(mod.modDirectory)

        # the content of the files is read only if a name, a size or a date changed
        if filesState != watched["filesState"]:
            watched["filesState"] = filesState
            watched["modChecksum"] = ModTool.get_mod_checksum(mod.modDirectory)

        wasAuthorized = watched["isAuthorized"]
        authorizedChecksum = ModTool.get_authorized_checksum(mod.modDirectory)
        isAuthorized = authorizedChecksum != "" and authorizedChecksum == watched["modChecksum"]

        # before the events: on_event can use get_unauthorized_mods
        watched["isAuthorized"] = isAuthorized

        # content seen by the monitor, and content read by the manager: the user authorizes the second one
        checksums = (watched["modChecksum"], mod.modChecksum)

        if isAuthorized:
            watched["signaledChecksums"] = None
        else:
            # None: the user did not receive an event about this mod
            contentIsNew = watched["signaledChecksums"] is not None and watched["signaledChecksums"] != checksums

            # the same content is signaled only one time
            if authorizedChecksum != "" and (wasAuthorized != False or contentIsNew):
                watched["signaledChecksums"] = checksums
                self.emit_mod_event(ModFilesChanged, mod)
            elif authorizedChecksum == "" and (wasAuthorized is None or contentIsNew):
                watched["signaledChecksums"] = checksums
                self.emit_mod_event(ModDiscovered, mod)

        return isAuthorized

    def check_mod_crash(self, mod: Mod, watched: dict):
        """
            method used by check_mod for signal the last crash of a mod, only one time
            (a mod which crashed, then enabled again before the check, is signaled too)

                return:
                    bool (True if the mod is not crashed)
        """
        lastCrash = self.modManager.get_last_crash(mod.modName)

        if lastCrash is not None and lastCrash is not watched["lastCrash"]:
            watched["lastCrash"] = lastCrash
            self.emit_event(lastCrash)

        return mod.modState != MOD_CRASHED

    """event methods"""
    def get_event_classes(self):
        """
            method used for get the classes of the events of the monitor
            (imported here and not at the beginning of the file: these events import the class ModMonitor)

                return:
                    dict ({name of the operation: class of the event})
        """
        from classes.events.monitorEvents.modMonitorEvents.modMonitorOperationEvents.modMonitorStarted import ModMonitorStarted
        from classes.events.monitorEvents.modMonitorEvents.modMonitorOperationEvents.modMonitorStopped import ModMonitorStopped
        from classes.events.errors.monitorErrors.modMonitorErrors.modMonitorOperationErrors.failedStartModMonitor import FailedStartModMonitor
        from classes.events.errors.monitorErrors.modMonitorErrors.modMonitorOperationErrors.failedStopModMonitor import FailedStopModMonitor
        from classes.events.errors.monitorErrors.modMonitorErrors.modMonitorOperationErrors.failedCheckMods import FailedCheckMods

        return {
            "started": ModMonitorStarted,
            "stopped": ModMonitorStopped,
            "failedStart": FailedStartModMonitor,
            "failedStop": FailedStopModMonitor,
            "failedCheck": FailedCheckMods
        }

    def get_event_text(self, event: Event):
        """
            method used for get the text of an event written in the log, with the name of the mod and the name of its error
            (the text of the error is only in the log of the mod: it can contain private informations)

                return:
                    str
        """
        if self.check_attribute_type_conformity(event, ModEvent):
            text = f"{event.event}: {event.targetModName}"

            if self.check_attribute_type_conformity(event, ModCrashed) and event.modErrorName != "":
                text = f"{text} ({event.modErrorName})"
        else:
            text = Monitor.get_event_text(self, event)

        return text

    def get_event_log_level(self, event: Event):
        """
            method used for get the level of an event in the log

                return:
                    str (see LOG_LEVELS)
        """
        level = Monitor.get_event_log_level(self, event)

        if self.check_attribute_type_conformity(event, ModCrashed):
            level = "ERROR"
        elif self.check_attribute_type_conformity(event, ModFilesChanged):
            level = "WARNING"

        return level

    def emit_mod_event(self, eventClass, mod: Mod):
        """
            method used for create an event about a mod and emit it

                return:
                    bool
        """
        event = eventClass(sourceName=self.sourceName, readOnly=False)
        event.set_target_from_mod(mod)

        return self.emit_event(event)

    """base methods"""
    def __str__(self):
        """
            method used for get the text of the class

                return:
                    str (NOT_CONFORM_TEXT if the class is not conform)
        """
        if self.check_conformity():
            return (f"{Monitor.__str__(self)}\
                monitorModCount: {self.monitorModCount}\n\
                monitorEnabledModCount: {self.monitorEnabledModCount}\n")
        else:
            return NOT_CONFORM_TEXT
