"""extra import"""
import hashlib
import importlib
import importlib.machinery
import inspect
import os
import sys
import threading
import traceback
import types

"""core imports"""
from globalValues import APPLICATION_DATA_FOLDER_NAME
from globalValues import BASIC_LOG_LEVEL
from globalValues import BASIC_MOD_SENNA_VERSION
from globalValues import BASIC_MOD_START_FILE
from globalValues import BASIC_MOD_VERSION
from globalValues import CLASS_FILE_EXTENSION
from globalValues import MAX_APPLICATION_DESCRIPTION_LENGTH
from globalValues import MAX_APPLICATION_SHEET_SIZE
from globalValues import MAX_APPLICATION_TEXT_LENGTH
from globalValues import MAX_LOG_SIZE
from globalValues import MAX_REQUIRED_MODS
from globalValues import MOD_AUTHORIZATIONS_FILE_NAME
from globalValues import MOD_LOG_FILE_NAME
from globalValues import MOD_MODULE_PREFIX
from globalValues import MOD_SHEET_FILE_NAME
from globalValues import SENNA_USER_FOLDER_NAME
from globalValues import SENNA_VERSION
from classes.tools.tool import *
from classes.tools.applicationTools.applicationTool import ApplicationTool
from classes.tools.fileTools.fileTool import FileTool
from classes.tools.fileTools.jsonFileTool import JsonFileTool
from classes.tools.fileTools.logFileTools.logFileTool import LogFileTool
from classes.tools.folderTools.folderTool import FolderTool

"""basic values"""
BASIC_DESCRIPTION = "instance of mod tool"
BASIC_CLASS_DESCRIPTION = "class contained all basic information/functinality of a mod tool"

