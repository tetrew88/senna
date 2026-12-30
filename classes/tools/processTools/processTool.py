"""extra import"""
import os
import platform
import shutil
import subprocess
import sys
import time
import uuid
from urllib.parse import quote, unquote

import psutil

"""core imports"""
from globalValues import PROCESSOR_MEASURE_DURATION
from globalValues import UNKNOWN_PROCESS_PID
from globalValues import PROCESS_STOP_TIMEOUT
from globalValues import PROCESS_SUSPENSION_TIMEOUT
from globalValues import PROCESS_CHECK_INTERVAL
from globalValues import WINDOWS_COMMAND_TIMEOUT
from globalValues import MAX_ENDED_PROCESSES
from globalValues import SUSPENDED_PROCESS_STATUS
from globalValues import ENDED_PROCESS_STATUS
from globalValues import WINDOWS_SCRIPT_EXTENSIONS
from globalValues import PROTECTED_PROCESS_NAMES
from globalValues import PROTECTED_PROCESS_PIDS
from globalValues import LINUX_KERNEL_PID
from globalValues import BOOT_ID_FILE_PATH
from globalValues import SENNA_PROCESS_MARK
from globalValues import PYTHON_LAUNCHER_VARIABLE
from globalValues import MAX_PROGRAM_NAME_LENGTH
from globalValues import GENERIC_PROGRAM_FILE_NAMES
from globalValues import BASIC_PROGRAM_NAME
from globalValues import BYTES_ENCODING
from globalValues import FILE_CHUNK_SIZE
from classes.tools.folderTools.folderTool import FolderTool
from classes.tools.systemTools.systemComponentTools.operatingSystemTools.operatingSystemTool import OperatingSystemTool
from classes.tools.timeTools.timeTool import TimeTool
from classes.tools.tool import *

"""basic values"""
BASIC_DESCRIPTION = "instance of process tool"
BASIC_CLASS_DESCRIPTION = "class contained all basic information/functinality of a process tool"

