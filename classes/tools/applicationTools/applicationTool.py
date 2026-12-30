"""extra import"""
import hashlib
import importlib.util
import inspect
import json
import os
import sys
import threading
import traceback
from pathlib import Path

"""core imports"""
from globalValues import APPLICATION_AUTHORIZATIONS_FILE_NAME
from globalValues import APPLICATION_DATA_FOLDER_NAME
from globalValues import APPLICATION_LAUNCHER_FILE_NAME
from globalValues import APPLICATION_LOG_FILE_NAME
from globalValues import APPLICATION_RUNNING_FILE_NAME
from globalValues import APPLICATION_SHEET_FILE_NAME
from globalValues import APPLICATION_STOP_FILE_NAME
from globalValues import BASIC_APPLICATION_START_FILE
from globalValues import BASIC_APPLICATION_VERSION
from globalValues import BASIC_LOG_LEVEL
from globalValues import LAUNCHERS_FOLDER_NAME
from globalValues import MAX_APPLICATION_DESCRIPTION_LENGTH
from globalValues import MAX_APPLICATION_SHEET_SIZE
from globalValues import MAX_APPLICATION_TEXT_LENGTH
from globalValues import MAX_LOG_SIZE
from globalValues import SENNA_USER_FOLDER_NAME
from globalValues import UNKNOWN_PROCESS_PID
from classes.tools.tool import *
from classes.tools.fileTools.fileTool import FileTool
from classes.tools.fileTools.jsonFileTool import JsonFileTool
from classes.tools.fileTools.logFileTools.logFileTool import LogFileTool
from classes.tools.folderTools.folderTool import FolderTool
from classes.tools.processTools.processTool import ProcessTool

"""basic values"""
BASIC_DESCRIPTION = "instance of application tool"
BASIC_CLASS_DESCRIPTION = "class contained all basic information/functinality of an application tool"