class ModTool(Tool):
    """
        class contained all basic information/functionality of a mod tool: find, check, authorize and load the mods:

            folder of a mod:
                mods/
                    weather/
                        mod.json    (sheet of the mod)
                        main.py     (class of the user, daughter of Mod)
                        data/       (files written by the mod: created at its first message)

            example of sheet, only the name is mandatory:
                {
                    "name": "weather",
                    "version": "1.0.0",
                    "author": "tetrew",
                    "description": "add the weather to senna",
                    "startFile": "main.py",
                    "sennaVersion": "1.0.0",
                    "requiredMods": ["garden"]
                }

                sennaVersion: minimum version of senna asked by the mod
                requiredMods: names of the mods which must be enabled before this one

            authorization of a mod:
                a mod is python code executed in senna: it can do all that senna can do, the user must authorize it before its first start
                    - the authorization is given for the exact content of the folder: if a file changes, senna asks again
                    - only the data folder can change freely: its python files can not be imported
                    - the links (symlink, junction) are refused: the content could be changed elsewhere
                    - the authorizations are kept in the folder of the user, outside of the mods

            import of another file of the mod, always with a dot:
                from .helper import HELP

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
                    toolType: category/type of the tool (str: modTool)
                    toolName: name of the tool (str: ModTool)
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

            attributes shared by all the instances:
                authorizationsPath: path of the file which keeps the authorizations, see set_authorizations_path (str ("": file in the folder of the user))
                authorizationsLock: lock of this file, for the threads of the program (threading.RLock)

            methods:
                __init__: init of the class, raise an error if a value is not conform

                static methods:
                    check methods:
                        check_attribute_type_conformity: method used for check if an attribute has the awaited type (return: bool)
                        check_version_conformity: method used for check if a value can be a version of senna: numbers separated by dots (return: bool)
                        check_start_file_conformity: method used for check if a value can be the file loaded: a python file inside the folder of the mod, outside of its data (return: bool)
                        check_required_mods_conformity: method used for check if a value can be the list of the mods required by a mod: their names, without duplicate (return: bool ([] is conform))
                        check_sheet_conformity: method used for check if a sheet is conform, see get_sheet_errors for know what is wrong (return: bool)
                        is_mod_conform: method used for know if a folder contains a conform mod, see get_mod_errors for know what is wrong (return: bool)
                        is_senna_version_sufficient: method used for know if the version of senna is recent enough for a mod (return: bool (False if a version is not conform))

                    init methods:
                        __init_from_dict__: method used for initialize the class from a dict, written in MainClass (return: ModTool)
                        __init_from_json__: method used for initialize the class from json value, written in MainClass (return: ModTool)
                        __init_from_bytes__: method used for initialize the class from bytes value, written in MainClass (return: ModTool)

                    find methods:
                        find_mods: method used for find the mods of a folder which are conform, each one is in its own subfolder (return: list of str (sorted paths of the folders, [] if nothing is found))
                        find_refused_mods: method used for find the mods of a folder which are not conform, get_mod_errors gives the reasons (return: list of str (sorted paths of the folders, [] if nothing is found))
                        find_sheet_directories: method used by the find methods for get the subfolders which contain a sheet, conform or not (return: list of str (sorted paths of the folders))

                    get methods:
                        get_sheet_errors: method used for know what is wrong in a sheet, for help the author of the mod (return: list of str ([] if the sheet is conform))
                        get_mod_errors: method used for know why a mod is not conform, for help its author (return: list of str ([] if the mod is conform))
                        get_mod_checksum: method used for get the fingerprint of all the files of a mod: it changes if a file is added, removed, renamed or modified (return: str ("" if the folder is empty, if a file can not be read or if there is a link))
                        get_mod_files_state: method used by the monitors for know quickly if a file changed: the content of the files is not read (return: str ("" if a folder can not be read or if there is a link))
                        get_mod_file_path: method used for get the path of a file of the data folder of a mod (the file does not need to exist) (return: str ("" if a value is not conform))
                        get_module_name: method used for get the python name given to the code of a mod: it is different for each folder (return: str)
                        get_authorizations_path: method used for get the path of the file which keeps the authorizations (return: str)
                        get_authorization_name: method used for get the name of a mod in the file of the authorizations: the complete path of its folder (return: str ("" if the path is not conform))
                        get_authorized_checksum: method used for get the checksum authorized by the user for a mod (return: str ("" if the mod is not authorized))

                    set methods:
                        set_authorizations_path: method used for choose the file which keeps the authorizations, "" for the file in the folder of the user (return: bool (False if the path is not conform))

                    sheet methods:
                        complete_sheet: method used for keep the known values of a sheet, and add the basic value of the missing ones (return: dict)
                        read_mod_sheet: method used for read the sheet of a mod, with the basic value of the missing ones (return: dict ({} if the mod is not conform))
                        write_mod_sheet: method used for write the sheet of a mod, the other values already in the file are kept (return: bool (False if the sheet is not conform or if the file can not be written))

                    authorization methods:
                        is_mod_authorized: method used for know if the exact content of a mod is authorized by the user (return: bool)
                        authorize_mod: method used for keep the authorization of the user, call it only when the user accepted it (return: bool (False if the mod is not conform, if its content changed or if the file can not be written))
                        revoke_mod_authorization: method used for remove the authorization of a mod: it can not be enabled again (return: bool (False if it was not authorized or if the file can not be written))
                        is_mod_enabled_at_start: method used for know if a mod must be enabled when senna starts (return: bool (False if the mod is not authorized))
                        set_mod_enabled_at_start: method used for choose if a mod must be enabled when senna starts, its authorization does not change (return: bool (False if the mod is not authorized or if the file can not be written))
                        read_authorizations: method used for read all the authorizations: {path of the folder: {"checksum": authorized checksum, "isEnabledAtStart": bool}} (return: dict ({} if the file does not exist or if it is damaged: nothing is then authorized))
                        write_authorizations: method used by the authorization methods for write all the authorizations (return: bool)

                    load methods:
                        load_mod_class: method used for load the class written by the user in the start file: the code of the file is executed, in senna (return: dict)
                        forget_mod_modules: method used for forget the code of a mod: its files are read again if it is loaded another time (return: bool (False if the mod was not loaded))

                    log methods:
                        write_mod_log: method used for write a message in the log of the mod: data/mod.log (return: bool (False if the log can not be written))
    """

    # shared by all the instances, see the descriptor
    authorizationsPath = ""

    # the authorizations can be read by a monitor while the user changes them
    authorizationsLock = threading.RLock()

    def __init__(self, toolId: int = 1, toolType: str = "modTool", toolName: str = "ModTool", toolVersion: str = "1.0.0", toolConfig: dict = None, id: int = 0, readOnly: bool = True, classType: str = "ModTool", description: str = BASIC_DESCRIPTION, extraData: dict = None, classId: int = 0, classLevel: int = 0, classCode: int = 0, className: str = "ModTool", isActive: bool = True, instanceVersion: int = 1, classDescription: str = BASIC_CLASS_DESCRIPTION, tags: list = None, sourceName: str = BASIC_SOURCE_NAME, timeToLive: int = 0, priority: int = 0):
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
    """check methods"""
    @staticmethod
    def check_version_conformity(version: str):
        """
            method used for check if a value can be a version of senna: numbers separated by dots
            (example: "1.0.0" or "2.1")

                return:
                    bool
        """
        versionIsConform = False

        if ApplicationTool.check_text_conformity(version) and version.isascii():
            versionIsConform = all(number.isdigit() for number in version.split("."))

        return versionIsConform

    @staticmethod
    def check_start_file_conformity(startFile: str):
        """
            method used for check if a value can be the file loaded: a python file inside the folder of the mod, outside of its data
            (same rules as an application, and each name must be usable in an import of python: "my_mod.py", not "my-mod.py")

                return:
                    bool
        """
        startFileIsConform = False

        if ApplicationTool.check_start_file_conformity(startFile):
            startFileIsConform = all(part.isidentifier() for part in startFile[:-len(".py")].split("/"))

        return startFileIsConform

    @staticmethod
    def check_required_mods_conformity(requiredMods: list):
        """
            method used for check if a value can be the list of the mods required by a mod: their names, without duplicate

                return:
                    bool ([] is conform)
        """
        requiredModsAreConform = False

        if ModTool.check_attribute_type_conformity(requiredMods, list) and len(requiredMods) <= MAX_REQUIRED_MODS:
            if all(ApplicationTool.check_text_conformity(name) and name != "" for name in requiredMods):
                requiredModsAreConform = len(set(requiredMods)) == len(requiredMods)

        return requiredModsAreConform

    @staticmethod
    def check_sheet_conformity(sheet: dict):
        """
            method used for check if a sheet is conform, see get_sheet_errors for know what is wrong

                return:
                    bool
        """
        return ModTool.get_sheet_errors(sheet) == []

    @staticmethod
    def is_mod_conform(modDirectory: str):
        """
            method used for know if a folder contains a conform mod, see get_mod_errors for know what is wrong

                return:
                    bool
        """
        return ModTool.get_mod_errors(modDirectory) == []

    @staticmethod
    def is_senna_version_sufficient(awaitedVersion: str, sennaVersion: str = SENNA_VERSION):
        """
            method used for know if the version of senna is recent enough for a mod
            (the numbers are compared one by one: "1.10.0" is more recent than "1.9.0", and "1.0" is the same as "1.0.0")

                return:
                    bool (False if a version is not conform)
        """
        versionIsSufficient = False

        if ModTool.check_version_conformity(awaitedVersion) and ModTool.check_version_conformity(sennaVersion):
            awaitedNumbers = [int(number) for number in awaitedVersion.split(".")]
            sennaNumbers = [int(number) for number in sennaVersion.split(".")]

            # same number of elements in the two lists: the missing numbers are 0
            while len(awaitedNumbers) < len(sennaNumbers):
                awaitedNumbers.append(0)
            while len(sennaNumbers) < len(awaitedNumbers):
                sennaNumbers.append(0)

            versionIsSufficient = sennaNumbers >= awaitedNumbers

        return versionIsSufficient

    """find methods"""
    @staticmethod
    def find_mods(directory: str):
        """
            method used for find the mods of a folder which are conform, each one is in its own subfolder
            (a found mod is not authorized, and nothing of its code is executed)

                return:
                    list of str (sorted paths of the folders, [] if nothing is found)
        """
        return [path for path in ModTool.find_sheet_directories(directory) if ModTool.is_mod_conform(path)]

    @staticmethod
    def find_refused_mods(directory: str):
        """
            method used for find the mods of a folder which are not conform, get_mod_errors gives the reasons

                return:
                    list of str (sorted paths of the folders, [] if nothing is found)
        """
        return [path for path in ModTool.find_sheet_directories(directory) if ModTool.is_mod_conform(path) == False]

    @staticmethod
    def find_sheet_directories(directory: str):
        """
            method used by the find methods for get the subfolders which contain a sheet, conform or not

                return:
                    list of str (sorted paths of the folders)
        """
        directories = []

        # False if the folder can not be read
        subfolders = FolderTool.get_folder_subfolders(directory)

        if ModTool.check_attribute_type_conformity(subfolders, list):
            for path in sorted(subfolders):
                if FileTool.file_exists(os.path.join(path, MOD_SHEET_FILE_NAME)):
                    directories.append(path)

        return directories

    """get methods"""
    @staticmethod
    def get_sheet_errors(sheet: dict):
        """
            method used for know what is wrong in a sheet, for help the author of the mod
            (the values are not written in the texts, only their names)

                return:
                    list of str ([] if the sheet is conform)
        """
        errors = []

        if ModTool.check_attribute_type_conformity(sheet, dict):
            completeSheet = ModTool.complete_sheet(sheet)

            if completeSheet["name"] == "" or ApplicationTool.check_text_conformity(completeSheet["name"]) == False:
                errors.append(f"name must be a text of 1 to {MAX_APPLICATION_TEXT_LENGTH} characters, on one line")

            if completeSheet["version"] == "" or ApplicationTool.check_text_conformity(completeSheet["version"]) == False:
                errors.append(f"version must be a text of 1 to {MAX_APPLICATION_TEXT_LENGTH} characters, on one line")

            if ApplicationTool.check_text_conformity(completeSheet["author"]) == False:
                errors.append(f"author must be a text of {MAX_APPLICATION_TEXT_LENGTH} characters maximum, on one line")

            if ApplicationTool.check_text_conformity(completeSheet["description"], MAX_APPLICATION_DESCRIPTION_LENGTH) == False:
                errors.append(f"description must be a text of {MAX_APPLICATION_DESCRIPTION_LENGTH} characters maximum, on one line")

            if ModTool.check_start_file_conformity(completeSheet["startFile"]) == False:
                errors.append(f"startFile must be a python file of the mod, outside of its {APPLICATION_DATA_FOLDER_NAME} folder, like {BASIC_MOD_START_FILE} (letters, numbers and _ only)")

            if ModTool.check_version_conformity(completeSheet["sennaVersion"]) == False:
                errors.append(f"sennaVersion must be numbers separated by dots, like {BASIC_MOD_SENNA_VERSION}")

            if ModTool.check_required_mods_conformity(completeSheet["requiredMods"]) == False:
                errors.append(f"requiredMods must be a list of {MAX_REQUIRED_MODS} names of mods maximum, without duplicate")
        else:
            errors.append(f"{MOD_SHEET_FILE_NAME} must contain a json object")

        return errors

    @staticmethod
    def get_mod_errors(modDirectory: str):
        """
            method used for know why a mod is not conform, for help its author

                return:
                    list of str ([] if the mod is conform)
        """
        sheetPath = ApplicationTool.join_path(modDirectory, MOD_SHEET_FILE_NAME)

        if FileTool.file_exists(sheetPath) == False:
            errors = [f"{MOD_SHEET_FILE_NAME} is not found"]
        elif FileTool.get_file_size(sheetPath) > MAX_APPLICATION_SHEET_SIZE:
            errors = [f"{MOD_SHEET_FILE_NAME} is too big"]
        else:
            sheet = JsonFileTool.read_json_file(sheetPath)
            errors = ModTool.get_sheet_errors(sheet)

            if errors == []:
                startFile = ModTool.complete_sheet(sheet)["startFile"]

                if FileTool.file_exists(ApplicationTool.join_path(modDirectory, startFile)) == False:
                    errors = ["startFile is not found"]

        return errors

    @staticmethod
    def get_mod_checksum(modDirectory: str):
        """
            method used for get the fingerprint of all the files of a mod: it changes if a file is added, removed, renamed or modified
            (same rules as an application: the data folder is not read, and the links are refused)

                return:
                    str ("" if the folder is empty, if a file can not be read or if there is a link)
        """
        return ApplicationTool.get_application_checksum(modDirectory)

    @staticmethod
    def get_mod_files_state(modDirectory: str):
        """
            method used by the monitors for know quickly if a file of a mod changed: only the names, the sizes and the dates are read
            (it never replaces get_mod_checksum for an authorization: the date of a file can be modified by a program)

                return:
                    str ("" if the folder is empty, if a folder can not be read or if there is a link)
        """
        return ApplicationTool.get_application_files_state(modDirectory)

    @staticmethod
    def get_mod_file_path(modDirectory: str, fileName: str):
        """
            method used for get the path of a file of the data folder of a mod (the file does not need to exist)

                return:
                    str ("" if a value is not conform)
        """
        return ApplicationTool.join_path(modDirectory, APPLICATION_DATA_FOLDER_NAME, fileName)

    @staticmethod
    def get_module_name(modDirectory: str):
        """
            method used for get the python name given to the code of a mod: it is different for each folder
            (two mods can then have a file with the same name, and "json.py" in a mod never replaces the json of python)

                return:
                    str
        """
        authorizationName = ModTool.get_authorization_name(modDirectory)

        # errors="replace": on Linux, the name of a folder can contain characters which are not in utf-8
        return MOD_MODULE_PREFIX + hashlib.sha256(authorizationName.encode(BYTES_ENCODING, errors="replace")).hexdigest()

    @staticmethod
    def get_authorizations_path():
        """
            method used for get the path of the file which keeps the authorizations
                - the path chosen with set_authorizations_path
                - or a file in the folder of the user: a mod copied on the computer can not contain its own authorization

                return:
                    str
        """
        path = ModTool.authorizationsPath

        if path == "":
            path = os.path.join(os.path.expanduser("~"), SENNA_USER_FOLDER_NAME, MOD_AUTHORIZATIONS_FILE_NAME)

        return path

    @staticmethod
    def get_authorization_name(modDirectory: str):
        """
            method used for get the name of a mod in the file of the authorizations: the complete path of its folder

                return:
                    str ("" if the path is not conform)
        """
        return ApplicationTool.get_authorization_name(modDirectory)

    @staticmethod
    def get_authorized_checksum(modDirectory: str):
        """
            method used for get the checksum authorized by the user for a mod

                return:
                    str ("" if the mod is not authorized)
        """
        checksum = ""
        name = ModTool.get_authorization_name(modDirectory)
        authorizations = ModTool.read_authorizations()

        if name in authorizations:
            checksum = authorizations[name]["checksum"]

        return checksum

    """set methods"""
    @staticmethod
    def set_authorizations_path(path: str):
        """
            method used for choose the file which keeps the authorizations, "" for the file in the folder of the user
            (to do at the start of the program, never choose a file inside the folder of the mods)

                return:
                    bool (False if the path is not conform)
        """
        success = False

        if ModTool.check_attribute_type_conformity(path, str):
            ModTool.authorizationsPath = path
            success = True

        return success

    """sheet methods"""
    @staticmethod
    def complete_sheet(sheet: dict):
        """
            method used for keep the known values of a sheet, and add the basic value of the missing ones

                return:
                    dict
        """
        return {
            "name": sheet.get("name", ""),
            "version": sheet.get("version", BASIC_MOD_VERSION),
            "author": sheet.get("author", ""),
            "description": sheet.get("description", ""),
            "startFile": sheet.get("startFile", BASIC_MOD_START_FILE),
            "sennaVersion": sheet.get("sennaVersion", BASIC_MOD_SENNA_VERSION),
            "requiredMods": sheet.get("requiredMods", [])
        }

    @staticmethod
    def read_mod_sheet(modDirectory: str):
        """
            method used for read the sheet of a mod, with the basic value of the missing ones

                return:
                    dict ({} if the mod is not conform)
        """
        sheet = {}

        if ModTool.is_mod_conform(modDirectory):
            data = JsonFileTool.read_json_file(ApplicationTool.join_path(modDirectory, MOD_SHEET_FILE_NAME))

            # the file can be changed between the two readings
            if ModTool.check_sheet_conformity(data):
                sheet = ModTool.complete_sheet(data)

        return sheet

    @staticmethod
    def write_mod_sheet(modDirectory: str, sheet: dict):
        """
            method used for write the sheet of a mod, the other values already in the file are kept
            (the content of the mod changes: the user must authorize it again)

                return:
                    bool (False if the sheet is not conform or if the file can not be written)
        """
        success = False
        sheetPath = ApplicationTool.join_path(modDirectory, MOD_SHEET_FILE_NAME)

        if sheetPath != "" and ModTool.check_sheet_conformity(sheet):
            data = JsonFileTool.read_json_file(sheetPath)

            if ModTool.check_attribute_type_conformity(data, dict) == False:
                data = {}

            data.update(ModTool.complete_sheet(sheet))
            success = JsonFileTool.write_json_file(sheetPath, data)

        return success

    """authorization methods"""
    @staticmethod
    def is_mod_authorized(modDirectory: str):
        """
            method used for know if the exact content of a mod is authorized by the user

                return:
                    bool
        """
        authorizedChecksum = ModTool.get_authorized_checksum(modDirectory)

        return authorizedChecksum != "" and authorizedChecksum == ModTool.get_mod_checksum(modDirectory)

    @staticmethod
    def authorize_mod(modDirectory: str, checksum: str):
        """
            method used for keep the authorization of the user, call it only when the user accepted it
            (checksum: content shown to the user, see get_mod_checksum: if a file changed since, the authorization is refused)
            (an authorized mod is enabled at the next starts of senna, see set_mod_enabled_at_start)

                return:
                    bool (False if the mod is not conform, if its content changed or if the file can not be written)
        """
        success = False

        if ModTool.check_attribute_type_conformity(checksum, str) and checksum != "":
            if ModTool.is_mod_conform(modDirectory) and ModTool.get_mod_checksum(modDirectory) == checksum:
                # lock: without it, two changes at the same time could lose one of them
                with ModTool.authorizationsLock:
                    authorizations = ModTool.read_authorizations()
                    authorizations[ModTool.get_authorization_name(modDirectory)] = {"checksum": checksum, "isEnabledAtStart": True}
                    success = ModTool.write_authorizations(authorizations)

        return success

    @staticmethod
    def revoke_mod_authorization(modDirectory: str):
        """
            method used for remove the authorization of a mod: it can not be enabled again

                return:
                    bool (False if it was not authorized or if the file can not be written)
        """
        success = False

        # lock: without it, two changes at the same time could lose one of them
        with ModTool.authorizationsLock:
            authorizations = ModTool.read_authorizations()
            name = ModTool.get_authorization_name(modDirectory)

            if name in authorizations:
                del authorizations[name]
                success = ModTool.write_authorizations(authorizations)

        return success

    @staticmethod
    def is_mod_enabled_at_start(modDirectory: str):
        """
            method used for know if a mod must be enabled when senna starts
            (False if the user disabled it, or if it crashed the last time)

                return:
                    bool (False if the mod is not authorized)
        """
        isEnabledAtStart = False
        name = ModTool.get_authorization_name(modDirectory)
        authorizations = ModTool.read_authorizations()

        if name in authorizations:
            isEnabledAtStart = authorizations[name]["isEnabledAtStart"]

        return isEnabledAtStart

    @staticmethod
    def set_mod_enabled_at_start(modDirectory: str, isEnabledAtStart: bool):
        """
            method used for choose if a mod must be enabled when senna starts, its authorization does not change

                return:
                    bool (False if the mod is not authorized or if the file can not be written)
        """
        success = False
        name = ModTool.get_authorization_name(modDirectory)

        # lock: without it, two changes at the same time could lose one of them
        with ModTool.authorizationsLock:
            authorizations = ModTool.read_authorizations()

            if ModTool.check_attribute_type_conformity(isEnabledAtStart, bool) and name in authorizations:
                authorizations[name]["isEnabledAtStart"] = isEnabledAtStart
                success = ModTool.write_authorizations(authorizations)

        return success

    @staticmethod
    def read_authorizations():
        """
            method used for read all the authorizations: {path of the folder: {"checksum": authorized checksum, "isEnabledAtStart": bool}}

                return:
                    dict ({} if the file does not exist or if it is damaged: nothing is then authorized)
        """
        authorizations = {}

        # lock: Windows refuses to replace a file which is read at the same time
        with ModTool.authorizationsLock:
            data = JsonFileTool.read_json_file(ModTool.get_authorizations_path())

        if ModTool.check_attribute_type_conformity(data, dict):
            for name, authorization in data.items():
                # a damaged authorization is ignored: the user will be asked again
                if ModTool.check_attribute_type_conformity(authorization, dict):
                    checksum = authorization.get("checksum")
                    isEnabledAtStart = authorization.get("isEnabledAtStart")

                    if ModTool.check_attribute_type_conformity(checksum, str) and ModTool.check_attribute_type_conformity(isEnabledAtStart, bool):
                        authorizations[name] = {"checksum": checksum, "isEnabledAtStart": isEnabledAtStart}

        return authorizations

    @staticmethod
    def write_authorizations(authorizations: dict):
        """
            method used by the authorization methods for write all the authorizations

                return:
                    bool
        """
        path = ModTool.get_authorizations_path()
        directory = os.path.dirname(path)

        if FolderTool.create_folder(directory, createParents=True):
            try:
                # on Linux and macOS, the other users of the computer can not open the new folder
                os.chmod(directory, 0o700)
            except Exception:
                # the disk does not know the permissions (example: usb key), the file is still written
                pass

        # lock: Windows refuses to replace a file which is read at the same time
        with ModTool.authorizationsLock:
            return JsonFileTool.write_json_file(path, authorizations)

    """load methods"""
    @staticmethod
    def load_mod_class(modDirectory: str, motherClass: type):
        """
            method used for load the class written by the user in the start file: the code of the file is executed, in senna
            (refused if the mod is not authorized, and each file is checked again just before its execution, see ModFileLoader)
            (if a class of the file is the mother of another one, the daughter is taken)
            (an error of the code never leaves the method, except KeyboardInterrupt: it is the user who stops senna)

                return:
                    dict:
                        "modClass": class written by the user (None if it can not be loaded: the reason is in the log of the mod)
                        "errorName": name of the error raised by the code of the mod ("" if there is no error)
        """
        result = {"modClass": None, "errorName": ""}
        sheet = ModTool.read_mod_sheet(modDirectory)
        checksum = ModTool.get_authorized_checksum(modDirectory)

        if sheet != {} and ModTool.is_mod_authorized(modDirectory):
            directory = FolderTool.get_folder_path(modDirectory)
            packageName = ModTool.get_module_name(modDirectory)

            # the code loaded the last time is forgotten: the files can be different
            ModTool.forget_mod_modules(modDirectory)

            # python asks to ModFileLoader each time that a file is imported: it only answers for the files of the mods
            ModFileLoader.authorizedMods[packageName] = {"directory": directory, "checksum": checksum}
            if ModFileLoader not in sys.meta_path:
                sys.meta_path.insert(0, ModFileLoader)

            # package: for python, the folder of the mod is a package which has its own name
            package = types.ModuleType(packageName)
            package.__path__ = [directory]
            sys.modules[packageName] = package

            # example: "code/main.py" -> "sennaMod_12ab.code.main"
            moduleName = f"{packageName}.{sheet['startFile'][:-len('.py')].replace('/', '.')}"

            try:
                module = importlib.import_module(moduleName)
                classes = [value for value in vars(module).values() if inspect.isclass(value) and issubclass(value, motherClass) and value.__module__ == moduleName]
                lastClasses = [value for value in set(classes) if any(other is not value and issubclass(other, value) for other in classes) == False]

                if len(lastClasses) == 1:
                    result["modClass"] = lastClasses[0]
                else:
                    ModTool.write_mod_log(modDirectory, f"startFile must contain one daughter of {motherClass.__name__}, {len(lastClasses)} found", "ERROR")
            except KeyboardInterrupt:
                raise
            except BaseException as error:
                # BaseException: exit() in the code of a mod must not stop senna
                result["errorName"] = type(error).__name__
                ModTool.write_mod_log(modDirectory, traceback.format_exc(), "ERROR")
        else:
            ModTool.write_mod_log(modDirectory, "load refused: the files of the mod are not the authorized ones", "ERROR")

        return result

    @staticmethod
    def forget_mod_modules(modDirectory: str):
        """
            method used for forget the code of a mod: its files are read again if it is loaded another time
            (the objects already created by the mod continue to exist: only a new start of senna removes everything)

                return:
                    bool (False if the mod was not loaded)
        """
        packageName = ModTool.get_module_name(modDirectory)
        modulesNames = [name for name in list(sys.modules) if name == packageName or name.startswith(f"{packageName}.")]

        for name in modulesNames:
            sys.modules.pop(name, None)

        ModFileLoader.authorizedMods.pop(packageName, None)

        return modulesNames != []

    """log methods"""
    @staticmethod
    def write_mod_log(modDirectory: str, message: str, level: str = BASIC_LOG_LEVEL):
        """
            method used for write a message in the log of the mod: data/mod.log
            (the data folder is created if it does not exist, and a log too big becomes an archive)

                return:
                    bool (False if the log can not be written)
        """
        success = False
        logPath = ModTool.get_mod_file_path(modDirectory, MOD_LOG_FILE_NAME)

        if logPath != "" and FolderTool.folder_exists(modDirectory):
            FolderTool.create_folder(os.path.dirname(logPath))

            if LogFileTool.is_log_rotation_needed(logPath, MAX_LOG_SIZE):
                LogFileTool.rotate_log_file(logPath)

            success = LogFileTool.append_log_entry(logPath, message, level, FolderTool.get_folder_name(modDirectory))

        return success