class ProcessTool(Tool):
    """
        class contained all basic information/functionality of a process tool:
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
                    toolType: category/type of the tool (str: processTool)
                    toolName: name of the tool (str: ProcessTool)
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
                startedProcesses: programs started by the tool, for know their exit code (dict ({number of the process: {"process": subprocess.Popen, "identity": str, "mark": str}}))
                sennaProgramName: name of the current program, written in the mark of the programs that it starts, see set_senna_program_name (str ("": name deduced from its file))

            programs started by senna:
                start_process writes a mark in the environment of each program: senna recognizes them even after its own restart
                    - the programs started by a marked program receive the same mark: they are programs of senna too
                    - a program started without start_process, or before this mark existed, has no mark: it is an external program
                    - the environment of a program of another user, or of a program which rewrites it, can be unreadable: it is then an external program, except if the current program started it
                    - the mark is only an information: any program can write a false one, never use it for give a right

            (all the methods which receive a pid accept the identity of the process, see get_process_identity: they refuse another program which received the same number)

            methods:
                __init__: init of the class, raise an error if a value is not conform

                static methods:
                    check methods:
                        check_attribute_type_conformity: method used for check if an attribute has the awaited type (return: bool)

                    init methods:
                        __init_from_dict__: method used for initialize the class from a dict, written in MainClass (return: ProcessTool)
                        __init_from_json__: method used for initialize the class from json value, written in MainClass (return: ProcessTool)
                        __init_from_bytes__: method used for initialize the class from bytes value, written in MainClass (return: ProcessTool)

                    check methods:
                        check_pid_conformity: method used for check if a value can be the number of a process: a positive number or 0 (return: bool)
                        check_timeout_conformity: method used for check if a value can be a maximum duration, in seconds: a positive number or 0 (return: bool)
                        check_command_conformity: method used for check if a command can be executed: a list which contains the program, then each of its arguments (return: bool)
                        check_program_name_conformity: method used for check if a value can be the name of a program which uses senna: a short text without invisible character (return: bool)
                        process_exists: method used for check if a program is in progress on the computer (return: bool)

                    find methods:
                        find_process: method used for find a process of the computer (return: psutil.Process (None if the process is not found, or if it is another program))
                        find_processes_by_name: method used for find the programs which have a name (return: list of int (sorted numbers of the processes, [] if nothing is found))
                        find_processes_by_command: method used for find the programs of the current user started with a command, in a folder (return: list of int (sorted numbers of the processes, [] if nothing is found))
                        find_senna_processes: method used for find the programs started by senna, the current program included (return: list of int (sorted numbers of the processes))
                        find_external_processes: method used for find the programs which were not started by senna: started by the system or by the user (return: list of int (sorted numbers of the processes))
                        find_program: method used for find the file of a program, like the terminal does (return: str (absolute path, "" if the program is not found))

                    get methods:
                        get_processes: method used for get all the programs in progress on the computer (return: list of int (sorted numbers of the processes, [] if the computer refuses to give them))
                        get_current_process_pid: method used for get the number of the process which executes senna (return: int)
                        get_senna_program_name: method used for get the name of the current program, written in the mark of the programs that it starts (return: str)
                        get_python_path: method used for get the path of the python which executes senna (return: str ("" if the path is unknown))
                        get_real_python_path: method used by start_process for get the real python of a virtual environment of Windows (return: str ("" if the program can be started directly))
                        get_script_interpreter: method used for get the name of the program which executes a script, written on its first line on Linux and macOS (return: str ("" if the file is not a script))
                        get_process_identity: method used for get a text which recognizes a process: two programs which had the same number do not have the same identity (return: str ("" if the process is not found))
                        read_process_value: method used by the get methods for read a value of a process with psutil (return: value (defaultValue if the process is not found or if the computer refuses to give the value))
                        get_process_name: method used for get the name of the program ("python3", "python.exe" on Windows) (return: str ("" if the name is unknown))
                        get_process_status: method used for get the status of the program ("running", "sleeping", "stopped"...) (return: str ("" if the status is unknown))
                        get_process_user: method used for get the name of the user who started the program (return: str ("" if the user is unknown))
                        get_process_program_path: method used for get the path of the file of the program (return: str ("" if the path is unknown))
                        get_process_directory: method used for get the folder where the program works (return: str ("" if the folder is unknown))
                        get_process_command: method used for get the command which started the program (return: list of str ([] if the command is unknown))
                        get_process_start_datetime: method used for get the datetime of the start of the program, in UTC (return: datetime (None if the start is unknown))
                        get_process_memory_usage: method used for get the memory (RAM) used by the program, in bytes (return: int (-1 if the memory is unknown))
                        get_process_processor_usage: method used for get the usage of the processor by the program, in percentage of one thread of the processor (return: float (-1.0 if the usage is unknown))
                        get_process_parent: method used for get the number of the process which started the program (return: int (UNKNOWN_PROCESS_PID if the parent is unknown or ended))
                        get_process_children: method used for get the numbers of the processes started by the program (return: list of int (sorted, [] if the program has no child))
                        get_process_exit_code: method used for get the code given by a program when it ended: 0 if all is good, another number if it failed (return: int (None if the program is in progress, or if it was not started by the tool))
                        get_senna_process_mark: method used for get the mark written by start_process in a program (return: str ("" if the program has no mark, or if the computer refuses to give it))
                        get_senna_process_starter: method used for get the name of the program of senna which started a program (return: str ("" if it was not started by senna))
                        get_process_informations: method used for get all the informations of the program in one time (return: dict ({} if the program is not in progress))

                    is methods:
                        is_process_suspended: method used for know if the program is suspended: it is in memory but it does nothing (return: bool)
                        is_process_protected: method used for know if the program must never be stopped or suspended: senna itself and the heart of the operating system (return: bool (False if the process is not found))
                        is_senna_process: method used for know if the program was started by senna, or if it is the current program (return: bool)
                        is_senna_process_child: method used for know if the program was started by a program of senna without start_process: it received the mark of its parent (return: bool)
                        is_windows_script: method used for know if the program is a script executed by the terminal of Windows (.bat, .cmd) (return: bool (always False on the other systems))

                    set methods:
                        set_senna_program_name: method used for choose the name of the current program, written in the mark of the programs that it starts (return: bool)

                    process manipulation methods:
                        start_process: method used for start a program: it works in the background, and it continues if senna ends (return: int (number of the process, UNKNOWN_PROCESS_PID if the program can not be started))
                        stop_process: method used for ask to a program to stop: it can save its work before the end (return: bool (True if the program is ended))
                        kill_process: method used for stop immediately a program: it can not refuse, and it can not save its work (return: bool (True if the program is ended))
                        restart_process: method used for stop a program and start it again with the same command, in the same folder (return: int (new number of the process, UNKNOWN_PROCESS_PID if the program is not started again))
                        suspend_process: method used for suspend a program: it stays in memory but it does nothing until resume_process (return: bool (True if the program is suspended))
                        resume_process: method used for resume a suspended program (return: bool (True if the program works again, False if it was not suspended))
                        wait_process: method used for wait for the end of a program: senna does nothing else during this time (return: bool (True if the program is ended or not found, False if it is still in progress after the timeout))

                    process manipulation protection methods:
                        can_process_be_stopped: method used for know if a program can be stopped or suspended: it is in progress and it is not protected (return: bool)
                        can_command_be_started: method used for know if the program of a command is found and accepted by start_process, nothing is started (return: bool)
                        ask_process_to_stop: method used by stop_process for send the stop request to a program, without wait for its end (return: bool (True if the request is sent))
                        change_process_suspension: method used by suspend_process and resume_process for change the state of a program, and wait until the computer does it (return: bool (True if the program has the asked state))

                    started processes methods:
                        create_senna_process_mark: method used by start_process for create the mark of a new program (return: str)
                        remember_started_process: method used by start_process for keep the started program: its exit code and its mark can be read when it ends (return: None)
                        get_started_process_identity: method used for get the identity of a program started by the tool, even if it is already ended (return: str ("" if the program was not started by the tool))
                        update_started_process: method used by find_process and get_process_identity for read the end of a program started by the tool (return: bool (True if the program was started by the tool))
    """

    startedProcesses = {}
    sennaProgramName = ""

    def __init__(self, toolId: int = 1, toolType: str = "processTool", toolName: str = "ProcessTool", toolVersion: str = "1.0.0", toolConfig: dict = None, id: int = 0, readOnly: bool = True, classType: str = "ProcessTool", description: str = BASIC_DESCRIPTION, extraData: dict = None, classId: int = 0, classLevel: int = 0, classCode: int = 0, className: str = "ProcessTool", isActive: bool = True, instanceVersion: int = 1, classDescription: str = BASIC_CLASS_DESCRIPTION, tags: list = None, sourceName: str = BASIC_SOURCE_NAME, timeToLive: int = 0, priority: int = 0):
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
    def check_pid_conformity(pid: int):
        """
            method used for check if a value can be the number of a process: a positive number or 0
            (True and False are refused: python considers them as the numbers 1 and 0)

                return:
                    bool
        """
        pidIsConform = False

        if ProcessTool.check_attribute_type_conformity(pid, int) and ProcessTool.check_attribute_type_conformity(pid, bool) == False:
            if pid >= 0:
                pidIsConform = True

        return pidIsConform

    @staticmethod
    def check_timeout_conformity(timeout):
        """
            method used for check if a value can be a maximum duration, in seconds: a positive number or 0

                return:
                    bool
        """
        timeoutIsConform = False

        if ProcessTool.check_attribute_type_conformity(timeout, (int, float)) and ProcessTool.check_attribute_type_conformity(timeout, bool) == False:
            # nan ("not a number") is never bigger than 0: it is refused too
            if timeout >= 0:
                timeoutIsConform = True

        return timeoutIsConform

    @staticmethod
    def check_command_conformity(command: list):
        """
            method used for check if a command can be executed: a list which contains the program, then each of its arguments
            (example: ["python", "main.py"], a text like "python main.py" is refused: a terminal could execute hidden commands)

                return:
                    bool
        """
        commandIsConform = False

        if ProcessTool.check_attribute_type_conformity(command, list) and len(command) > 0:
            if all(ProcessTool.check_attribute_type_conformity(element, str) for element in command):
                if command[0].strip() != "":
                    commandIsConform = True

        return commandIsConform

    @staticmethod
    def check_program_name_conformity(programName: str):
        """
            method used for check if a value can be the name of a program which uses senna: a short text without invisible character
            (the name is written in the logs: a line break could write a false line)

                return:
                    bool
        """
        programNameIsConform = False

        if ProcessTool.check_attribute_type_conformity(programName, str):
            if 0 < len(programName) <= MAX_PROGRAM_NAME_LENGTH and programName == programName.strip() and programName.isprintable():
                programNameIsConform = True

        return programNameIsConform

    @staticmethod
    def process_exists(pid: int, processIdentity: str = ""):
        """
            method used for check if a program is in progress on the computer
            (a program which is ended but still in the list of Linux or macOS, a "zombie", does not exist anymore)

                return:
                    bool
        """
        exists = False
        process = ProcessTool.find_process(pid, processIdentity)

        if process is not None:
            try:
                exists = process.status() not in ENDED_PROCESS_STATUS
            except psutil.NoSuchProcess:
                exists = False
            except Exception:
                # the computer refuses to give the status: the program is there
                exists = True

        return exists

    """find methods"""
    @staticmethod
    def find_process(pid: int, processIdentity: str = ""):
        """
            method used for find a process of the computer
            (the computer gives the number of an ended program to a new one: with an identity, the new program is never taken for the old one)

                return:
                    psutil.Process (None if the process is not found, or if it is another program)
        """
        process = None

        if ProcessTool.check_pid_conformity(pid) and ProcessTool.check_attribute_type_conformity(processIdentity, str):
            # a program started by the tool and ended is removed from the list of the computer
            ProcessTool.update_started_process(pid)

            if processIdentity == "" or ProcessTool.get_process_identity(pid) == processIdentity:
                try:
                    process = psutil.Process(pid)
                except Exception:
                    process = None

        return process

    @staticmethod
    def find_processes_by_name(processName: str):
        """
            method used for find the programs which have a name
            (the case is ignored, and ".exe" can be forgotten: "python" finds "python.exe" on Windows)

                return:
                    list of int (sorted numbers of the processes, [] if nothing is found)
        """
        processes = []

        if ProcessTool.check_attribute_type_conformity(processName, str) and processName.strip() != "":
            searchedName = processName.strip().lower().removesuffix(".exe")

            for pid in ProcessTool.get_processes():
                if ProcessTool.get_process_name(pid).lower().removesuffix(".exe") == searchedName:
                    processes.append(pid)

        return processes

    @staticmethod
    def find_processes_by_command(command: list, directory: str = ""):
        """
            method used for find the programs already started with a command, in the same way as start_process
                - only the programs of the current user are given: another user can have its own copy of the program
                - the folder where the program works must be the same: "main.py" is another program in another folder
                - the children of a program found are not given: some programs start copies of themselves

            (a program which changes its folder or its command after its start is not found)

                return:
                    list of int (sorted numbers of the processes, [] if nothing is found)
        """
        processes = []

        if ProcessTool.can_command_be_started(command, directory):
            # "" is the current folder, like in start_process
            workingDirectory = FolderTool.get_folder_path(directory if directory != "" else os.getcwd())
            programPath = ProcessTool.find_program(command[0], FolderTool.get_folder_path(directory))
            interpreter = ProcessTool.get_script_interpreter(programPath)
            currentUser = ProcessTool.get_process_user(ProcessTool.get_current_process_pid())
            foundPids = []

            for pid in ProcessTool.get_processes():
                runningCommand = ProcessTool.get_process_command(pid)
                isSameCommand = False

                # the program can be written with its path or with its name ("/usr/bin/python3" or "python3")
                if runningCommand in ([programPath] + command[1:], command):
                    isSameCommand = True

                # "/home/pi/main.py" is executed by the computer like "python3 /home/pi/main.py"
                elif interpreter != "" and runningCommand[-len(command):] == [programPath] + command[1:]:
                    isSameCommand = os.path.basename(runningCommand[0]) == interpreter

                if isSameCommand and currentUser != "" and ProcessTool.get_process_user(pid) == currentUser:
                    if FolderTool.is_same_folder(ProcessTool.get_process_directory(pid), workingDirectory):
                        foundPids.append(pid)

            for pid in foundPids:
                if ProcessTool.get_process_parent(pid) not in foundPids and ProcessTool.process_exists(pid):
                    processes.append(pid)

        return processes

    @staticmethod
    def find_senna_processes():
        """
            method used for find the programs started by senna, the current program included
            (SennaProcess gives the informations of each program: [SennaProcess(processPid=pid) for pid in ProcessTool.find_senna_processes()])

                return:
                    list of int (sorted numbers of the processes)
        """
        processes = []

        for pid in ProcessTool.get_processes():
            if ProcessTool.is_senna_process(pid) and ProcessTool.process_exists(pid):
                processes.append(pid)

        return processes

    @staticmethod
    def find_external_processes():
        """
            method used for find the programs which were not started by senna: started by the system or by the user
            (ExternalProcess gives the informations of each program: [ExternalProcess(processPid=pid) for pid in ProcessTool.find_external_processes()])

                return:
                    list of int (sorted numbers of the processes)
        """
        processes = []

        for pid in ProcessTool.get_processes():
            if ProcessTool.is_senna_process(pid) == False and ProcessTool.process_exists(pid):
                processes.append(pid)

        return processes

    @staticmethod
    def find_program(programName: str, directory: str = ""):
        """
            method used for find the file of a program, like the terminal does
                - a name ("python") is searched in the folders of the programs of the computer (PATH)
                - a path ("tools/program") is searched from the directory

            (a program is never searched by its name in the current folder: a false program could be there)

                return:
                    str (absolute path, "" if the program is not found)
        """
        programPath = ""

        if ProcessTool.check_attribute_type_conformity(programName, str) and ProcessTool.check_attribute_type_conformity(directory, str):
            if programName.strip() != "":
                try:
                    if os.path.dirname(programName) != "":
                        # the path is absolute: the result is the same on all the systems, whatever the current folder
                        foundPath = shutil.which(os.path.abspath(os.path.join(directory, programName)))
                    else:
                        foundPath = shutil.which(programName)

                    if foundPath is not None and os.path.isabs(foundPath):
                        programPath = foundPath
                except Exception:
                    programPath = ""

        return programPath

    """get methods"""
    @staticmethod
    def get_processes():
        """
            method used for get all the programs in progress on the computer

                return:
                    list of int (sorted numbers of the processes, [] if the computer refuses to give them)
        """
        processes = []

        try:
            processes = sorted(psutil.pids())
        except Exception:
            processes = []

        return processes

    @staticmethod
    def get_current_process_pid():
        """
            method used for get the number of the process which executes senna

                return:
                    int
        """
        return os.getpid()

    @staticmethod
    def get_senna_program_name():
        """
            method used for get the name of the current program, written in the mark of the programs that it starts
                - the name chosen with set_senna_program_name
                - or the name of its file: "server.py" gives "server", "homeAutomationServer/main.py" gives "homeAutomationServer"

                return:
                    str (BASIC_PROGRAM_NAME if the name can not be deduced)
        """
        programName = ProcessTool.sennaProgramName

        if ProcessTool.check_program_name_conformity(programName) == False:
            # file executed by python, it does not exist if python is used directly in a terminal
            programPath = getattr(sys.modules.get("__main__"), "__file__", None)

            if ProcessTool.check_attribute_type_conformity(programPath, str):
                programPath = os.path.abspath(programPath)
                programName = os.path.splitext(os.path.basename(programPath))[0]

                if programName in GENERIC_PROGRAM_FILE_NAMES:
                    programName = os.path.basename(os.path.dirname(programPath))

        if ProcessTool.check_program_name_conformity(programName) == False:
            programName = BASIC_PROGRAM_NAME

        return programName

    @staticmethod
    def get_python_path():
        """
            method used for get the path of the python which executes senna
            (used for start another python program in the same way on all the systems: [ProcessTool.get_python_path(), "main.py"])

                return:
                    str ("" if the path is unknown)
        """
        pythonPath = ""

        if sys.executable is not None:
            pythonPath = sys.executable

        return pythonPath

    @staticmethod
    def get_real_python_path(programPath: str):
        """
            method used by start_process for get the real python of a virtual environment of Windows
                - the python.exe of a virtual environment only starts another python.exe, the real one: the program would have two processes
                - when only the first one is stopped, the real one can continue alone: start_process starts it directly

                return:
                    str ("" if the program can be started directly: other program, other system, or no virtual environment)
        """
        realPythonPath = ""

        if platform.system() == "Windows" and ProcessTool.check_attribute_type_conformity(programPath, str):
            pythonPath = ProcessTool.get_python_path()
            # value given by python on Windows, used in the same way by its multiprocessing module
            basePythonPath = getattr(sys, "_base_executable", None)

            # normcase: Windows ignores the capital letters of a path
            if pythonPath != "" and os.path.normcase(programPath) == os.path.normcase(pythonPath):
                if basePythonPath and os.path.normcase(basePythonPath) != os.path.normcase(pythonPath):
                    realPythonPath = basePythonPath

        return realPythonPath

    @staticmethod
    def get_script_interpreter(programPath: str):
        """
            method used for get the name of the program which executes a script, written on its first line on Linux and macOS
            (example: "#!/usr/bin/env python3" and "#!/usr/bin/python3 -u" give "python3")

                return:
                    str ("" if the file is not a script, or if it can not be read)
        """
        interpreter = ""

        try:
            with open(programPath, "rb") as programFile:
                # a compiled program has no line: only the beginning is read
                firstLine = programFile.readline(FILE_CHUNK_SIZE)

            if firstLine.startswith(b"#!"):
                words = firstLine[2:].decode(BYTES_ENCODING).split()

                # env searches the program in the folders of the computer: the name is after it
                if len(words) > 1 and os.path.basename(words[0]) == "env":
                    words = [word for word in words[1:] if word.startswith("-") == False]

                if len(words) > 0:
                    interpreter = os.path.basename(words[0])
        except Exception:
            interpreter = ""

        return interpreter

    @staticmethod
    def get_process_identity(pid: int):
        """
            method used for get a text which recognizes a process: two programs which had the same number do not have the same identity
                - on Linux: last start of the computer and position of the start of the program since it
                  (it does not change when the hour of the computer is corrected, a Raspberry Pi without clock corrects it after each start)
                - on the other systems: datetime of the start of the program

                return:
                    str ("" if the process is not found)
        """
        processIdentity = ""

        if ProcessTool.check_pid_conformity(pid):
            # an ended program started by the tool is removed from the list of the computer
            ProcessTool.update_started_process(pid)

            try:
                if platform.system() == "Linux":
                    # the name of the program is between brackets and can contain anything: the informations are read after the last bracket
                    informations = OperatingSystemTool.read_system_file(f"/proc/{pid}/stat").rpartition(")")[2].split()
                    processIdentity = f"{OperatingSystemTool.read_system_file(BOOT_ID_FILE_PATH)}:{informations[19]}"
                else:
                    processIdentity = f"{psutil.Process(pid).create_time():.3f}"
            except Exception:
                processIdentity = ""

        return processIdentity

    @staticmethod
    def read_process_value(pid: int, processIdentity: str, valueName: str, defaultValue):
        """
            method used by the get methods for read a value of a process with psutil

                return:
                    value (defaultValue if the process is not found or if the computer refuses to give the value)
        """
        value = defaultValue
        process = ProcessTool.find_process(pid, processIdentity)

        if process is not None:
            try:
                readValue = getattr(process, valueName)()

                if readValue is not None:
                    value = readValue
            except Exception:
                value = defaultValue

        return value

    @staticmethod
    def get_process_name(pid: int, processIdentity: str = ""):
        """
            method used for get the name of the program ("python3", "python.exe" on Windows)

                return:
                    str ("" if the name is unknown)
        """
        return ProcessTool.read_process_value(pid, processIdentity, "name", "")

    @staticmethod
    def get_process_status(pid: int, processIdentity: str = ""):
        """
            method used for get the status of the program ("running", "sleeping", "stopped"...)

                return:
                    str ("" if the status is unknown)
        """
        return ProcessTool.read_process_value(pid, processIdentity, "status", "")

    @staticmethod
    def get_process_user(pid: int, processIdentity: str = ""):
        """
            method used for get the name of the user who started the program

                return:
                    str ("" if the user is unknown)
        """
        return ProcessTool.read_process_value(pid, processIdentity, "username", "")

    @staticmethod
    def get_process_program_path(pid: int, processIdentity: str = ""):
        """
            method used for get the path of the file of the program

                return:
                    str ("" if the path is unknown)
        """
        return ProcessTool.read_process_value(pid, processIdentity, "exe", "")

    @staticmethod
    def get_process_directory(pid: int, processIdentity: str = ""):
        """
            method used for get the folder where the program works

                return:
                    str ("" if the folder is unknown)
        """
        return ProcessTool.read_process_value(pid, processIdentity, "cwd", "")

    @staticmethod
    def get_process_command(pid: int, processIdentity: str = ""):
        """
            method used for get the command which started the program
            (its arguments can contain a password: never write it in an event, an error or a log)

                return:
                    list of str ([] if the command is unknown)
        """
        return ProcessTool.read_process_value(pid, processIdentity, "cmdline", [])

    @staticmethod
    def get_process_start_datetime(pid: int, processIdentity: str = ""):
        """
            method used for get the datetime of the start of the program, in UTC

                return:
                    datetime (None if the start is unknown)
        """
        startDatetime = None
        timestamp = ProcessTool.read_process_value(pid, processIdentity, "create_time", None)

        if timestamp is not None:
            startDatetime = TimeTool.timestamp_to_utc_datetime(timestamp)

        return startDatetime

    @staticmethod
    def get_process_memory_usage(pid: int, processIdentity: str = ""):
        """
            method used for get the memory (RAM) used by the program, in bytes

                return:
                    int (-1 if the memory is unknown)
        """
        memoryUsage = -1
        memoryInformations = ProcessTool.read_process_value(pid, processIdentity, "memory_info", None)

        if memoryInformations is not None:
            memoryUsage = int(memoryInformations.rss)

        return memoryUsage

    @staticmethod
    def get_process_processor_usage(pid: int, processIdentity: str = ""):
        """
            method used for get the usage of the processor by the program, in percentage of one thread of the processor
            (200.0: the program uses two threads completely, the method waits during the measure: PROCESSOR_MEASURE_DURATION)

                return:
                    float (-1.0 if the usage is unknown)
        """
        processorUsage = -1.0
        process = ProcessTool.find_process(pid, processIdentity)

        if process is not None:
            try:
                processorUsage = float(process.cpu_percent(interval=PROCESSOR_MEASURE_DURATION))
            except Exception:
                processorUsage = -1.0

        return processorUsage

    @staticmethod
    def get_process_parent(pid: int, processIdentity: str = ""):
        """
            method used for get the number of the process which started the program

                return:
                    int (UNKNOWN_PROCESS_PID if the parent is unknown or ended)
        """
        parentPid = UNKNOWN_PROCESS_PID
        parent = ProcessTool.read_process_value(pid, processIdentity, "parent", None)

        if parent is not None:
            parentPid = parent.pid

        return parentPid

    @staticmethod
    def get_process_children(pid: int, processIdentity: str = ""):
        """
            method used for get the numbers of the processes started by the program

                return:
                    list of int (sorted, [] if the program has no child)
        """
        return sorted(child.pid for child in ProcessTool.read_process_value(pid, processIdentity, "children", []))

    @staticmethod
    def get_process_exit_code(pid: int, processIdentity: str = ""):
        """
            method used for get the code given by a program when it ended: 0 if all is good, another number if it failed
            (on Linux and macOS, a program stopped by a signal has a negative code: -9 if it was killed)

                return:
                    int (None if the program is in progress, or if it was not started by the tool)
        """
        exitCode = None

        if ProcessTool.check_pid_conformity(pid):
            startedProcess = ProcessTool.startedProcesses.get(pid)

            if startedProcess is not None and (processIdentity == "" or startedProcess["identity"] == processIdentity):
                exitCode = startedProcess["process"].poll()

        return exitCode

    @staticmethod
    def get_senna_process_mark(pid: int, processIdentity: str = ""):
        """
            method used for get the mark written by start_process in a program
                - a program started by the current program: its mark is in memory, even if the program is ended
                - another program: its mark is read in its environment
            (the environment can contain passwords: only the mark is kept)

                return:
                    str ("" if the program has no mark, or if the computer refuses to give it)
        """
        mark = ""

        if ProcessTool.check_pid_conformity(pid) and ProcessTool.check_attribute_type_conformity(processIdentity, str):
            identity = processIdentity

            if identity == "":
                identity = ProcessTool.get_process_identity(pid)

            startedProcess = ProcessTool.startedProcesses.get(pid)

            # identity unknown: the program is ended and no other program received its number
            if startedProcess is not None and identity in ("", startedProcess["identity"]):
                mark = startedProcess["mark"]
            else:
                mark = ProcessTool.read_process_value(pid, identity, "environ", {}).get(SENNA_PROCESS_MARK, "")

            # another program could have written anything
            if ProcessTool.check_program_name_conformity(unquote(mark.partition(":")[2])) == False:
                mark = ""

        return mark

    @staticmethod
    def get_senna_process_starter(pid: int, processIdentity: str = ""):
        """
            method used for get the name of the program of senna which started a program

                return:
                    str ("" if it was not started by senna)
        """
        return unquote(ProcessTool.get_senna_process_mark(pid, processIdentity).partition(":")[2])

    @staticmethod
    def get_process_informations(pid: int, processIdentity: str = "", includeProcessorUsage: bool = False):
        """
            method used for get all the informations of the program in one time
            (the command is not given: its arguments can contain a password)

                return:
                    dict ({} if the program is not in progress)
        """
        informations = {}

        if ProcessTool.process_exists(pid, processIdentity):
            identity = processIdentity

            if identity == "":
                identity = ProcessTool.get_process_identity(pid)

            informations = {
                "pid": pid,
                "identity": identity,
                "name": ProcessTool.get_process_name(pid, identity),
                "status": ProcessTool.get_process_status(pid, identity),
                "user": ProcessTool.get_process_user(pid, identity),
                "programPath": ProcessTool.get_process_program_path(pid, identity),
                "directory": ProcessTool.get_process_directory(pid, identity),
                "startDatetime": ProcessTool.get_process_start_datetime(pid, identity),
                "memoryUsage": ProcessTool.get_process_memory_usage(pid, identity),
                "processorUsage": -1.0,
                "parentPid": ProcessTool.get_process_parent(pid, identity),
                "childrenPids": ProcessTool.get_process_children(pid, identity),
                "isProtected": ProcessTool.is_process_protected(pid)
            }

            # the measure is long: it is only done if it is asked
            if includeProcessorUsage == True:
                informations["processorUsage"] = ProcessTool.get_process_processor_usage(pid, identity)

        return informations

    """is methods"""
    @staticmethod
    def is_process_suspended(pid: int, processIdentity: str = ""):
        """
            method used for know if the program is suspended: it is in memory but it does nothing

                return:
                    bool
        """
        return ProcessTool.get_process_status(pid, processIdentity) in SUSPENDED_PROCESS_STATUS

    @staticmethod
    def is_process_protected(pid: int):
        """
            method used for know if the program must never be stopped or suspended: senna itself and the heart of the operating system
            (a program whose name is unknown is protected: it is never stopped by mistake)

                return:
                    bool (False if the process is not found)
        """
        isProtected = False

        if ProcessTool.find_process(pid) is not None:
            systemName = platform.system()
            processName = ProcessTool.get_process_name(pid).lower()

            if pid == ProcessTool.get_current_process_pid():
                isProtected = True
            elif pid <= PROTECTED_PROCESS_PIDS.get(systemName, 1):
                isProtected = True
            elif processName == "" or processName in PROTECTED_PROCESS_NAMES.get(systemName, []):
                isProtected = True
            elif systemName == "Linux" and ProcessTool.get_process_parent(pid) == LINUX_KERNEL_PID:
                isProtected = True

        return isProtected

    @staticmethod
    def is_senna_process(pid: int, processIdentity: str = ""):
        """
            method used for know if the program was started by senna, or if it is the current program

                return:
                    bool
        """
        isSennaProcess = False

        if ProcessTool.check_pid_conformity(pid):
            if pid == ProcessTool.get_current_process_pid() and ProcessTool.find_process(pid, processIdentity) is not None:
                isSennaProcess = True
            elif ProcessTool.get_senna_process_mark(pid, processIdentity) != "":
                isSennaProcess = True

        return isSennaProcess

    @staticmethod
    def is_senna_process_child(pid: int, processIdentity: str = ""):
        """
            method used for know if the program was started by a program of senna without start_process: it received the mark of its parent
            (example: a web browser started by senna starts itself many small programs)
            (if its parent is ended, the program is not considered as a child anymore)

                return:
                    bool
        """
        isChild = False
        mark = ProcessTool.get_senna_process_mark(pid, processIdentity)

        if mark != "":
            # each start creates another mark: two programs with the same mark come from the same start
            if ProcessTool.get_senna_process_mark(ProcessTool.get_process_parent(pid, processIdentity)) == mark:
                isChild = True

        return isChild

    @staticmethod
    def is_windows_script(programPath: str):
        """
            method used for know if the program is a script executed by the terminal of Windows (.bat, .cmd)
            (Windows ignores the spaces and the dots at the end of a name: "script.bat. " is a script too)

                return:
                    bool (always False on the other systems)
        """
        isScript = False

        if platform.system() == "Windows" and ProcessTool.check_attribute_type_conformity(programPath, str):
            isScript = programPath.rstrip(" .").lower().endswith(WINDOWS_SCRIPT_EXTENSIONS)

        return isScript

    """set methods"""
    @staticmethod
    def set_senna_program_name(programName: str):
        """
            method used for choose the name of the current program, written in the mark of the programs that it starts
            (to do at the start of the program: the programs already started keep the old name)

                return:
                    bool (False if the name is not conform)
        """
        success = False

        if ProcessTool.check_program_name_conformity(programName):
            ProcessTool.sennaProgramName = programName
            success = True

        return success

    """process manipulation methods"""
    @staticmethod
    def start_process(command: list, directory: str = ""):
        """
            method used for start a program: it works in the background, and it continues if senna ends
            (command: ["python", "main.py"], directory: folder where the program works, "" for the current folder)
            (the texts written by the program on the screen are ignored: it must have its own log)

                return:
                    int (number of the process, UNKNOWN_PROCESS_PID if the program can not be started)
        """
        pid = UNKNOWN_PROCESS_PID

        if ProcessTool.can_command_be_started(command, directory):
            workingDirectory = FolderTool.get_folder_path(directory)
            mark = ProcessTool.create_senna_process_mark()

            try:
                programPath = ProcessTool.find_program(command[0], workingDirectory)
                environment = os.environ | {SENNA_PROCESS_MARK: mark}
                realPythonPath = ProcessTool.get_real_python_path(programPath)

                if realPythonPath != "":
                    # the real python reads this value for find its virtual environment and its libraries
                    environment[PYTHON_LAUNCHER_VARIABLE] = programPath

                # never shell=True: each argument stays a simple text, whatever its content
                # start_new_session: on Linux and macOS, ctrl+c in the terminal of senna does not stop the program
                # CREATE_NO_WINDOW: on Windows, no black window is opened (this value only exists on Windows)
                # executable: file really started when it is not the one written in the command, see get_real_python_path
                # env: the program receives the same environment as senna, with its own mark
                process = subprocess.Popen(
                    [programPath] + command[1:],
                    executable=realPythonPath if realPythonPath != "" else None,
                    cwd=workingDirectory if workingDirectory != "" else None,
                    stdin=subprocess.DEVNULL,
                    stdout=subprocess.DEVNULL,
                    stderr=subprocess.DEVNULL,
                    env=environment,
                    start_new_session=True,
                    creationflags=getattr(subprocess, "CREATE_NO_WINDOW", 0)
                )

                ProcessTool.remember_started_process(process, mark)
                pid = process.pid
            except Exception:
                pid = UNKNOWN_PROCESS_PID

        return pid

    @staticmethod
    def stop_process(pid: int, processIdentity: str = "", timeout: float = PROCESS_STOP_TIMEOUT, forceStop: bool = False):
        """
            method used for ask to a program to stop: it can save its work before the end
                - the method waits for the end of the program, timeout is the maximum duration in seconds
                - forceStop: True for kill the program if it does not stop by itself
                - on Windows, only the programs with a window can be asked to stop: the others need forceStop

                return:
                    bool (True if the program is ended)
        """
        success = False

        if ProcessTool.check_timeout_conformity(timeout) and ProcessTool.can_process_be_stopped(pid, processIdentity):
            identity = processIdentity

            # without identity, the program found now is the one to stop until the end of the method
            if identity == "":
                identity = ProcessTool.get_process_identity(pid)

            if ProcessTool.ask_process_to_stop(pid, identity):
                success = ProcessTool.wait_process(pid, identity, timeout)

            if success == False:
                if ProcessTool.process_exists(pid, identity) == False:
                    success = True
                elif forceStop == True:
                    success = ProcessTool.kill_process(pid, identity, timeout)

        return success

    @staticmethod
    def kill_process(pid: int, processIdentity: str = "", timeout: float = PROCESS_STOP_TIMEOUT):
        """
            method used for stop immediately a program: it can not refuse, and it can not save its work

                return:
                    bool (True if the program is ended)
        """
        success = False

        if ProcessTool.check_timeout_conformity(timeout) and ProcessTool.can_process_be_stopped(pid, processIdentity):
            identity = processIdentity

            if identity == "":
                identity = ProcessTool.get_process_identity(pid)

            process = ProcessTool.find_process(pid, identity)

            if process is not None:
                try:
                    process.kill()
                    success = ProcessTool.wait_process(pid, identity, timeout)
                except Exception:
                    # the program can end by itself just before
                    success = ProcessTool.process_exists(pid, identity) == False

        return success

    @staticmethod
    def restart_process(pid: int, processIdentity: str = "", timeout: float = PROCESS_STOP_TIMEOUT, forceStop: bool = False):
        """
            method used for stop a program and start it again with the same command, in the same folder
                - the program is not stopped if it can not be started again (unknown command, program not found...)
                - a program of another user is refused: it would be started again with the rights of senna

                return:
                    int (new number of the process, UNKNOWN_PROCESS_PID if the program is not started again)
        """
        newPid = UNKNOWN_PROCESS_PID

        if ProcessTool.process_exists(pid, processIdentity):
            command = ProcessTool.get_process_command(pid, processIdentity)
            directory = ProcessTool.get_process_directory(pid, processIdentity)
            user = ProcessTool.get_process_user(pid, processIdentity)

            if user != "" and user == ProcessTool.get_process_user(ProcessTool.get_current_process_pid()):
                if directory != "" and ProcessTool.can_command_be_started(command, directory):
                    if ProcessTool.stop_process(pid, processIdentity, timeout, forceStop):
                        newPid = ProcessTool.start_process(command, directory)

        return newPid

    @staticmethod
    def suspend_process(pid: int, processIdentity: str = ""):
        """
            method used for suspend a program: it stays in memory but it does nothing until resume_process

                return:
                    bool (True if the program is suspended)
        """
        success = False

        if ProcessTool.can_process_be_stopped(pid, processIdentity):
            success = ProcessTool.change_process_suspension(pid, processIdentity, True)

        return success

    @staticmethod
    def resume_process(pid: int, processIdentity: str = ""):
        """
            method used for resume a suspended program

                return:
                    bool (True if the program works again, False if it was not suspended)
        """
        success = False

        if ProcessTool.is_process_suspended(pid, processIdentity):
            success = ProcessTool.change_process_suspension(pid, processIdentity, False)

        return success

    @staticmethod
    def wait_process(pid: int, processIdentity: str = "", timeout: float = None):
        """
            method used for wait for the end of a program: senna does nothing else during this time
            (timeout: maximum duration in seconds, None for wait without limit)

                return:
                    bool (True if the program is ended or not found, False if it is still in progress after the timeout)
        """
        isEnded = False

        if ProcessTool.check_pid_conformity(pid) and ProcessTool.check_attribute_type_conformity(processIdentity, str):
            if timeout is None or ProcessTool.check_timeout_conformity(timeout):
                identity = processIdentity

                if identity == "":
                    identity = ProcessTool.get_process_identity(pid)

                # monotonic: this clock is not modified when the hour of the computer is corrected
                startTime = time.monotonic()
                isEnded = ProcessTool.process_exists(pid, identity) == False

                while isEnded == False and (timeout is None or time.monotonic() - startTime < timeout):
                    time.sleep(PROCESS_CHECK_INTERVAL)
                    isEnded = ProcessTool.process_exists(pid, identity) == False

        return isEnded

    """process manipulation protection methods"""
    @staticmethod
    def can_process_be_stopped(pid: int, processIdentity: str = ""):
        """
            method used for know if a program can be stopped or suspended: it is in progress and it is not protected

                return:
                    bool
        """
        canBeStopped = False

        if ProcessTool.process_exists(pid, processIdentity):
            if ProcessTool.is_process_protected(pid) == False:
                canBeStopped = True

        return canBeStopped

    @staticmethod
    def can_command_be_started(command: list, directory: str = ""):
        """
            method used for know if the program of a command is found and accepted by start_process, nothing is started

                return:
                    bool
        """
        canBeStarted = False

        if ProcessTool.check_command_conformity(command) and ProcessTool.check_attribute_type_conformity(directory, str):
            if directory == "" or FolderTool.folder_exists(directory):
                programPath = ProcessTool.find_program(command[0], FolderTool.get_folder_path(directory))

                if programPath != "" and ProcessTool.is_windows_script(programPath) == False:
                    canBeStarted = True

        return canBeStarted

    @staticmethod
    def ask_process_to_stop(pid: int, processIdentity: str = ""):
        """
            method used by stop_process for send the stop request to a program, without wait for its end

                return:
                    bool (True if the request is sent)
        """
        requestIsSent = False
        process = ProcessTool.find_process(pid, processIdentity)

        if process is not None:
            try:
                if platform.system() == "Windows":
                    # psutil would kill the program: only taskkill (without /F) asks to its window to close
                    commandPath = os.path.join(os.environ.get("SystemRoot", "C:\\Windows"), "System32", "taskkill.exe")
                    result = subprocess.run(
                        [commandPath, "/PID", str(pid)],
                        stdin=subprocess.DEVNULL,
                        stdout=subprocess.DEVNULL,
                        stderr=subprocess.DEVNULL,
                        timeout=WINDOWS_COMMAND_TIMEOUT,
                        creationflags=getattr(subprocess, "CREATE_NO_WINDOW", 0)
                    )
                    requestIsSent = result.returncode == 0
                else:
                    isSuspended = ProcessTool.is_process_suspended(pid, processIdentity)
                    process.terminate()
                    requestIsSent = True

                    # a suspended program only receives the request when it works again
                    if isSuspended:
                        process.resume()
            except Exception:
                requestIsSent = False

        return requestIsSent

    @staticmethod
    def change_process_suspension(pid: int, processIdentity: str, isSuspended: bool):
        """
            method used by suspend_process and resume_process for change the state of a program, and wait until the computer does it

                return:
                    bool (True if the program has the asked state)
        """
        success = False
        process = ProcessTool.find_process(pid, processIdentity)

        if process is not None:
            try:
                if isSuspended:
                    process.suspend()
                else:
                    process.resume()

                startTime = time.monotonic()
                success = ProcessTool.is_process_suspended(pid, processIdentity) == isSuspended

                while success == False and time.monotonic() - startTime < PROCESS_SUSPENSION_TIMEOUT:
                    time.sleep(PROCESS_CHECK_INTERVAL)
                    success = ProcessTool.is_process_suspended(pid, processIdentity) == isSuspended
            except Exception:
                success = False

        return success

    """started processes methods"""
    @staticmethod
    def create_senna_process_mark():
        """
            method used by start_process for create the mark of a new program: "unique text:name of the current program"
            (the special characters of the name are converted: all the systems accept the mark)

                return:
                    str
        """
        return f"{uuid.uuid4().hex}:{quote(ProcessTool.get_senna_program_name())}"

    @staticmethod
    def remember_started_process(process: subprocess.Popen, mark: str = ""):
        """
            method used by start_process for keep the started program: its exit code and its mark can be read when it ends
            (only the last ended programs are kept: MAX_ENDED_PROCESSES)

                return:
                    None
        """
        ProcessTool.startedProcesses.pop(process.pid, None)
        ProcessTool.startedProcesses[process.pid] = {
            "process": process,
            "identity": ProcessTool.get_process_identity(process.pid),
            "mark": mark
        }

        endedPids = [pid for pid, startedProcess in list(ProcessTool.startedProcesses.items()) if startedProcess["process"].poll() is not None]

        # the oldest programs are at the beginning of the list
        for pid in endedPids[:-MAX_ENDED_PROCESSES]:
            ProcessTool.startedProcesses.pop(pid, None)

    @staticmethod
    def get_started_process_identity(pid: int):
        """
            method used for get the identity of a program started by the tool, even if it is already ended

                return:
                    str ("" if the program was not started by the tool)
        """
        processIdentity = ""

        if ProcessTool.check_pid_conformity(pid):
            startedProcess = ProcessTool.startedProcesses.get(pid)

            if startedProcess is not None:
                processIdentity = startedProcess["identity"]

        return processIdentity

    @staticmethod
    def update_started_process(pid: int):
        """
            method used by find_process and get_process_identity for read the end of a program started by the tool
            (on Linux and macOS, an ended program stays in the list of the computer until the program which started it reads its end)

                return:
                    bool (True if the program was started by the tool)
        """
        isStartedByTool = False
        startedProcess = ProcessTool.startedProcesses.get(pid)

        if startedProcess is not None:
            startedProcess["process"].poll()
            isStartedByTool = True

        return isStartedByTool