class ApplicationTool(Tool):
    """
        class contained all basic information/functionality of an application tool: find, check and authorize the applications:

            folder of an application:
                applications/
                    weather/
                        application.json    (sheet of the application)
                        main.py             (class of the user, daughter of Application)
                        data/               (files written by the application: created at its first start)

            example of sheet, only the name is mandatory:
                {
                    "name": "weather",
                    "version": "1.0.0",
                    "author": "tetrew",
                    "description": "show the weather",
                    "startFile": "main.py",
                    "startsWithSenna": true
                }

            authorization of an application:
                an application is a python program: it can do all that senna can do, the user must authorize it before its first start
                    - the authorization is given for the exact content of the folder: if a file changes, senna asks again
                    - only the data folder can change freely: never put python code in it
                    - the links (symlink, junction) are refused: the content could be changed elsewhere
                    - the authorizations are kept in the folder of the user, outside of the applications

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
                    toolType: category/type of the tool (str: applicationTool)
                    toolName: name of the tool (str: ApplicationTool)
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
                        check_text_conformity: method used for check if a value can be a text of the sheet: short, without invisible character (return: bool)
                        check_start_file_conformity: method used for check if a value can be the file started: a python file inside the folder of the application (return: bool)
                        check_sheet_conformity: method used for check if a sheet is conform (return: bool)
                        is_application_conform: method used for know if a folder contains an application which can be started (return: bool)

                    init methods:
                        __init_from_dict__: method used for initialize the class from a dict, written in MainClass (return: ApplicationTool)
                        __init_from_json__: method used for initialize the class from json value, written in MainClass (return: ApplicationTool)
                        __init_from_bytes__: method used for initialize the class from bytes value, written in MainClass (return: ApplicationTool)

                    find methods:
                        find_applications: method used for find the applications of a folder which are conform (return: list of str (paths of the folders))
                        find_refused_applications: method used for find the applications of a folder which have a bad sheet (return: list of str (paths of the folders))
                        find_sheet_directories: method used for get the subfolders which contain a sheet, conform or not (return: list of str (paths of the folders))
                        find_application_process: method used for find the program in progress of an application (return: int (number of the process, UNKNOWN_PROCESS_PID if it is not in progress))

                    get methods:
                        get_sheet_errors: method used for know what is wrong in a sheet (return: list of str)
                        get_application_errors: method used for know why an application can not be started (return: list of str)
                        get_application_checksum: method used for get the fingerprint of all the files of an application, except its data (return: str ("" if a file can not be read or if there is a link))
                        get_application_files: method used for get all the files of an application, except its data (return: list of str ([] if a folder can not be read or if there is a link))
                        get_application_files_state: method used by the monitors for know quickly if a file changed: the content of the files is not read (return: str ("" if a folder can not be read or if there is a link))
                        get_application_command: method used for get the command which starts an application (return: list of str ([] if it is not conform))
                        get_application_file_path: method used for get the path of a file of the data folder of an application (return: str)
                        join_path: method used for create the path of a file from its folder (return: str ("" if a value is not conform))
                        get_launcher_path: method used for get the path of the program which executes the applications (return: str)
                        get_authorizations_path: method used for get the path of the file which keeps the authorizations (return: str)
                        get_authorized_checksum: method used for get the checksum authorized by the user for an application (return: str ("" if it is not authorized))
                        get_authorization_name: method used for get the name of an application in the file of the authorizations (return: str)

                    set methods:
                        set_authorizations_path: method used for choose the file which keeps the authorizations (return: bool)

                    sheet methods:
                        complete_sheet: method used for keep the known values of a sheet, and add the missing ones (return: dict)
                        read_application_sheet: method used for read the sheet of an application (return: dict ({} if it is not conform))
                        write_application_sheet: method used for write the sheet of an application (return: bool)

                    authorization methods:
                        is_application_authorized: method used for know if the exact content of an application is authorized (return: bool)
                        authorize_application: method used for keep the authorization of the user (return: bool)
                        revoke_application_authorization: method used for remove the authorization (return: bool)
                        read_authorizations: method used for read all the authorizations (return: dict)
                        write_authorizations: method used for write all the authorizations (return: bool)

                    methods used by the program of the application:
                        load_application_class: method used for load the class written by the user (return: class (None if it is not found))
                        write_running_file: method used for write which program executes the application (return: bool)
                        remove_running_file: method used for write that the application ended normally (return: bool)
                        is_running_file_present: method used for know if a program did not write its normal end (return: bool)
                        write_process_record: method used for write which program is concerned by a file of the data folder (return: bool)
                        read_process_record: method used for read which program is concerned by a file of the data folder (return: dict ({} if it is not conform))
                        ask_application_to_stop: method used by senna for ask to the application to stop (return: bool)
                        is_application_stop_asked: method used for know if senna asked to the current program to stop (return: bool)
                        remove_stop_file: method used for remove the request to stop (return: bool)
                        write_application_log: method used for write a message in the log of the application (return: bool)
    """

    # shared by all the instances, see the descriptor
    authorizationsPath = ""

    # the authorizations can be read by a monitor while the user changes them
    authorizationsLock = threading.RLock()

    def __init__(self, toolId: int = 1, toolType: str = "applicationTool", toolName: str = "ApplicationTool", toolVersion: str = "1.0.0", toolConfig: dict = None, id: int = 0, readOnly: bool = True, classType: str = "ApplicationTool", description: str = BASIC_DESCRIPTION, extraData: dict = None, classId: int = 0, classLevel: int = 0, classCode: int = 0, className: str = "ApplicationTool", isActive: bool = True, instanceVersion: int = 1, classDescription: str = BASIC_CLASS_DESCRIPTION, tags: list = None, sourceName: str = BASIC_SOURCE_NAME, timeToLive: int = 0, priority: int = 0):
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
    """init methods"""
    """check methods"""
    @staticmethod
    def check_text_conformity(text: str, maxLength: int = MAX_APPLICATION_TEXT_LENGTH):
        """
            method used for check if a value can be a text of the sheet: short, on one line, without invisible character
            (it is shown to the user before the authorization: a hidden character could deceive the user)

                return:
                    bool ("" is conform)
        """
        textIsConform = False

        if ApplicationTool.check_attribute_type_conformity(text, str):
            if len(text) <= maxLength and text == text.strip() and text.isprintable():
                textIsConform = True

        return textIsConform

    @staticmethod
    def check_start_file_conformity(startFile: str):
        """
            method used for check if a value can be the file started: a python file inside the folder of the application
            (example: "main.py" or "code/main.py", always with "/": the same sheet works on all the systems)
            (the data folder is refused: its files are not protected by the authorization)

                return:
                    bool
        """
        startFileIsConform = False

        if ApplicationTool.check_text_conformity(startFile) and startFile.endswith(".py"):
            # "\\" and ":" have a special meaning on Windows
            if "\\" not in startFile and ":" not in startFile:
                parts = startFile.split("/")

                # an empty part: absolute path, a dot at the end: "..", or name changed by Windows ("data." is "data")
                if all(part != "" and part == part.strip() and part.endswith(".") == False for part in parts):
                    if parts[0].lower() != APPLICATION_DATA_FOLDER_NAME:
                        startFileIsConform = True

        return startFileIsConform

    @staticmethod
    def check_sheet_conformity(sheet: dict):
        """
            method used for check if a sheet is conform, see get_sheet_errors for know what is wrong

                return:
                    bool
        """
        return ApplicationTool.get_sheet_errors(sheet) == []

    @staticmethod
    def is_application_conform(applicationDirectory: str):
        """
            method used for know if a folder contains an application which can be started, see get_application_errors for know what is wrong

                return:
                    bool
        """
        return ApplicationTool.get_application_errors(applicationDirectory) == []

    """find methods"""
    @staticmethod
    def find_applications(directory: str):
        """
            method used for find the applications of a folder which are conform, each one is in its own subfolder
            (a found application is not authorized, and nothing of its code is executed)

                return:
                    list of str (sorted paths of the folders, [] if nothing is found)
        """
        return [path for path in ApplicationTool.find_sheet_directories(directory) if ApplicationTool.is_application_conform(path)]

    @staticmethod
    def find_refused_applications(directory: str):
        """
            method used for find the applications of a folder which can not be started, get_application_errors gives the reasons

                return:
                    list of str (sorted paths of the folders, [] if nothing is found)
        """
        return [path for path in ApplicationTool.find_sheet_directories(directory) if ApplicationTool.is_application_conform(path) == False]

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

        if ApplicationTool.check_attribute_type_conformity(subfolders, list):
            for path in sorted(subfolders):
                if FileTool.file_exists(os.path.join(path, APPLICATION_SHEET_FILE_NAME)):
                    directories.append(path)

        return directories

    @staticmethod
    def find_application_process(applicationDirectory: str):
        """
            method used for find the program in progress of an application, even if it was started before the last start of senna
            (the application writes its number in its data folder: the command of the program is checked, the file could name another program)

                return:
                    int (number of the process, UNKNOWN_PROCESS_PID if the application is not in progress)
        """
        pid = UNKNOWN_PROCESS_PID
        record = ApplicationTool.read_process_record(applicationDirectory, APPLICATION_RUNNING_FILE_NAME)

        if record != {} and ProcessTool.process_exists(record["pid"], record["identity"]):
            command = ProcessTool.get_process_command(record["pid"], record["identity"])

            # the command is: python, launcher, folder of the application, checksum
            if command[1:3] == [ApplicationTool.get_launcher_path(), FolderTool.get_folder_path(applicationDirectory)]:
                pid = record["pid"]

        return pid

    """get methods"""
    @staticmethod
    def get_sheet_errors(sheet: dict):
        """
            method used for know what is wrong in a sheet, for help the author of the application
            (the values are not written in the texts, only their names)

                return:
                    list of str ([] if the sheet is conform)
        """
        errors = []

        if ApplicationTool.check_attribute_type_conformity(sheet, dict):
            completeSheet = ApplicationTool.complete_sheet(sheet)

            if completeSheet["name"] == "" or ApplicationTool.check_text_conformity(completeSheet["name"]) == False:
                errors.append(f"name must be a text of 1 to {MAX_APPLICATION_TEXT_LENGTH} characters, on one line")

            if completeSheet["version"] == "" or ApplicationTool.check_text_conformity(completeSheet["version"]) == False:
                errors.append(f"version must be a text of 1 to {MAX_APPLICATION_TEXT_LENGTH} characters, on one line")

            if ApplicationTool.check_text_conformity(completeSheet["author"]) == False:
                errors.append(f"author must be a text of {MAX_APPLICATION_TEXT_LENGTH} characters maximum, on one line")

            if ApplicationTool.check_text_conformity(completeSheet["description"], MAX_APPLICATION_DESCRIPTION_LENGTH) == False:
                errors.append(f"description must be a text of {MAX_APPLICATION_DESCRIPTION_LENGTH} characters maximum, on one line")

            if ApplicationTool.check_start_file_conformity(completeSheet["startFile"]) == False:
                errors.append(f"startFile must be a python file of the application, outside of its {APPLICATION_DATA_FOLDER_NAME} folder, like {BASIC_APPLICATION_START_FILE}")

            if ApplicationTool.check_attribute_type_conformity(completeSheet["startsWithSenna"], bool) == False:
                errors.append("startsWithSenna must be true or false")
        else:
            errors.append(f"{APPLICATION_SHEET_FILE_NAME} must contain a json object")

        return errors

    @staticmethod
    def get_application_errors(applicationDirectory: str):
        """
            method used for know why an application can not be started, for help its author

                return:
                    list of str ([] if the application is conform)
        """
        sheetPath = ApplicationTool.join_path(applicationDirectory, APPLICATION_SHEET_FILE_NAME)

        if FileTool.file_exists(sheetPath) == False:
            errors = [f"{APPLICATION_SHEET_FILE_NAME} is not found"]
        elif FileTool.get_file_size(sheetPath) > MAX_APPLICATION_SHEET_SIZE:
            errors = [f"{APPLICATION_SHEET_FILE_NAME} is too big"]
        else:
            sheet = JsonFileTool.read_json_file(sheetPath)
            errors = ApplicationTool.get_sheet_errors(sheet)

            if errors == []:
                startFile = ApplicationTool.complete_sheet(sheet)["startFile"]

                if FileTool.file_exists(ApplicationTool.join_path(applicationDirectory, startFile)) == False:
                    errors = ["startFile is not found"]

        return errors

    @staticmethod
    def get_application_checksum(applicationDirectory: str):
        """
            method used for get the fingerprint of all the files of an application: it changes if a file is added, removed, renamed or modified
            (the data folder is not read: the application writes in it)

                return:
                    str ("" if the folder is empty, if a file can not be read or if there is a link)
        """
        checksum = ""
        files = ApplicationTool.get_application_files(applicationDirectory)

        if files != []:
            rootPath = Path(FolderTool.get_folder_path(applicationDirectory))
            hasher = hashlib.sha256()
            isComplete = True

            # same names and same order on all the systems
            for relativePath in sorted(Path(path).relative_to(rootPath).as_posix() for path in files):
                fileChecksum = FileTool.get_file_checksum(str(rootPath / relativePath))

                if fileChecksum == "":
                    isComplete = False

                # json: the end of the name can not be taken for the beginning of the checksum
                hasher.update(json.dumps([relativePath, fileChecksum]).encode(BYTES_ENCODING))

            if isComplete:
                checksum = hasher.hexdigest()

        return checksum

    @staticmethod
    def get_application_files(applicationDirectory: str):
        """
            method used by get_application_checksum for get all the files of an application, except its data

                return:
                    list of str ([] if a folder can not be read or if there is a link)
        """
        files = []
        subfolders = []
        isComplete = False
        entries = FolderTool.read_folder_entries(FolderTool.get_folder_path(applicationDirectory))

        if entries != False:
            isComplete = True
            files.extend(entries["files"])

            for subfolder in entries["subfolders"]:
                # on Windows, "Data" and "data" are the same folder
                if os.path.basename(subfolder).lower() != APPLICATION_DATA_FOLDER_NAME:
                    subfolders.append(subfolder)
                    content = FolderTool.explore_folder(subfolder)

                    if content != False and content["isComplete"]:
                        files.extend(content["files"])
                        subfolders.extend(content["subfolders"])
                    else:
                        isComplete = False

        if any(FileTool.is_file_symlink(path) for path in files) or any(FolderTool.is_folder_link(path) for path in subfolders):
            isComplete = False

        if isComplete == False:
            files = []

        return files

    @staticmethod
    def get_application_files_state(applicationDirectory: str):
        """
            method used by the monitors for know quickly if a file of an application changed: only the names, the sizes and the dates are read
            (it never replaces get_application_checksum for an authorization: the date of a file can be modified by a program)

                return:
                    str ("" if the folder is empty, if a folder can not be read or if there is a link)
        """
        state = ""
        filesStates = []

        try:
            for path in sorted(ApplicationTool.get_application_files(applicationDirectory)):
                informations = os.stat(path)

                # st_ctime_ns: on Linux and macOS, it changes even if a program puts back the old date of the file
                filesStates.append([path, informations.st_size, informations.st_mtime_ns, informations.st_ctime_ns])

            if filesStates != []:
                state = hashlib.sha256(json.dumps(filesStates).encode(BYTES_ENCODING)).hexdigest()
        except Exception:
            # a file was removed during the reading
            state = ""

        return state

    @staticmethod
    def get_application_command(applicationDirectory: str):
        """
            method used for get the command which starts an application, in its own program
            (the checksum is in the command: the program refuses to execute files changed after the start request)

                return:
                    list of str ([] if the application is not conform)
        """
        command = []

        if ApplicationTool.is_application_conform(applicationDirectory):
            checksum = ApplicationTool.get_application_checksum(applicationDirectory)

            if checksum != "":
                command = [ProcessTool.get_python_path(), ApplicationTool.get_launcher_path(), FolderTool.get_folder_path(applicationDirectory), checksum]

        return command

    @staticmethod
    def get_application_file_path(applicationDirectory: str, fileName: str):
        """
            method used for get the path of a file of the data folder of an application (the file does not need to exist)

                return:
                    str ("" if a value is not conform)
        """
        return ApplicationTool.join_path(applicationDirectory, APPLICATION_DATA_FOLDER_NAME, fileName)

    @staticmethod
    def join_path(directory: str, *names):
        """
            method used by the other methods for create the path of a file from its folder

                return:
                    str ("" if a value is not a text, or if the folder is empty)
        """
        path = ""

        if all(ApplicationTool.check_attribute_type_conformity(element, str) for element in (directory, *names)) and directory.strip() != "":
            path = os.path.join(directory, *names)

        return path

    @staticmethod
    def get_launcher_path():
        """
            method used for get the path of the program which executes the applications: it is in the folder launchers, next to the classes folder

                return:
                    str
        """
        # this file is in classes/tools/applicationTools
        return str(Path(__file__).resolve().parents[3] / LAUNCHERS_FOLDER_NAME / APPLICATION_LAUNCHER_FILE_NAME)

    @staticmethod
    def get_authorizations_path():
        """
            method used for get the path of the file which keeps the authorizations
                - the path chosen with set_authorizations_path
                - or a file in the folder of the user: an application copied on the computer can not contain its own authorization

                return:
                    str
        """
        path = ApplicationTool.authorizationsPath

        if path == "":
            path = os.path.join(os.path.expanduser("~"), SENNA_USER_FOLDER_NAME, APPLICATION_AUTHORIZATIONS_FILE_NAME)

        return path

    @staticmethod
    def get_authorized_checksum(applicationDirectory: str):
        """
            method used for get the checksum authorized by the user for an application

                return:
                    str ("" if the application is not authorized)
        """
        return ApplicationTool.read_authorizations().get(ApplicationTool.get_authorization_name(applicationDirectory), "")

    @staticmethod
    def get_authorization_name(applicationDirectory: str):
        """
            method used for get the name of an application in the file of the authorizations: the complete path of its folder
            (the name of the sheet is not used: two applications can have the same one)

                return:
                    str ("" if the path is not conform)
        """
        # normcase: Windows does not make a difference between "Weather" and "weather"
        return os.path.normcase(FolderTool.get_folder_path(applicationDirectory))

    """set methods"""
    @staticmethod
    def set_authorizations_path(path: str):
        """
            method used for choose the file which keeps the authorizations, "" for the file in the folder of the user
            (to do at the start of the program, never choose a file inside the folder of the applications)

                return:
                    bool (False if the path is not conform)
        """
        success = False

        if ApplicationTool.check_attribute_type_conformity(path, str):
            ApplicationTool.authorizationsPath = path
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
            "version": sheet.get("version", BASIC_APPLICATION_VERSION),
            "author": sheet.get("author", ""),
            "description": sheet.get("description", ""),
            "startFile": sheet.get("startFile", BASIC_APPLICATION_START_FILE),
            "startsWithSenna": sheet.get("startsWithSenna", False)
        }

    @staticmethod
    def read_application_sheet(applicationDirectory: str):
        """
            method used for read the sheet of an application, with the basic value of the missing ones

                return:
                    dict ({} if the application is not conform)
        """
        sheet = {}

        if ApplicationTool.is_application_conform(applicationDirectory):
            data = JsonFileTool.read_json_file(ApplicationTool.join_path(applicationDirectory, APPLICATION_SHEET_FILE_NAME))

            # the file can be changed between the two readings
            if ApplicationTool.check_sheet_conformity(data):
                sheet = ApplicationTool.complete_sheet(data)

        return sheet

    @staticmethod
    def write_application_sheet(applicationDirectory: str, sheet: dict):
        """
            method used for write the sheet of an application, the other values already in the file are kept
            (the content of the application changes: the user must authorize it again)

                return:
                    bool (False if the sheet is not conform or if the file can not be written)
        """
        success = False
        sheetPath = ApplicationTool.join_path(applicationDirectory, APPLICATION_SHEET_FILE_NAME)

        if sheetPath != "" and ApplicationTool.check_sheet_conformity(sheet):
            data = JsonFileTool.read_json_file(sheetPath)

            if ApplicationTool.check_attribute_type_conformity(data, dict) == False:
                data = {}

            data.update(ApplicationTool.complete_sheet(sheet))
            success = JsonFileTool.write_json_file(sheetPath, data)

        return success

    """authorization methods"""
    @staticmethod
    def is_application_authorized(applicationDirectory: str):
        """
            method used for know if the exact content of an application is authorized by the user
            (all the files are read: the method is a little long for a big application)

                return:
                    bool
        """
        authorizedChecksum = ApplicationTool.get_authorized_checksum(applicationDirectory)

        return authorizedChecksum != "" and authorizedChecksum == ApplicationTool.get_application_checksum(applicationDirectory)

    @staticmethod
    def authorize_application(applicationDirectory: str, checksum: str):
        """
            method used for keep the authorization of the user, call it only when the user accepted it
            (checksum: content shown to the user, see get_application_checksum: if a file changed since, the authorization is refused)

                return:
                    bool (False if the application is not conform, if its content changed or if the file can not be written)
        """
        success = False

        if ApplicationTool.check_attribute_type_conformity(checksum, str) and checksum != "":
            if ApplicationTool.is_application_conform(applicationDirectory) and ApplicationTool.get_application_checksum(applicationDirectory) == checksum:
                # lock: without it, two changes at the same time could lose one of them
                with ApplicationTool.authorizationsLock:
                    authorizations = ApplicationTool.read_authorizations()
                    authorizations[ApplicationTool.get_authorization_name(applicationDirectory)] = checksum
                    success = ApplicationTool.write_authorizations(authorizations)

        return success

    @staticmethod
    def revoke_application_authorization(applicationDirectory: str):
        """
            method used for remove the authorization of an application: if it is in progress it continues, but it can not be started again

                return:
                    bool (False if it was not authorized or if the file can not be written)
        """
        success = False

        # lock: without it, two changes at the same time could lose one of them
        with ApplicationTool.authorizationsLock:
            authorizations = ApplicationTool.read_authorizations()
            name = ApplicationTool.get_authorization_name(applicationDirectory)

            if name in authorizations:
                del authorizations[name]
                success = ApplicationTool.write_authorizations(authorizations)

        return success

    @staticmethod
    def read_authorizations():
        """
            method used for read all the authorizations: {path of the folder: authorized checksum}

                return:
                    dict ({} if the file does not exist or if it is damaged: nothing is then authorized)
        """
        authorizations = {}

        # lock: Windows refuses to replace a file which is read at the same time
        with ApplicationTool.authorizationsLock:
            data = JsonFileTool.read_json_file(ApplicationTool.get_authorizations_path())

        if ApplicationTool.check_attribute_type_conformity(data, dict):
            authorizations = {name: checksum for name, checksum in data.items() if ApplicationTool.check_attribute_type_conformity(checksum, str)}

        return authorizations

    @staticmethod
    def write_authorizations(authorizations: dict):
        """
            method used by the authorization methods for write all the authorizations

                return:
                    bool
        """
        path = ApplicationTool.get_authorizations_path()
        directory = os.path.dirname(path)

        if FolderTool.create_folder(directory, createParents=True):
            try:
                # on Linux and macOS, the other users of the computer can not open the new folder
                os.chmod(directory, 0o700)
            except Exception:
                # the disk does not know the permissions (example: usb key), the file is still written
                pass

        # lock: Windows refuses to replace a file which is read at the same time
        with ApplicationTool.authorizationsLock:
            return JsonFileTool.write_json_file(path, authorizations)

    """methods used by the program of the application"""
    @staticmethod
    def load_application_class(applicationDirectory: str, motherClass: type):
        """
            method used for load the class written by the user in the start file: the code of the file is executed
            (only the program of the application calls it, never senna: a bad file can not disturb senna)
            (if a class of the file is the mother of another one, the daughter is taken)

                return:
                    class (None if the file has an error, or if it does not contain exactly one application: the reason is in the log)
        """
        applicationClass = None
        sheet = ApplicationTool.read_application_sheet(applicationDirectory)

        if sheet != {}:
            directory = FolderTool.get_folder_path(applicationDirectory)

            # the application can import its other files, the core stays the first
            if directory not in sys.path:
                sys.path.insert(1, directory)

            try:
                # own name: a file called "json.py" never replaces the json of python
                moduleName = f"sennaApplication_{Path(sheet['startFile']).stem}"
                specification = importlib.util.spec_from_file_location(moduleName, os.path.join(directory, sheet["startFile"]))
                module = importlib.util.module_from_spec(specification)
                sys.modules[moduleName] = module
                specification.loader.exec_module(module)

                classes = [value for value in vars(module).values() if inspect.isclass(value) and issubclass(value, motherClass) and value.__module__ == moduleName]
                lastClasses = [value for value in set(classes) if any(other is not value and issubclass(other, value) for other in classes) == False]

                if len(lastClasses) == 1:
                    applicationClass = lastClasses[0]
                else:
                    ApplicationTool.write_application_log(applicationDirectory, f"startFile must contain one daughter of {motherClass.__name__}, {len(lastClasses)} found", "ERROR")
            except Exception:
                ApplicationTool.write_application_log(applicationDirectory, traceback.format_exc(), "ERROR")

        return applicationClass

    @staticmethod
    def write_process_record(applicationDirectory: str, fileName: str, pid: int, processIdentity: str):
        """
            method used for write which program is concerned by a file of the data folder, the folder is created if it does not exist

                return:
                    bool
        """
        success = False
        path = ApplicationTool.get_application_file_path(applicationDirectory, fileName)

        if path != "" and FolderTool.folder_exists(applicationDirectory) and processIdentity != "":
            FolderTool.create_folder(os.path.dirname(path))
            success = JsonFileTool.write_json_file(path, {"pid": pid, "identity": processIdentity})

        return success

    @staticmethod
    def read_process_record(applicationDirectory: str, fileName: str):
        """
            method used for read which program is concerned by a file of the data folder

                return:
                    dict ({} if the file does not exist or if it is not conform)
        """
        record = {}
        data = JsonFileTool.read_json_file(ApplicationTool.get_application_file_path(applicationDirectory, fileName))

        # the application can write anything in its data folder
        if ApplicationTool.check_attribute_type_conformity(data, dict):
            if ProcessTool.check_pid_conformity(data.get("pid")) and ApplicationTool.check_attribute_type_conformity(data.get("identity"), str):
                if data["identity"] != "":
                    record = {"pid": data["pid"], "identity": data["identity"]}

        return record

    @staticmethod
    def write_running_file(applicationDirectory: str):
        """
            method used for write that the current program executes the application: senna finds it again after its own restart

                return:
                    bool
        """
        pid = ProcessTool.get_current_process_pid()

        return ApplicationTool.write_process_record(applicationDirectory, APPLICATION_RUNNING_FILE_NAME, pid, ProcessTool.get_process_identity(pid))

    @staticmethod
    def remove_running_file(applicationDirectory: str):
        """
            method used for write that the application ended normally

                return:
                    bool (False if the file does not exist)
        """
        return FileTool.delete_file(ApplicationTool.get_application_file_path(applicationDirectory, APPLICATION_RUNNING_FILE_NAME))

    @staticmethod
    def is_running_file_present(applicationDirectory: str, processIdentity: str):
        """
            method used for know if a program did not write its normal end: it is in progress, or it crashed

                return:
                    bool
        """
        return ApplicationTool.read_process_record(applicationDirectory, APPLICATION_RUNNING_FILE_NAME).get("identity") == processIdentity

    @staticmethod
    def ask_application_to_stop(applicationDirectory: str, pid: int, processIdentity: str):
        """
            method used by senna for ask to the application to stop, without wait for its end
            (a file is used because Windows can not ask to a program without window to stop)
            (the program is named in the file: a request forgotten never stops the next start)

                return:
                    bool (True if the request is written)
        """
        return ApplicationTool.write_process_record(applicationDirectory, APPLICATION_STOP_FILE_NAME, pid, processIdentity)

    @staticmethod
    def is_application_stop_asked(applicationDirectory: str):
        """
            method used by the program of the application for know if senna asked to it to stop

                return:
                    bool
        """
        stopIsAsked = False
        record = ApplicationTool.read_process_record(applicationDirectory, APPLICATION_STOP_FILE_NAME)

        if record != {}:
            currentPid = ProcessTool.get_current_process_pid()

            # in a virtual environment of Windows, the python started by senna starts itself the real python: senna knows the number of the parent
            for pid in (currentPid, ProcessTool.get_process_parent(currentPid)):
                if pid == record["pid"] and ProcessTool.get_process_identity(pid) == record["identity"]:
                    stopIsAsked = True

        return stopIsAsked

    @staticmethod
    def remove_stop_file(applicationDirectory: str):
        """
            method used for remove the request to stop when the application is ended

                return:
                    bool (False if the file does not exist)
        """
        return FileTool.delete_file(ApplicationTool.get_application_file_path(applicationDirectory, APPLICATION_STOP_FILE_NAME))

    @staticmethod
    def write_application_log(applicationDirectory: str, message: str, level: str = BASIC_LOG_LEVEL):
        """
            method used for write a message in the log of the application: data/application.log
            (the data folder is created if it does not exist, and a log too big becomes an archive)

                return:
                    bool (False if the log can not be written)
        """
        success = False
        logPath = ApplicationTool.get_application_file_path(applicationDirectory, APPLICATION_LOG_FILE_NAME)

        if logPath != "" and FolderTool.folder_exists(applicationDirectory):
            FolderTool.create_folder(os.path.dirname(logPath))

            if LogFileTool.is_log_rotation_needed(logPath, MAX_LOG_SIZE):
                LogFileTool.rotate_log_file(logPath)

            success = LogFileTool.append_log_entry(logPath, message, level, FolderTool.get_folder_name(applicationDirectory))

        return success