class ModFileLoader(importlib.machinery.SourceFileLoader):
    """
        class used by python for import the files of the mods, it is given to python by load_mod_class:
            - a file of a mod imports another file of the same mod with a dot: "from .helper import HELP"
            - the fingerprint of the mod is checked before the execution of each file, even if it is imported long after the start
            - the data folder can not be imported: its files are not protected by the authorization
            - python writes nothing in the folder of the mod: its content would not be the authorized one anymore

            heritage:
                SourceFileLoader (class of python which loads a .py file)

            attributes shared by all the instances:
                authorizedMods: mods which can be imported (dict ({python name of the mod: {"directory": str, "checksum": str}}))

            methods:
                find_spec: method called by python for find a file to import (return: ModuleSpec (None if it is not a file of a mod))
                get_code: method called by python for read a file before its execution (return: code)
    """

    authorizedMods = {}

    @classmethod
    def find_spec(cls, fullname, path=None, target=None):
        """
            method called by python for find a file to import
            (the names of the method and of its parameters are chosen by python)

                example:
                    "sennaMod_12ab.code.main" -> file code/main.py of the mod

                return:
                    ModuleSpec (None if it is not a file of a mod: python searches it normally)
        """
        specification = None
        names = fullname.split(".")

        if names[0] in cls.authorizedMods and len(names) > 1:
            # on Windows, "Data" and "data" are the same folder
            if names[1].lower() != APPLICATION_DATA_FOLDER_NAME:
                for directory in path:
                    if specification is None:
                        specification = importlib.machinery.FileFinder(directory, (cls, [CLASS_FILE_EXTENSION])).find_spec(fullname)

            # an error and not None: python would search the file by itself, without the checks
            if specification is None:
                raise ModuleNotFoundError(f"No module named {fullname!r}", name=fullname)

        return specification

    def get_code(self, fullname):
        """
            method called by python for read a file before its execution
            (python would read an old version kept in __pycache__: here, the .py file is always the one executed)

                return:
                    code (ImportError if the files of the mod are not the authorized ones)
        """
        source = self.get_data(self.path)
        authorization = self.authorizedMods.get(fullname.split(".")[0])

        if authorization is None or ModTool.get_mod_checksum(authorization["directory"]) != authorization["checksum"]:
            raise ImportError("the files of the mod are not the authorized ones", name=fullname)

        return self.source_to_code(source, self.path)
