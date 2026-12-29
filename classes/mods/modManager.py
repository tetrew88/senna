"""extra import"""
import os
import threading
import traceback

"""core imports"""
from globalValues import BASIC_LOG_LEVEL
from globalValues import MAX_LOG_SIZE
from globalValues import MOD_CRASHED
from globalValues import MOD_DISABLED
from globalValues import MOD_ENABLED
from classes.mainClass import *
from classes.events.event import Event
from classes.events.errors.error import Error
from classes.mods.mod import Mod
from classes.registries.classRegistry import ClassRegistry
from classes.tools.fileTools.logFileTools.logFileTool import LogFileTool
from classes.tools.folderTools.folderTool import FolderTool
from classes.tools.modTools.modTool import ModTool

"""basic values"""
BASIC_DESCRIPTION = "instance of mod manager"
BASIC_CLASS_DESCRIPTION = "class which authorizes, enables and disables the mods of a program"

class ModManager(MainClass):
    """
        class which authorizes, enables and disables the mods of a program:

            example of use in a program of senna:
                class MyModManager(ModManager):
                    def on_event(self, event):
                        # a mod crashed, a mod is not authorized...: warn the user
                        print(self.get_event_text(event))

                modManager = MyModManager(modsDirectory="mods", readOnly=False)
                modManager.find_mods()
                modManager.enable_mods()

                for name in modManager.get_unauthorized_mods():
                    # show modManager.get_mod(name).modAuthor, modDescription... then, only if the user accepts:
                    modManager.authorize_mod(name)
                    modManager.enable_mod(name)

                # a ModMonitor can find the new mods during the work of the program, see ModMonitor

                # end of the program
                modManager.disable_mods()

            rules:
                - the code of a mod is never loaded before the authorization of the user, and a changed file must be authorized again
                - a mod is enabled after the mods that it requires, and disabled before them
                - a mod which raises an error is disabled: senna continues
                - a mod which crashed, or which stopped the whole program during its start, stays disabled at the next starts, until enable_mod

            limits:
                - a mod works in the program: an endless loop in a mod blocks the program, use an Application for a risky code
                - after disable_mod, the objects already created by the mod continue to exist until the next start of the program
                - an error is blocked if the manager calls the mod (on_enable, on_disable, call_mod):
                  a program which uses itself a class of a mod must catch its errors, and can give them to crash_mod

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

                modsDirectory: str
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

                mods informations:
                    modsDirectory: folder which contains the folders of the mods (str)
                    logFilePath: path of the log of the manager (str ("": no log))
                    classRegistry: registry where the mods add their classes, never saved (ClassRegistry) (readonly)
                    modsNames: names of the known mods, in alphabetical order, never saved (list(str)) (readonly)
                    enabledModsNames: names of the enabled mods, in the order of their start, never saved (list(str)) (readonly)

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
                    __init_from_dict__: method used for initialize the class from a dict, written in MainClass (return: ModManager)
                    __init_from_json__: method used for initialize the class from json value, written in MainClass (return: ModManager)
                    __init_from_bytes__: method used for initialize the class from bytes value, written in MainClass (return: ModManager)

                check methods:
                    check_modsDirectory_conformity: method used for check the conformity of the modsDirectory attribute (return: bool)
                    check_logFilePath_conformity: method used for check the conformity of the logFilePath attribute (return: bool)
                    check_attributes_conformity: method used for check the conformity of all attributes of the class (return: bool)

                set methods:
                    set_class_registry: method used for give the registry of the program to the mods: to do before enabling them (return: bool (False if the manager is locked, if a mod is already enabled or if the value is not a registry))

                mods methods:
                    find_mods: method used for find the mods of modsDirectory, nothing of their code is executed (return: list(str) (names of the new mods))
                    add_mod: method used for add a mod to the manager, it is not enabled (return: bool (False if the manager is locked, if the mod is locked or if its name is empty or already used))
                    remove_mod: method used for remove a mod from the manager, its files and its authorization do not change (return: bool (False if the manager is locked, if the mod is unknown or if it is enabled))
                    get_mod: method used for get the informations of a mod: its sheet, its state, its authorization (return: Mod (None if the mod is unknown))
                    get_loaded_mod: method used for get the instance of the class written by the user (return: daughter of Mod (None if the mod is not enabled))
                    get_last_crash: method used for get the last crash of a mod since the start of the program (return: ModCrashed (None if the mod did not crash))
                    get_unauthorized_mods: method used for get the mods to show to the user: they are not authorized yet, or a file changed since (return: list(str) (names of the mods, in alphabetical order))

                order methods:
                    get_required_mods: method used for get all the mods required by a mod, and those required by them (return: list(str))
                    get_enable_order: method used for get the order in which the mods must be enabled: a mod is always after those that it requires (return: list(str) ([] if a mod is not found, or if two mods require each other))
                    get_enable_errors: method used for know why a mod can not be enabled, for tell it to the user (return: list(str) ([] if the mod can be enabled))

                authorization methods:
                    authorize_mod: method used for keep the authorization of the user, call it only when the user accepted it (return: bool (False if the manager is locked, if the mod is unknown or if its files are not those shown to the user))
                    revoke_mod_authorization: method used for remove the authorization of a mod: it is disabled, with the mods which require it (return: bool (False if the manager is locked, if the mod is unknown or if it was not authorized))

                enable methods:
                    enable_mods: method used for enable all the mods at the start of the program, except those which are not authorized, disabled or crashed (return: list(str) (names of the mods enabled by the method))
                    is_mod_stopped: method used by enable_mods for know if a required mod must stay disabled: the user disabled it, or it crashed the last time (return: bool (False if the mod is unknown or not authorized: enable_mod gives then the good error))
                    enable_mod: method used for enable a mod, after the mods that it requires: their code is loaded, then their on_enable is executed (return: bool (False if the mod can not be enabled: an event tells why, see also get_enable_errors))
                    load_mod: method used by enable_mod for load the code of a mod and execute its on_enable: an error of the mod never leaves the method (return: bool (False if the mod is not enabled))

                disable methods:
                    disable_mods: method used for disable all the mods at the end of the program: their on_disable is executed (return: bool (False if the manager is locked))
                    disable_mod: method used for disable a mod, after the mods which require it (return: bool (False if the manager is locked, if the mod is unknown or if it is not enabled))
                    stop_requiring_mods: method used for disable the mods which require another one, before it (return: None)
                    stop_mod: method used by the disable methods for execute the on_disable of a mod and remove its classes (return: None)
                    unload_mod: method used for forget the instance of a mod and remove its classes from the registry (return: None)
                    set_state: method used for set the state of a mod, in its informations and in the instance of the user (return: None)
                    remove_mod_classes: method used for remove the classes of a mod from the registry, the replaced classes come back (return: bool (False if a class can not be removed))

                crash methods:
                    call_mod: method used for call a method of a mod: if it raises an error, senna continues and the mod is disabled (return: value given by the method (None if the mod is not enabled, if it has not this method or if it crashed))
                    crash_mod: method used when a mod raises an error: the mod is disabled, with the mods which require it, and an event tells it (return: bool (False if the manager is locked, if the mod is not enabled or if error is not an error))

                methods written by the user in its daughter:
                    on_event: method called for each event and each error of the mods: written again for react to them (warn the user, ask an authorization...) (return: None)

                event methods:
                    get_event_classes: method used for get the classes of the events of the manager (return: dict ({name of the operation: class of the event}))
                    get_event_text: method used for get the text of an event written in the log (return: str)
                    get_event_log_level: method used for get the level of an event in the log (return: str (see LOG_LEVELS))
                    emit_event: method used for write an event in the log, then give it to on_event (return: bool (False if on_event failed))
                    emit_mod_event: method used for create an event about a mod and emit it (return: bool)

                log methods:
                    write_log: method used for write a message in the log of the manager (return: bool (False if the manager has no log, or if the log can not be written))

                update methods:
                    update: method used for update the class from a dict: the keys are the names of the attributes, the unknown keys are ignored (return: bool)

                trans type methods:
                    to_dict: method used for trans type the class in dict (return: dict ({} if the class is not conform))
                    from_dict: method used for set the class from dict, the class does not change if a data is bad (return: bool)

                base methods:
                    __str__: method used for get the text of the class (return: str (NOT_CONFORM_TEXT if the class is not conform))
    """

    def __init__(self, modsDirectory: str = "", logFilePath: str = "", id: int = 0, readOnly: bool = True, classType: str = "ModManager", description: str = BASIC_DESCRIPTION, extraData: dict = None, classId: int = 0, classLevel: int = 0, classCode: int = 0, className: str = "ModManager", isActive: bool = True, instanceVersion: int = 1, classDescription: str = BASIC_CLASS_DESCRIPTION, tags: list = None, sourceName: str = BASIC_SOURCE_NAME, timeToLive: int = 0, priority: int = 0):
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

            if self.check_attribute_type_conformity(modsDirectory, str):
                if self.check_attribute_type_conformity(logFilePath, str):
                    self._modsDirectory = modsDirectory
                    self._logFilePath = logFilePath

                    # registry given to the mods, see set_class_registry for use the one of the program
                    self._classRegistry = ClassRegistry(readOnly=False)

                    # informations of the known mods: {name of the mod: Mod}
                    self._mods = {}

                    # instances of the classes written by the users, in the order of their start: {name of the mod: daughter of Mod}
                    self._loadedMods = {}

                    # last crash of each mod: {name of the mod: ModCrashed}
                    self._lastCrashes = {}

                    # classes added by each mod: {name of the mod: {name of the class: class}}
                    self._modsClasses = {}

                    # lock: two threads never enable or disable a mod at the same time
                    self._managerLock = threading.RLock()
                else:
                    raise TypeError("logFilePath must be str")
            else:
                raise TypeError("modsDirectory must be str")

        except Exception as error:
            raise error

    ###Properties###
    @property
    def modsDirectory(self):
        return self._modsDirectory

    @modsDirectory.setter
    def modsDirectory(self, value):
        if self.readOnly == False:
            if self.check_attribute_type_conformity(value, str):
                self._modsDirectory = value
                self.update_update_informations()
            else:
                raise TypeError("modsDirectory must be str")
        else:
            raise PermissionError("readOnly class")

    @property
    def logFilePath(self):
        return self._logFilePath

    @logFilePath.setter
    def logFilePath(self, value):
        if self.readOnly == False:
            if self.check_attribute_type_conformity(value, str):
                self._logFilePath = value
                self.update_update_informations()
            else:
                raise TypeError("logFilePath must be str")
        else:
            raise PermissionError("readOnly class")

    @property
    def classRegistry(self):
        return self._classRegistry

    @classRegistry.setter
    def classRegistry(self, value):
        raise PermissionError("readOnly attribute, see set_class_registry")

    @property
    def modsNames(self):
        return sorted(self._mods)

    @modsNames.setter
    def modsNames(self, value):
        raise PermissionError("readOnly attribute")

    @property
    def enabledModsNames(self):
        return list(self._loadedMods)

    @enabledModsNames.setter
    def enabledModsNames(self, value):
        raise PermissionError("readOnly attribute")

    ###methods###
    """check methods"""
    def check_modsDirectory_conformity(self):
        """
            method used for check the modsDirectory attribute conformity

                return:
                    bool
        """
        modsDirectoryIsConform = False

        if self.check_attribute_type_conformity(self.modsDirectory, str):
            modsDirectoryIsConform = True

        return modsDirectoryIsConform

    def check_logFilePath_conformity(self):
        """
            method used for check the logFilePath attribute conformity

                return:
                    bool
        """
        logFilePathIsConform = False

        if self.check_attribute_type_conformity(self.logFilePath, str):
            logFilePathIsConform = True

        return logFilePathIsConform

    def check_attributes_conformity(self):
        """
            method used for check the conformity of all attributes of the class

                return:
                    bool
        """
        attributesAreConform = False

        if MainClass.check_attributes_conformity(self):
            if self.check_modsDirectory_conformity() and self.check_logFilePath_conformity():
                attributesAreConform = True

        return attributesAreConform

    """set methods"""
    def set_class_registry(self, classRegistry: ClassRegistry):
        """
            method used for give the registry of the program to the mods: to do before enabling them

                return:
                    bool (False if the manager is locked, if a mod is already enabled or if the value is not a registry)
        """
        success = False

        if self.readOnly == False and self.enabledModsNames == [] and self.check_attribute_type_conformity(classRegistry, ClassRegistry):
            self._classRegistry = classRegistry
            success = True

        return success

    """mods methods"""
    def find_mods(self):
        """
            method used for find the mods of modsDirectory, nothing of their code is executed
            (the sheet of a mod already known is read again, except if it is enabled)

                return:
                    list(str) (names of the new mods)
        """
        newNames = []

        if self.readOnly == False:
            with self._managerLock:
                knownDirectories = {ModTool.get_authorization_name(mod.modDirectory): name for name, mod in self._mods.items()}

                for directory in ModTool.find_mods(self.modsDirectory):
                    knownName = knownDirectories.get(ModTool.get_authorization_name(directory))

                    if knownName is None:
                        try:
                            mod = Mod.__init_from_directory__(directory, readOnly=False)
                        except Exception:
                            # the files changed during the search
                            mod = None

                        if self.add_mod(mod):
                            newNames.append(mod.modName)

                    elif knownName not in self._loadedMods:
                        # read again: the name, the version or the required mods can be different
                        # (the mod stays in the list during the reading: another thread can use it)
                        mod = self._mods[knownName]
                        mod.reload()

                        if mod.modName != knownName:
                            del self._mods[knownName]
                            self._lastCrashes.pop(knownName, None)

                            if self.add_mod(mod):
                                newNames.append(mod.modName)

        return newNames

    def add_mod(self, mod: Mod):
        """
            method used for add a mod to the manager, it is not enabled
            (two mods can not have the same name: the second one is refused, and the refusal is an event)

                return:
                    bool (False if the manager is locked, if the mod is locked or if its name is empty or already used)
        """
        success = False

        if self.readOnly == False and self.check_attribute_type_conformity(mod, Mod) and mod.readOnly == False and mod.modName != "":
            with self._managerLock:
                if mod.modName not in self._mods:
                    self._mods[mod.modName] = mod
                    success = True
                elif self._mods[mod.modName] is not mod:
                    self.emit_mod_event("failedRegister", mod, "another mod has the same name")

        return success

    def remove_mod(self, name: str):
        """
            method used for remove a mod from the manager, its files and its authorization do not change

                return:
                    bool (False if the manager is locked, if the mod is unknown or if it is enabled)
        """
        success = False

        if self.readOnly == False:
            with self._managerLock:
                if self.get_mod(name) is not None and name not in self._loadedMods:
                    del self._mods[name]

                    # another mod can take the same name
                    self._lastCrashes.pop(name, None)
                    success = True

        return success

    def get_mod(self, name: str):
        """
            method used for get the informations of a mod: its sheet, its state, its authorization
            (the code of the user is not in this instance, see get_loaded_mod)

                return:
                    Mod (None if the mod is unknown)
        """
        mod = None

        if self.check_attribute_type_conformity(name, str):
            mod = self._mods.get(name)

        return mod

    def get_loaded_mod(self, name: str):
        """
            method used for get the instance of the class written by the user
            (an error in its methods is not blocked: use call_mod for call them)

                return:
                    daughter of Mod (None if the mod is not enabled)
        """
        loadedMod = None

        if self.check_attribute_type_conformity(name, str):
            loadedMod = self._loadedMods.get(name)

        return loadedMod

    def get_last_crash(self, name: str):
        """
            method used for get the last crash of a mod since the start of the program, a ModMonitor reads it
            (the event stays after a new start of the mod, compare it with the previous one for know if it is another crash)

                return:
                    ModCrashed (None if the mod did not crash)
        """
        lastCrash = None

        if self.check_attribute_type_conformity(name, str):
            lastCrash = self._lastCrashes.get(name)

        return lastCrash

    def get_unauthorized_mods(self):
        """
            method used for get the mods to show to the user: they are not authorized yet, or a file changed since

                return:
                    list(str) (names of the mods, in alphabetical order)
        """
        # lock: a ModMonitor can remove a mod at the same time
        with self._managerLock:
            return [name for name in self.modsNames if self._mods[name].is_authorized() == False]

    """order methods"""
    def get_required_mods(self, name: str):
        """
            method used for get all the mods required by a mod, and those required by them
            (the names are given even if the mods are not found)

                return:
                    list(str)
        """
        names = [name]

        # the list grows during the reading: the required mods of each new name are read too
        for requiringName in names:
            # get_mod: a ModMonitor can remove the mod at the same time
            mod = self.get_mod(requiringName)

            if mod is not None:
                for requiredName in mod.modRequiredMods:
                    if requiredName not in names:
                        names.append(requiredName)

        return names[1:]

    def get_enable_order(self, name: str):
        """
            method used for get the order in which the mods must be enabled: a mod is always after those that it requires

                example:
                    "garden" requires "weather" -> ["weather", "garden"]

                return:
                    list(str) ([] if a mod is not found, or if two mods require each other)
        """
        order = []

        # lock: a ModMonitor can remove a mod at the same time
        with self._managerLock:
            waitingNames = [*self.get_required_mods(name), name]
            isPossible = all(self.get_mod(waitingName) is not None for waitingName in waitingNames)

            while isPossible and waitingNames != []:
                readyNames = [waitingName for waitingName in waitingNames if all(requiredName in order for requiredName in self._mods[waitingName].modRequiredMods)]
                order.extend(readyNames)
                waitingNames = [waitingName for waitingName in waitingNames if waitingName not in readyNames]

                # each waiting mod waits for another one: they will never be ready
                if readyNames == []:
                    isPossible = False
                    order = []

        return order

    def get_enable_errors(self, name: str):
        """
            method used for know why a mod can not be enabled, for tell it to the user
            (the mods that it requires are checked too, nothing of their code is executed)

                return:
                    list(str) ([] if the mod can be enabled)
        """
        errors = []

        # lock: a ModMonitor can remove a mod at the same time
        with self._managerLock:
            if self.get_mod(name) is None:
                errors.append("the mod is not found")
            else:
                for checkedName in [*self.get_required_mods(name), name]:
                    if checkedName not in self._mods:
                        errors.append(f"required mod not found: {checkedName}")
                    elif checkedName not in self._loadedMods:
                        mod = self._mods[checkedName]

                        if ModTool.is_mod_conform(mod.modDirectory) == False:
                            errors.append(f"mod not conform: {checkedName}")
                        elif ModTool.is_senna_version_sufficient(mod.modSennaVersion) == False:
                            errors.append(f"mod which needs a more recent version of senna: {checkedName}")
                        elif mod.is_authorized() == False:
                            errors.append(f"mod not authorized: {checkedName}")

                if errors == [] and self.get_enable_order(name) == []:
                    errors.append("mods which require each other")

        return errors

    """authorization methods"""
    def authorize_mod(self, name: str, modChecksum: str = ""):
        """
            method used for keep the authorization of the user, call it only when the user accepted it
            (the mod is not enabled by the method, see enable_mod)
                - modChecksum: modChecksum of the mod when it was shown to the user, to give if a ModMonitor is used:
                  the monitor reads again the changed files, the user must never authorize files that he did not see
                - "": the files must be those read by the last find_mods

                return:
                    bool (False if the manager is locked, if the mod is unknown or if its files are not those shown to the user)
        """
        success = False

        if self.readOnly == False:
            # lock: a ModMonitor can read again the files of the mod at the same time
            with self._managerLock:
                mod = self.get_mod(name)

                if mod is None:
                    self.emit_mod_event("notFound", None)
                elif modChecksum in ("", mod.modChecksum) and mod.authorize():
                    self.emit_mod_event("authorized", mod)
                    success = True
                else:
                    self.emit_mod_event("failedAuthorize", mod)

        return success

    def revoke_mod_authorization(self, name: str):
        """
            method used for remove the authorization of a mod: it is disabled, with the mods which require it

                return:
                    bool (False if the manager is locked, if the mod is unknown or if it was not authorized)
        """
        success = False

        if self.readOnly == False:
            mod = self.get_mod(name)

            if mod is None:
                self.emit_mod_event("notFound", None)
            else:
                if name in self._loadedMods:
                    self.disable_mod(name)

                if mod.revoke_authorization():
                    self.emit_mod_event("authorizationRevoked", mod)
                    success = True

        return success

    """enable methods"""
    def enable_mods(self):
        """
            method used for enable all the mods at the start of the program, except:
                - the mods which are not authorized: an event tells it for each one
                - the mods disabled by the user, or crashed the last time

                return:
                    list(str) (names of the mods enabled by the method)
        """
        namesBefore = self.enabledModsNames

        if self.readOnly == False:
            with self._managerLock:
                for name in self.modsNames:
                    # get_mod: the on_event of the program can remove a mod during the work
                    mod = self.get_mod(name)

                    if mod is not None and name not in self._loadedMods:
                        if mod.is_authorized() == False:
                            self.emit_mod_event("notAuthorized", mod)
                        elif ModTool.is_mod_enabled_at_start(mod.modDirectory):
                            stoppedNames = [requiredName for requiredName in self.get_required_mods(name) if self.is_mod_stopped(requiredName)]

                            if stoppedNames == []:
                                self.enable_mod(name)
                            else:
                                self.emit_mod_event("failedEnable", mod, f"required mod disabled: {stoppedNames[0]}")

        return [name for name in self.enabledModsNames if name not in namesBefore]

    def is_mod_stopped(self, name: str):
        """
            method used by enable_mods for know if a required mod must stay disabled: the user disabled it, or it crashed the last time

                return:
                    bool (False if the mod is unknown or not authorized: enable_mod gives then the good error)
        """
        isStopped = False
        mod = self.get_mod(name)

        if mod is not None and name not in self._loadedMods and mod.is_authorized():
            isStopped = ModTool.is_mod_enabled_at_start(mod.modDirectory) == False

        return isStopped

    def enable_mod(self, name: str):
        """
            method used for enable a mod, after the mods that it requires: their code is loaded, then their on_enable is executed
            (the mod will also be enabled at the next starts of the program)

                return:
                    bool (False if the mod can not be enabled: an event tells why, see also get_enable_errors)
        """
        success = False

        if self.readOnly == False:
            with self._managerLock:
                mod = self.get_mod(name)

                if mod is None:
                    self.emit_mod_event("notFound", None)
                elif name in self._loadedMods:
                    self.emit_mod_event("failedEnable", mod, "the mod is already enabled")
                else:
                    errors = self.get_enable_errors(name)

                    if errors == []:
                        success = True

                        for orderedName in self.get_enable_order(name):
                            # after a failure, the next mods are not enabled: they require this one
                            if success and orderedName not in self._loadedMods:
                                # the on_event of the program can remove a mod during the work
                                success = self.get_mod(orderedName) is not None and self.load_mod(orderedName)

                                if success == False and orderedName != name:
                                    self.emit_mod_event("failedEnable", mod, f"required mod not enabled: {orderedName}")
                    elif mod.is_authorized() == False:
                        self.emit_mod_event("notAuthorized", mod)
                    else:
                        self.emit_mod_event("failedEnable", mod, errors[0])

        return success

    def load_mod(self, name: str):
        """
            method used by enable_mod for load the code of a mod and execute its on_enable: an error of the mod never leaves the method

                return:
                    bool (False if the mod is not enabled)
        """
        success = False
        mod = self._mods[name]

        # written before the execution of the code: if the mod stops the whole program, it is not enabled again at the next start
        ModTool.set_mod_enabled_at_start(mod.modDirectory, False)
        result = ModTool.load_mod_class(mod.modDirectory, Mod)

        if result["modClass"] is not None:
            try:
                loadedMod = result["modClass"].__init_from_directory__(mod.modDirectory, readOnly=False)

                # example: the user wrote an __init__ which does not call the one of Mod
                if self.check_attribute_type_conformity(loadedMod, Mod) == False or loadedMod.check_conformity() == False:
                    raise TypeError("the class of the mod does not give a conform instance of Mod")

                self._modsClasses[name] = {}
                self._loadedMods[name] = loadedMod
                loadedMod.set_class_registry(self._classRegistry, self._modsClasses[name])
                loadedMod.on_enable()
                success = True
            except KeyboardInterrupt:
                # it is the user who stops the program, not an error of the mod
                self.unload_mod(name, MOD_DISABLED)
                raise
            except BaseException as error:
                # BaseException: exit() in the code of a mod must not stop senna
                self.crash_mod(name, error, "enable")

            if success:
                self.set_state(name, MOD_ENABLED)
                ModTool.set_mod_enabled_at_start(mod.modDirectory, True)
                self.emit_mod_event("enabled", mod)
        elif result["errorName"] != "":
            # error in the file itself: its text is already in the log of the mod
            mod.set_mod_state(MOD_CRASHED)
            self.emit_mod_event("crashed", mod, modErrorName=result["errorName"], modAction="enable")
        else:
            self.emit_mod_event("failedEnable", mod, "the class of the mod is not found")

        return success

    """disable methods"""
    def disable_mods(self):
        """
            method used for disable all the mods at the end of the program: their on_disable is executed
            (they will be enabled again at the next start)

                return:
                    bool (False if the manager is locked)
        """
        success = False

        if self.readOnly == False:
            with self._managerLock:
                # the last mod enabled is the first disabled: it can use the previous ones until its end
                for name in reversed(self.enabledModsNames):
                    self.stop_mod(name)
                success = True

        return success

    def disable_mod(self, name: str):
        """
            method used for disable a mod, after the mods which require it
            (it stays disabled at the next starts of the program, until enable_mod)
            (the objects already created by the mod continue to exist: only a new start of the program removes everything)

                return:
                    bool (False if the manager is locked, if the mod is unknown or if it is not enabled)
        """
        success = False

        if self.readOnly == False:
            with self._managerLock:
                mod = self.get_mod(name)

                if mod is None:
                    self.emit_mod_event("notFound", None)
                elif name not in self._loadedMods:
                    self.emit_mod_event("failedDisable", mod, "the mod is not enabled")
                else:
                    self.stop_requiring_mods(name)
                    self.stop_mod(name)
                    ModTool.set_mod_enabled_at_start(mod.modDirectory, False)
                    success = True

        return success

    def stop_requiring_mods(self, name: str):
        """
            method used for disable the mods which require another one, before it
            (they will be enabled again at the next start, if the other one is)

                return:
                    None
        """
        for requiringName in reversed(self.enabledModsNames):
            if name in self.get_required_mods(requiringName) and requiringName != name:
                self.stop_mod(requiringName)

    def stop_mod(self, name: str):
        """
            method used by the disable methods for execute the on_disable of a mod and remove its classes
            (after an error in on_disable, the mod is disabled too)

                return:
                    None
        """
        # get: the on_event of the program can disable a mod during the work
        loadedMod = self._loadedMods.get(name)

        if loadedMod is not None:
            try:
                loadedMod.on_disable()
            except KeyboardInterrupt:
                raise
            except BaseException as error:
                self.crash_mod(name, error, "disable")

            # crash_mod already removed it
            if name in self._loadedMods:
                self.unload_mod(name, MOD_DISABLED)
                self.emit_mod_event("disabled", self._mods[name])

    def unload_mod(self, name: str, modState: str):
        """
            method used for forget the instance of a mod and remove its classes from the registry

                return:
                    None
        """
        self.set_state(name, modState)
        self._loadedMods.pop(name, None)
        self.remove_mod_classes(name)

    def set_state(self, name: str, modState: str):
        """
            method used for set the state of a mod, in its informations and in the instance of the user

                return:
                    None
        """
        self._mods[name].set_mod_state(modState)

        # _modState: the state must change even if the user locked the instance
        if name in self._loadedMods:
            self._loadedMods[name]._modState = modState

    def remove_mod_classes(self, name: str):
        """
            method used for remove the classes of a mod from the registry, the replaced classes come back
            (a locked registry keeps them until the next start of the program: a message tells it in the log)

                return:
                    bool (False if a class can not be removed)
        """
        success = True

        for className, modClass in self._modsClasses.pop(name, {}).items():
            # another mod can have replaced the class: its own one is not removed
            if self._classRegistry.modClasses.get(className) is modClass:
                if self._classRegistry.unregister_class(className):
                    # the class of another mod, replaced by this one, comes back
                    for otherClasses in self._modsClasses.values():
                        if className in otherClasses:
                            self._classRegistry.register_class(otherClasses[className], True)
                else:
                    success = False

        if success == False:
            self.write_log("the registry is locked: the classes of the mod stay until the next start", "WARNING")

        return success

    """crash methods"""
    def call_mod(self, name: str, methodName: str, *values):
        """
            method used for call a method of a mod: if it raises an error, senna continues and the mod is disabled
            (example: a graphical application can ask to each mod its pages)

                example:
                    pages = modManager.call_mod("weather", "get_pages")

                return:
                    value given by the method (None if the mod is not enabled, if it has not this method or if it crashed)
        """
        value = None
        loadedMod = self.get_loaded_mod(name)

        if self.readOnly == False and loadedMod is not None and self.check_attribute_type_conformity(methodName, str):
            try:
                method = getattr(loadedMod, methodName, None)

                if callable(method):
                    value = method(*values)
            except KeyboardInterrupt:
                raise
            except BaseException as error:
                self.crash_mod(name, error)

        return value

    def crash_mod(self, name: str, error: BaseException, modAction: str = ""):
        """
            method used when a mod raises an error: the mod is disabled, with the mods which require it, and an event tells it
            (the program can call it when it catches itself the error of a class of a mod)
            (the text of the error is only written in the log of the mod: it can contain private informations)
            (the mod stays disabled at the next starts of the program, until enable_mod)

                return:
                    bool (False if the manager is locked, if the mod is not enabled or if error is not an error)
        """
        success = False

        if self.readOnly == False and self.check_attribute_type_conformity(error, BaseException):
            with self._managerLock:
                mod = self.get_mod(name)

                # a mod which crashes before the end of its creation is not in the loaded mods
                if mod is not None and (name in self._loadedMods or modAction == "enable"):
                    ModTool.write_mod_log(mod.modDirectory, "".join(traceback.format_exception(error)), "ERROR")
                    self.stop_requiring_mods(name)

                    # last work of the mod: it can stop its threads. If on_disable is the error, it is not executed twice
                    if name in self._loadedMods and modAction != "disable":
                        try:
                            self._loadedMods[name].on_disable()
                        except KeyboardInterrupt:
                            raise
                        except BaseException as disableError:
                            ModTool.write_mod_log(mod.modDirectory, "".join(traceback.format_exception(disableError)), "ERROR")

                    self.unload_mod(name, MOD_CRASHED)
                    ModTool.set_mod_enabled_at_start(mod.modDirectory, False)
                    self.emit_mod_event("crashed", mod, modErrorName=type(error).__name__, modAction=modAction)
                    success = True

        return success

    """methods written by the user in its daughter"""
    def on_event(self, event: Event):
        """
            method called for each event and each error of the mods: written again for react to them (warn the user, ask an authorization...)

                example:
                    class MyModManager(ModManager):
                        def on_event(self, event):
                            if isinstance(event, ModCrashed):
                                print(event.targetModName)

                return:
                    None
        """
        pass

    """event methods"""
    def get_event_classes(self):
        """
            method used for get the classes of the events of the manager
            (imported here and not at the beginning of the file: they are loaded only if the program uses mods)

                return:
                    dict ({name of the operation: class of the event})
        """
        from classes.events.modEvents.modOperationEvents.modAuthorizationRevoked import ModAuthorizationRevoked
        from classes.events.modEvents.modOperationEvents.modAuthorized import ModAuthorized
        from classes.events.modEvents.modOperationEvents.modCrashed import ModCrashed
        from classes.events.modEvents.modOperationEvents.modDisabled import ModDisabled
        from classes.events.modEvents.modOperationEvents.modEnabled import ModEnabled
        from classes.events.errors.modErrors.modOperationErrors.failedAuthorizeMod import FailedAuthorizeMod
        from classes.events.errors.modErrors.modOperationErrors.failedDisableMod import FailedDisableMod
        from classes.events.errors.modErrors.modOperationErrors.failedEnableMod import FailedEnableMod
        from classes.events.errors.modErrors.modOperationErrors.modNotAuthorized import ModNotAuthorized
        from classes.events.errors.modErrors.modOperationErrors.modNotFound import ModNotFound
        from classes.events.errors.modErrors.modStorageErrors.failedRegisterMod import FailedRegisterMod

        return {
            "authorized": ModAuthorized,
            "authorizationRevoked": ModAuthorizationRevoked,
            "enabled": ModEnabled,
            "disabled": ModDisabled,
            "crashed": ModCrashed,
            "notFound": ModNotFound,
            "notAuthorized": ModNotAuthorized,
            "failedAuthorize": FailedAuthorizeMod,
            "failedEnable": FailedEnableMod,
            "failedDisable": FailedDisableMod,
            "failedRegister": FailedRegisterMod
        }

    def get_event_text(self, event: Event):
        """
            method used for get the text of an event written in the log

                return:
                    str
        """
        text = event.event

        if event.targetModName != "":
            text = f"{text}: {event.targetModName}"

        if event.subEvent != "":
            text = f"{text} ({event.subEvent})"

        return text

    def get_event_log_level(self, event: Event):
        """
            method used for get the level of an event in the log

                return:
                    str (see LOG_LEVELS)
        """
        level = BASIC_LOG_LEVEL

        if self.check_attribute_type_conformity(event, Error) or self.check_attribute_type_conformity(event, self.get_event_classes()["crashed"]):
            level = "ERROR"

        return level

    def emit_event(self, event: Event):
        """
            method used for write an event in the log, then give it to on_event
            (an error in on_event never stops the manager: it is only written in the log)

                return:
                    bool (False if on_event failed)
        """
        success = False
        self.write_log(self.get_event_text(event), self.get_event_log_level(event))

        try:
            self.on_event(event)
            success = True
        except Exception as error:
            self.write_log(f"on_event failed: {type(error).__name__}", "ERROR")

        return success

    def emit_mod_event(self, operation: str, mod: Mod, subEvent: str = "", **values):
        """
            method used for create an event about a mod and emit it
            (operation: key of get_event_classes, example: "enabled")
            (mod: None if the mod is unknown)

                return:
                    bool
        """
        event = self.get_event_classes()[operation](subEvent=subEvent, sourceName=self.sourceName, readOnly=False, **values)

        if mod is not None:
            event.set_target_from_mod(mod)

        # kept before on_event: the program can already ask it
        if operation == "crashed":
            self._lastCrashes[mod.modName] = event

        return self.emit_event(event)

    """log methods"""
    def write_log(self, message: str, level: str = BASIC_LOG_LEVEL):
        """
            method used for write a message in the log of the manager
            (the folder of the log is created if it does not exist, and a log too big becomes an archive)

                return:
                    bool (False if the manager has no log, or if the log can not be written)
        """
        success = False

        if self.logFilePath != "":
            with self._managerLock:
                if LogFileTool.is_log_rotation_needed(self.logFilePath, MAX_LOG_SIZE):
                    LogFileTool.rotate_log_file(self.logFilePath)

                success = LogFileTool.append_log_entry(self.logFilePath, message, level, self.className)

                if success == False:
                    if FolderTool.create_folder(os.path.dirname(self.logFilePath), createParents=True):
                        success = LogFileTool.append_log_entry(self.logFilePath, message, level, self.className)

        return success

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
                for key in ["modsDirectory", "logFilePath"]:
                    if key in updateData.keys():
                        setattr(self, key, updateData[key])
                        success = True

                # the mother updates its own attributes
                if MainClass.update(self, updateData):
                    success = True

        return success

    """trans type methods"""
    def to_dict(self, excludeChecksum: bool = False):
        """
            method used for trans type the class in dict
            (the mods are not given: find_mods finds them again)

                return:
                    dict ({} if the class is not conform)
        """
        superData = False
        data = {}

        if self.check_conformity():
            superData = MainClass.to_dict(self, excludeChecksum)

            if self.check_attribute_type_conformity(superData, dict):
                data = {
                    'modsDirectory': self.modsDirectory,
                    'logFilePath': self.logFilePath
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
                    self.modsDirectory = data['modsDirectory']
                    self.logFilePath = data['logFilePath']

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
                modsDirectory: {self.modsDirectory}\n\
                logFilePath: {self.logFilePath}\n\
                modsNames: {self.modsNames}\n\
                enabledModsNames: {self.enabledModsNames}\n")
        else:
            return NOT_CONFORM_TEXT
