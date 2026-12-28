"""core imports"""
from globalValues import BASIC_LOG_LEVEL
from globalValues import BASIC_MOD_SENNA_VERSION
from globalValues import BASIC_MOD_START_FILE
from globalValues import BASIC_MOD_VERSION
from globalValues import MAX_APPLICATION_DESCRIPTION_LENGTH
from globalValues import MOD_DISABLED
from globalValues import MOD_STATES
from classes.mainClass import *
from classes.registries.classRegistry import ClassRegistry
from classes.tools.applicationTools.applicationTool import ApplicationTool
from classes.tools.folderTools.folderTool import FolderTool
from classes.tools.modTools.modTool import ModTool

"""basic values"""
BASIC_DESCRIPTION = "instance of mod"
BASIC_CLASS_DESCRIPTION = "class mother of all the mods of senna"

class Mod(MainClass):
    """
        class mother of all the mods of senna: a mod completes or modifies a program of senna, from the inside:

            the class is used in two places:
                in the file of the user (example: mods/weather/main.py): its daughter contains the code of the mod
                in senna: it describes the mod before its authorization (the code of the user is not loaded)

            example of mod, the file main.py of the user:
                from classes.events.event import Event
                from classes.mods.mod import Mod

                class RainDetected(Event):
                    pass

                class WeatherMod(Mod):
                    def on_enable(self):
                        self.register_class(RainDetected)
                        self.write_log("the weather is ready")

                    def on_disable(self):
                        self.write_log("goodbye")

            example of mod which modifies a class of senna: the new class is a daughter of the replaced one, with the same name
                from classes.systems.systemComponents.systemStockages.ram import Ram as SennaRam

                class Ram(SennaRam):
                    ...

                in on_enable: self.register_class(Ram, replaceClass=True)
                (senna uses the new class where it searches its classes in the ClassRegistry)

            a mod works in the program of senna: an endless loop in on_enable blocks senna, use an Application for a long or risky work
            (the sheet of the mod and its authorization are described in ModTool, its start and its end in ModManager)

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

                modDirectory: str
                modName: str
                modVersion: str
                modAuthor: str
                modDescription: str
                modStartFile: str
                modSennaVersion: str
                modRequiredMods: list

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

                mod informations (values of the sheet, see ModTool):
                    modDirectory: folder of the mod (str) (readonly)
                    modName: name of the mod, the other mods use it for require this one (str)
                    modVersion: version of the mod (str)
                    modAuthor: author of the mod (str)
                    modDescription: what the mod does (str)
                    modStartFile: python file loaded, from the folder of the mod (str)
                    modSennaVersion: minimum version of senna asked by the mod (str)
                    modRequiredMods: names of the mods which must be enabled before this one (list(str))
                    modChecksum: fingerprint of the files of the mod when the class was created or reloaded, "" if a file can not be read (str) (readonly)
                    modState: state of the mod: disabled, enabled or crashed (str) (readonly)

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
                    get_restored_attributes_names: method used for get the names of the attributes which are not given to the __init__ by __init_from_dict__ (return: list(str))
                    __init_from_directory__: method used for initialize the class from the folder of a mod: its sheet is read, its code is not executed (return: instance of the class which calls the method (ValueError if the mod is not conform, see get_mod_errors of the ModTool))
                    __init_from_dict__: method used for initialize the class from a dict, written in MainClass (return: Mod)
                    __init_from_json__: method used for initialize the class from json value, written in MainClass (return: Mod)
                    __init_from_bytes__: method used for initialize the class from bytes value, written in MainClass (return: Mod)

                check methods:
                    check_modDirectory_conformity: method used for check the conformity of the modDirectory attribute (return: bool)
                    check_modName_conformity: method used for check the conformity of the modName attribute (return: bool)
                    check_modVersion_conformity: method used for check the conformity of the modVersion attribute (return: bool)
                    check_modAuthor_conformity: method used for check the conformity of the modAuthor attribute (return: bool)
                    check_modDescription_conformity: method used for check the conformity of the modDescription attribute (return: bool)
                    check_modStartFile_conformity: method used for check the conformity of the modStartFile attribute (return: bool)
                    check_modSennaVersion_conformity: method used for check the conformity of the modSennaVersion attribute (return: bool)
                    check_modRequiredMods_conformity: method used for check the conformity of the modRequiredMods attribute (return: bool)
                    check_modChecksum_conformity: method used for check the conformity of the modChecksum attribute (return: bool)
                    check_modState_conformity: method used for check the conformity of the modState attribute (return: bool)
                    check_attributes_conformity: method used for check the conformity of all attributes of the class (return: bool)

                set methods:
                    set_mod_state: method used by the ModManager for set the state of the mod (return: bool (False if the class is locked or if the state is unknown))
                    set_class_registry: method used by the ModManager for give to the mod the registry of the program, before on_enable (return: None)

                methods written by the user in its daughter:
                    on_enable: work of the mod when it is enabled, written again by the user in its daughter: add its classes, prepare its files... (return: None)
                    on_disable: work of the mod when it is disabled, written again by the user in its daughter: save a file, stop its threads... (return: None)

                methods used in the code of the mod:
                    register_class: method used for add a class in the registry of the program, it is removed when the mod is disabled (return: bool (False if the mod is not enabled by a ModManager or if the registry refuses the class))
                    get_class: method used for get a class from its name, even if it was added or replaced by another mod (return: class (None if the mod is not enabled by a ModManager or if the name is unknown))
                    write_log: method used for write a message in the log of the mod: data/mod.log (return: bool (False if the log can not be written))
                    get_data_path: method used for get the path of a file in the data folder: the only folder where the mod can write (return: str ("" if the mod has no folder or if the name is not a text))

                sheet methods:
                    get_sheet: method used for get the values of the sheet from the class (return: dict)
                    save_sheet: method used for write the values of the class in the sheet of the mod (return: bool (False if the class is locked, if a value is not conform or if the file can not be written))
                    reload: method used for read again the sheet and the content of the mod, when its files changed (return: bool (False if the class is locked or if the mod is not conform anymore))

                authorization methods:
                    is_authorized: method used for know if the exact content of the mod is authorized by the user (return: bool)
                    authorize: method used for keep the authorization of the user, call it only when the user accepted it (return: bool)
                    revoke_authorization: method used for remove the authorization: the mod can not be enabled again (return: bool (False if the class is locked or if the mod was not authorized))

                restore methods:
                    restore_informations: method used for restore the saved informations of the class, called by __init_from_dict__ after its creation (return: bool)

                update methods:
                    update: method used for update the class from a dict: the keys are the names of the attributes, the unknown keys are ignored (return: bool)

                trans type methods:
                    to_dict: method used for trans type the class in dict (return: dict ({} if the class is not conform))
                    from_dict: method used for set the class from dict, the class does not change if a data is bad (return: bool)

                base methods:
                    __str__: method used for get the text of the class (return: str (NOT_CONFORM_TEXT if the class is not conform))
    """

    def __init__(self, modDirectory: str = "", modName: str = "", modVersion: str = BASIC_MOD_VERSION, modAuthor: str = "", modDescription: str = "", modStartFile: str = BASIC_MOD_START_FILE, modSennaVersion: str = BASIC_MOD_SENNA_VERSION, modRequiredMods: list = None, id: int = 0, readOnly: bool = True, classType: str = "Mod", description: str = BASIC_DESCRIPTION, extraData: dict = None, classId: int = 0, classLevel: int = 0, classCode: int = 0, className: str = "Mod", isActive: bool = True, instanceVersion: int = 1, classDescription: str = BASIC_CLASS_DESCRIPTION, tags: list = None, sourceName: str = BASIC_SOURCE_NAME, timeToLive: int = 0, priority: int = 0):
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
            if modRequiredMods is None:
                modRequiredMods = []

            if self.check_attribute_type_conformity(modDirectory, str):
                if ApplicationTool.check_text_conformity(modName):
                    if ApplicationTool.check_text_conformity(modVersion):
                        if ApplicationTool.check_text_conformity(modAuthor):
                            if ApplicationTool.check_text_conformity(modDescription, MAX_APPLICATION_DESCRIPTION_LENGTH):
                                if ModTool.check_start_file_conformity(modStartFile):
                                    if ModTool.check_version_conformity(modSennaVersion):
                                        if ModTool.check_required_mods_conformity(modRequiredMods):
                                            self._modName = modName
                                            self._modVersion = modVersion
                                            self._modAuthor = modAuthor
                                            self._modDescription = modDescription
                                            self._modStartFile = modStartFile
                                            self._modSennaVersion = modSennaVersion
                                            self._modRequiredMods = modRequiredMods.copy()
                                            self._modDirectory = FolderTool.get_folder_path(modDirectory)
                                            self._modState = MOD_DISABLED
                                            self._modChecksum = ""

                                            if modDirectory != "":
                                                self._modChecksum = ModTool.get_mod_checksum(modDirectory)

                                            # given by the ModManager when the mod is enabled, see set_class_registry
                                            self._classRegistry = None
                                            self._modClasses = {}
                                        else:
                                            raise TypeError("modRequiredMods must be a list of names of mods, without duplicate")
                                    else:
                                        raise TypeError("modSennaVersion must be numbers separated by dots")
                                else:
                                    raise TypeError("modStartFile must be a python file inside the folder of the mod")
                            else:
                                raise TypeError("modDescription must be a text on one line")
                        else:
                            raise TypeError("modAuthor must be a short text on one line")
                    else:
                        raise TypeError("modVersion must be a short text on one line")
                else:
                    raise TypeError("modName must be a short text on one line")
            else:
                raise TypeError("modDirectory must be str")

        except Exception as error:
            raise error

    ###static methods###
    @staticmethod
    def get_restored_attributes_names():
        """
            method used for get the names of the attributes which are not given to the __init__ by __init_from_dict__
            (the files of the mod are not read again: restore_informations sets the informations saved)

                return:
                    list(str)
        """
        return ["modDirectory"]

    @classmethod
    def __init_from_directory__(cls, modDirectory: str, readOnly: bool = True):
        """
            method used for initialize the class from the folder of a mod: its sheet is read, its code is not executed
            (cls is the class which calls the method: a daughter gives its own type)

                return:
                    instance of the class which calls the method (ValueError if the mod is not conform, see get_mod_errors of the ModTool)
        """
        sheet = ModTool.read_mod_sheet(modDirectory)

        if sheet == {}:
            raise ValueError("the folder does not contain a conform mod")

        return cls(modDirectory=modDirectory,
                   modName=sheet["name"],
                   modVersion=sheet["version"],
                   modAuthor=sheet["author"],
                   modDescription=sheet["description"],
                   modStartFile=sheet["startFile"],
                   modSennaVersion=sheet["sennaVersion"],
                   modRequiredMods=sheet["requiredMods"],
                   readOnly=readOnly)

    ###Properties###
    @property
    def modDirectory(self):
        return self._modDirectory

    @modDirectory.setter
    def modDirectory(self, value):
        raise PermissionError("readOnly attribute")

    @property
    def modName(self):
        return self._modName

    @modName.setter
    def modName(self, value):
        if self.readOnly == False:
            if ApplicationTool.check_text_conformity(value):
                self._modName = value
                self.update_update_informations()
            else:
                raise TypeError("modName must be a short text on one line")
        else:
            raise PermissionError("readOnly class")

    @property
    def modVersion(self):
        return self._modVersion

    @modVersion.setter
    def modVersion(self, value):
        if self.readOnly == False:
            if ApplicationTool.check_text_conformity(value):
                self._modVersion = value
                self.update_update_informations()
            else:
                raise TypeError("modVersion must be a short text on one line")
        else:
            raise PermissionError("readOnly class")

    @property
    def modAuthor(self):
        return self._modAuthor

    @modAuthor.setter
    def modAuthor(self, value):
        if self.readOnly == False:
            if ApplicationTool.check_text_conformity(value):
                self._modAuthor = value
                self.update_update_informations()
            else:
                raise TypeError("modAuthor must be a short text on one line")
        else:
            raise PermissionError("readOnly class")

    @property
    def modDescription(self):
        return self._modDescription

    @modDescription.setter
    def modDescription(self, value):
        if self.readOnly == False:
            if ApplicationTool.check_text_conformity(value, MAX_APPLICATION_DESCRIPTION_LENGTH):
                self._modDescription = value
                self.update_update_informations()
            else:
                raise TypeError("modDescription must be a text on one line")
        else:
            raise PermissionError("readOnly class")

    @property
    def modStartFile(self):
        return self._modStartFile

    @modStartFile.setter
    def modStartFile(self, value):
        if self.readOnly == False:
            if ModTool.check_start_file_conformity(value):
                self._modStartFile = value
                self.update_update_informations()
            else:
                raise TypeError("modStartFile must be a python file inside the folder of the mod")
        else:
            raise PermissionError("readOnly class")

    @property
    def modSennaVersion(self):
        return self._modSennaVersion

    @modSennaVersion.setter
    def modSennaVersion(self, value):
        if self.readOnly == False:
            if ModTool.check_version_conformity(value):
                self._modSennaVersion = value
                self.update_update_informations()
            else:
                raise TypeError("modSennaVersion must be numbers separated by dots")
        else:
            raise PermissionError("readOnly class")

    @property
    def modRequiredMods(self):
        # copy: the list can not be modified from the outside
        return self._modRequiredMods.copy()

    @modRequiredMods.setter
    def modRequiredMods(self, value):
        if self.readOnly == False:
            if ModTool.check_required_mods_conformity(value):
                self._modRequiredMods = value.copy()
                self.update_update_informations()
            else:
                raise TypeError("modRequiredMods must be a list of names of mods, without duplicate")
        else:
            raise PermissionError("readOnly class")

    @property
    def modChecksum(self):
        return self._modChecksum

    @modChecksum.setter
    def modChecksum(self, value):
        raise PermissionError("readOnly attribute")

    @property
    def modState(self):
        return self._modState

    @modState.setter
    def modState(self, value):
        raise PermissionError("readOnly attribute")

    ###methods###
    """check methods"""
    def check_modDirectory_conformity(self):
        """
            method used for check the modDirectory attribute conformity

                return:
                    bool
        """
        modDirectoryIsConform = False

        if self.check_attribute_type_conformity(self.modDirectory, str):
            modDirectoryIsConform = True

        return modDirectoryIsConform

    def check_modName_conformity(self):
        """
            method used for check the modName attribute conformity

                return:
                    bool
        """
        modNameIsConform = False

        if ApplicationTool.check_text_conformity(self.modName):
            modNameIsConform = True

        return modNameIsConform

    def check_modVersion_conformity(self):
        """
            method used for check the modVersion attribute conformity

                return:
                    bool
        """
        modVersionIsConform = False

        if ApplicationTool.check_text_conformity(self.modVersion):
            modVersionIsConform = True

        return modVersionIsConform

    def check_modAuthor_conformity(self):
        """
            method used for check the modAuthor attribute conformity

                return:
                    bool
        """
        modAuthorIsConform = False

        if ApplicationTool.check_text_conformity(self.modAuthor):
            modAuthorIsConform = True

        return modAuthorIsConform

    def check_modDescription_conformity(self):
        """
            method used for check the modDescription attribute conformity

                return:
                    bool
        """
        modDescriptionIsConform = False

        if ApplicationTool.check_text_conformity(self.modDescription, MAX_APPLICATION_DESCRIPTION_LENGTH):
            modDescriptionIsConform = True

        return modDescriptionIsConform

    def check_modStartFile_conformity(self):
        """
            method used for check the modStartFile attribute conformity

                return:
                    bool
        """
        modStartFileIsConform = False

        if ModTool.check_start_file_conformity(self.modStartFile):
            modStartFileIsConform = True

        return modStartFileIsConform

    def check_modSennaVersion_conformity(self):
        """
            method used for check the modSennaVersion attribute conformity

                return:
                    bool
        """
        modSennaVersionIsConform = False

        if ModTool.check_version_conformity(self.modSennaVersion):
            modSennaVersionIsConform = True

        return modSennaVersionIsConform

    def check_modRequiredMods_conformity(self):
        """
            method used for check the modRequiredMods attribute conformity

                return:
                    bool
        """
        modRequiredModsIsConform = False

        if ModTool.check_required_mods_conformity(self._modRequiredMods):
            modRequiredModsIsConform = True

        return modRequiredModsIsConform

    def check_modChecksum_conformity(self):
        """
            method used for check the modChecksum attribute conformity

                return:
                    bool
        """
        modChecksumIsConform = False

        if self.check_attribute_type_conformity(self.modChecksum, str):
            modChecksumIsConform = True

        return modChecksumIsConform

    def check_modState_conformity(self):
        """
            method used for check the modState attribute conformity

                return:
                    bool
        """
        modStateIsConform = False

        if self.modState in MOD_STATES:
            modStateIsConform = True

        return modStateIsConform

    def check_attributes_conformity(self):
        """
            method used for check the conformity of all attributes of the class

                return:
                    bool
        """
        attributesAreConform = False

        if MainClass.check_attributes_conformity(self):
            if (self.check_modDirectory_conformity() and self.check_modName_conformity()
                    and self.check_modVersion_conformity() and self.check_modAuthor_conformity()
                    and self.check_modDescription_conformity() and self.check_modStartFile_conformity()
                    and self.check_modSennaVersion_conformity() and self.check_modRequiredMods_conformity()
                    and self.check_modChecksum_conformity() and self.check_modState_conformity()):
                attributesAreConform = True

        return attributesAreConform

    """set methods"""
    def set_mod_state(self, modState: str):
        """
            method used by the ModManager for set the state of the mod
            (it only changes the information: enable_mod and disable_mod of the ModManager do the work)

                return:
                    bool (False if the class is locked or if the state is unknown)
        """
        success = False

        if self.readOnly == False and modState in MOD_STATES:
            self._modState = modState
            self.update_update_informations()
            success = True

        return success

    def set_class_registry(self, classRegistry: ClassRegistry, modClasses: dict):
        """
            method used by the ModManager for give to the mod the registry of the program, before on_enable
            (modClasses: dict kept by the ModManager, register_class writes in it the classes to remove when the mod is disabled)

                return:
                    None
        """
        self._classRegistry = classRegistry
        self._modClasses = modClasses

    """methods written by the user in its daughter"""
    def on_enable(self):
        """
            work of the mod when it is enabled, written again by the user in its daughter: add its classes, prepare its files...
            (senna waits for the end of the method: a long work must be done in a thread or in an Application)

                return:
                    None
        """
        pass

    def on_disable(self):
        """
            work of the mod when it is disabled, written again by the user in its daughter: save a file, stop its threads...
            (also executed when the mod crashed: a part of on_enable may not be done)

                return:
                    None
        """
        pass

    """methods used in the code of the mod"""
    def register_class(self, modClass: type, replaceClass: bool = False):
        """
            method used for add a class in the registry of the program, it is removed when the mod is disabled
            (replaceClass: True for replace a class of senna by its daughter, see register_class of the ClassRegistry)

                return:
                    bool (False if the mod is not enabled by a ModManager or if the registry refuses the class)
        """
        success = False

        if self._classRegistry is not None and self._classRegistry.register_class(modClass, replaceClass):
            self._modClasses[self._classRegistry.get_registry_name(modClass.__name__)] = modClass
            success = True

        return success

    def get_class(self, name: str):
        """
            method used for get a class from its name, even if it was added or replaced by another mod

                return:
                    class (None if the mod is not enabled by a ModManager or if the name is unknown)
        """
        foundClass = None

        if self._classRegistry is not None:
            foundClass = self._classRegistry.get_class(name)

        return foundClass

    def write_log(self, message: str, level: str = BASIC_LOG_LEVEL):
        """
            method used for write a message in the log of the mod: data/mod.log

                return:
                    bool (False if the log can not be written)
        """
        return ModTool.write_mod_log(self.modDirectory, message, level)

    def get_data_path(self, fileName: str):
        """
            method used for get the path of a file in the data folder: the only folder where the mod can write
            (a file written elsewhere in the folder of the mod would remove its authorization)

                return:
                    str ("" if the mod has no folder or if the name is not a text)
        """
        return ModTool.get_mod_file_path(self.modDirectory, fileName)

    """sheet methods"""
    def get_sheet(self):
        """
            method used for get the values of the sheet from the class

                return:
                    dict
        """
        return {
            "name": self.modName,
            "version": self.modVersion,
            "author": self.modAuthor,
            "description": self.modDescription,
            "startFile": self.modStartFile,
            "sennaVersion": self.modSennaVersion,
            "requiredMods": self.modRequiredMods
        }

    def save_sheet(self):
        """
            method used for write the values of the class in the sheet of the mod
            (the content of the mod changes: the user must authorize it again)

                return:
                    bool (False if the class is locked, if a value is not conform or if the file can not be written)
        """
        success = False

        if self.readOnly == False and ModTool.write_mod_sheet(self.modDirectory, self.get_sheet()):
            self._modChecksum = ModTool.get_mod_checksum(self.modDirectory)
            self.update_update_informations()
            success = True

        return success

    def reload(self):
        """
            method used for read again the sheet and the content of the mod, when its files changed
            (the code already executed does not change: disable the mod and enable it again)

                return:
                    bool (False if the class is locked or if the mod is not conform anymore)
        """
        success = False

        if self.readOnly == False:
            sheet = ModTool.read_mod_sheet(self.modDirectory)

            if sheet != {}:
                self._modName = sheet["name"]
                self._modVersion = sheet["version"]
                self._modAuthor = sheet["author"]
                self._modDescription = sheet["description"]
                self._modStartFile = sheet["startFile"]
                self._modSennaVersion = sheet["sennaVersion"]
                self._modRequiredMods = sheet["requiredMods"]
                self._modChecksum = ModTool.get_mod_checksum(self.modDirectory)
                self.update_update_informations()
                success = True

        return success

    """authorization methods"""
    def is_authorized(self):
        """
            method used for know if the exact content of the mod is authorized by the user

                return:
                    bool
        """
        return ModTool.is_mod_authorized(self.modDirectory)

    def authorize(self):
        """
            method used for keep the authorization of the user, call it only when the user accepted it
            (refused if a file changed since the class was created: the user must see the new content before, see reload)

                return:
                    bool
        """
        success = False

        if self.readOnly == False:
            success = ModTool.authorize_mod(self.modDirectory, self.modChecksum)

        return success

    def revoke_authorization(self):
        """
            method used for remove the authorization: the mod can not be enabled again
            (a mod already enabled continues: use revoke_mod_authorization of the ModManager for disable it too)

                return:
                    bool (False if the class is locked or if the mod was not authorized)
        """
        success = False

        if self.readOnly == False:
            success = ModTool.revoke_mod_authorization(self.modDirectory)

        return success

    """restore methods"""
    def restore_informations(self, data: dict):
        """
            method used for restore the saved informations of the class, called by __init_from_dict__ after its creation
            (the files of the mod are not read: reload searches the current informations)

                return:
                    bool
        """
        for key in ("modDirectory", "modChecksum"):
            if self.check_attribute_type_conformity(data[key], str) == False:
                raise TypeError(f"{key} must be str")

        if data["modState"] not in MOD_STATES:
            raise ValueError("modState must be one of MOD_STATES")

        self._modDirectory = data["modDirectory"]
        self._modChecksum = data["modChecksum"]
        self._modState = data["modState"]

        return True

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
                for key in ["modName", "modVersion", "modAuthor", "modDescription", "modStartFile", "modSennaVersion", "modRequiredMods"]:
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
            (the registry and the classes of the mod are not given: they only exist in the current program)

                return:
                    dict ({} if the class is not conform)
        """
        superData = False
        data = {}

        if self.check_conformity():
            superData = MainClass.to_dict(self, excludeChecksum)

            if self.check_attribute_type_conformity(superData, dict):
                data = {
                    'modDirectory': self.modDirectory,
                    'modName': self.modName,
                    'modVersion': self.modVersion,
                    'modAuthor': self.modAuthor,
                    'modDescription': self.modDescription,
                    'modStartFile': self.modStartFile,
                    'modSennaVersion': self.modSennaVersion,
                    'modRequiredMods': self.modRequiredMods,
                    'modChecksum': self.modChecksum,
                    'modState': self.modState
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
                    self.modName = data['modName']
                    self.modVersion = data['modVersion']
                    self.modAuthor = data['modAuthor']
                    self.modDescription = data['modDescription']
                    self.modStartFile = data['modStartFile']
                    self.modSennaVersion = data['modSennaVersion']
                    self.modRequiredMods = data['modRequiredMods']
                    self.restore_informations(data)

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
                modDirectory: {self.modDirectory}\n\
                modName: {self.modName}\n\
                modVersion: {self.modVersion}\n\
                modAuthor: {self.modAuthor}\n\
                modDescription: {self.modDescription}\n\
                modStartFile: {self.modStartFile}\n\
                modSennaVersion: {self.modSennaVersion}\n\
                modRequiredMods: {self.modRequiredMods}\n\
                modChecksum: {self.modChecksum}\n\
                modState: {self.modState}\n")
        else:
            return NOT_CONFORM_TEXT
