"""extra import"""
import os
import subprocess
import sys
import tempfile
import unittest
from datetime import datetime, timezone
from pathlib import Path
from types import SimpleNamespace
from unittest import mock

import psutil
from freezegun import freeze_time

"""core imports"""
from classes.tools.processTools import processTool as processToolModule
from classes.tools.processTools.processTool import *
from tests.commons.testHelpers.testPrograms import *
from tests.commons.commonClassTests_u import *

class Test_processTool_u(CommonClassTests_u, unittest.TestCase):
    """
        testing class of the ProcessTool

            heritage:
                CommonClassTests_u

            attribute:
                processTool: class to test
                pid: number of a real program started by the test (started only by the tests which need it)

            test list:
                class conformity
                creation

                methods:
                    static methods:
                        init methods
                        check methods
                        find methods
                        get methods
                        is methods
                        set methods
                        process manipulation methods
                        process manipulation protection methods
                        started processes methods

                portability cases (the other systems are simulated):
                    identity of a program on Windows and macOS
                    protected programs of each system
                    scripts of Windows
                    stop request of Windows
                    python of a virtual environment of Windows
    """

    coreClass = ProcessTool

    @freeze_time("0001-01-01 01:01:01")
    def setUp(self):
        self.processTool = ProcessTool(
            id=1,
            toolId=10,
            toolConfig={"timeout": 5},
            readOnly=False,
            description="testDescription",
            extraData={"key": "value"},
            tags=["processToolTag"],
            sourceName="testSource",
            timeToLive=60,
            priority=2
        )
        self.instance = self.processTool

    def start_program(self, command: list = WAITING_COMMAND):
        """
            method used for start a real program, it is always killed at the end of the test
        """
        pid = ProcessTool.start_process(command)
        assert pid > 0
        self.addCleanup(ProcessTool.kill_process, pid, ProcessTool.get_started_process_identity(pid))

        return pid

    def test_class_conformity(self):
        assert isinstance(self.processTool, ProcessTool)
        assert isinstance(self.processTool, Tool)
        assert self.processTool.isConform == True

    def test_creation(self):
        assert self.processTool.toolId == 10
        assert self.processTool.toolType == "processTool"
        assert self.processTool.toolName == "ProcessTool"
        assert self.processTool.toolVersion == "1.0.0"
        assert self.processTool.toolConfig == {"timeout": 5}
        assert self.processTool.classType == "ProcessTool"
        assert self.processTool.className == "ProcessTool"
        assert ProcessTool().readOnly == True

        with self.assertRaises(TypeError):
            ProcessTool(toolId="bad")

    ###static methods###
    """init methods"""
    """check methods"""
    def test_check_pid_conformity(self):
        for pid in [0, 1, 4242]:
            assert ProcessTool.check_pid_conformity(pid) == True
        for pid in [-1, True, False, "1", 1.0, None]:
            assert ProcessTool.check_pid_conformity(pid) == False, pid

    def test_check_timeout_conformity(self):
        for timeout in [0, 1, 2.5]:
            assert ProcessTool.check_timeout_conformity(timeout) == True
        for timeout in [-1, -0.5, float("nan"), True, "1", None]:
            assert ProcessTool.check_timeout_conformity(timeout) == False, timeout

    def test_check_command_conformity(self):
        for command in [["python"], ["python", "main.py", ""]]:
            assert ProcessTool.check_command_conformity(command) == True
        for command in ["python main.py", [], [""], [" "], ["python", 12], ("python",), None]:
            assert ProcessTool.check_command_conformity(command) == False, command

    def test_check_program_name_conformity(self):
        for name in ["homeAutomationServer", "serveur été", "a", "a" * 100]:
            assert ProcessTool.check_program_name_conformity(name) == True, name
        for name in ["", " ", " a", "a ", "a\nb", "a\0b", "a" * 101, 1, None]:
            assert ProcessTool.check_program_name_conformity(name) == False, name

    def test_process_exists(self):
        assert ProcessTool.process_exists(ProcessTool.get_current_process_pid()) == True

        pid = self.start_program()
        assert ProcessTool.process_exists(pid) == True
        assert ProcessTool.process_exists(pid, ProcessTool.get_process_identity(pid)) == True
        assert ProcessTool.process_exists(pid, "other identity") == False
        assert ProcessTool.process_exists("bad") == False

        for status, exists in [("running", True), ("stopped", True), ("zombie", False), ("dead", False)]:
            with mock.patch.object(ProcessTool, "find_process", return_value=mock.Mock(status=mock.Mock(return_value=status))):
                assert ProcessTool.process_exists(pid) == exists, status

        for error, exists in [(psutil.NoSuchProcess(pid), False), (psutil.AccessDenied(pid), True)]:
            with mock.patch.object(ProcessTool, "find_process", return_value=mock.Mock(status=mock.Mock(side_effect=error))):
                assert ProcessTool.process_exists(pid) == exists, error

    """find methods"""
    def test_find_process(self):
        pid = self.start_program()
        identity = ProcessTool.get_process_identity(pid)

        assert ProcessTool.find_process(pid).pid == pid
        assert ProcessTool.find_process(pid, identity).pid == pid
        for badPid, badIdentity in [(pid, "other"), (pid, 123), (-1, ""), ("bad", "")]:
            assert ProcessTool.find_process(badPid, badIdentity) is None

        assert ProcessTool.kill_process(pid) == True
        assert ProcessTool.find_process(pid, identity) is None

        with mock.patch.object(psutil, "Process", side_effect=psutil.NoSuchProcess(pid)):
            assert ProcessTool.find_process(pid) is None

    def test_find_processes_by_name(self):
        pid = self.start_program()
        name = ProcessTool.get_process_name(pid)

        assert pid in ProcessTool.find_processes_by_name(name)
        assert pid in ProcessTool.find_processes_by_name(f" {name.upper()} ")

        # the name of the programs of Windows can be written without its extension
        with (mock.patch.object(ProcessTool, "get_processes", return_value=[11, 12]),
              mock.patch.object(ProcessTool, "get_process_name", side_effect=lambda pid: {11: "Python.exe", 12: "pythonw.exe"}[pid])):
            assert ProcessTool.find_processes_by_name("python") == [11]
            assert ProcessTool.find_processes_by_name("python.exe") == [11]

        for badName in ["programme-absent", "", " ", 123]:
            assert ProcessTool.find_processes_by_name(badName) == []

    def test_find_processes_by_command(self):
        with tempfile.TemporaryDirectory() as directory, tempfile.TemporaryDirectory() as otherDirectory:
            # the argument "searched" is only in this test: the other programs of the computer are not found
            command = [*WAITING_COMMAND, "searched"]
            assert ProcessTool.find_processes_by_command(command, directory) == []

            pid = ProcessTool.start_process(command, directory)
            self.addCleanup(ProcessTool.kill_process, pid)
            assert ProcessTool.find_processes_by_command(command, directory) == [pid]

            # another command, another folder, bad values
            assert ProcessTool.find_processes_by_command([*command, "other"], directory) == []
            assert ProcessTool.find_processes_by_command(command, otherDirectory) == []
            assert ProcessTool.find_processes_by_command(command) == []
            for badCommand in ([], None, "python", ["programme-absent"]):
                assert ProcessTool.find_processes_by_command(badCommand, directory) == [], badCommand

            # program of another user, or user unknown
            with mock.patch.object(ProcessTool, "get_process_user", side_effect=lambda searchedPid: str(searchedPid)):
                assert ProcessTool.find_processes_by_command(command, directory) == []
            with mock.patch.object(ProcessTool, "get_process_user", return_value=""):
                assert ProcessTool.find_processes_by_command(command, directory) == []

            # Windows does not delete the folder of a program in progress
            assert ProcessTool.kill_process(pid) == True
            assert ProcessTool.find_processes_by_command(command, directory) == []

    def test_find_processes_by_command_simulated(self):
        # number of the program: (command, number of its parent)
        programs = {
            101: (["python3", "-u", "/home/pi/main.py", "home"], 1),
            102: (["python3", "-u", "/home/pi/main.py", "home"], 101),
            103: (["nano", "/home/pi/main.py", "home"], 1),
            104: (["/home/pi/main.py", "home"], 1),
            105: ([], 1)
        }

        with (mock.patch.object(ProcessTool, "get_processes", return_value=list(programs)),
              mock.patch.object(ProcessTool, "get_process_command", side_effect=lambda pid: programs[pid][0]),
              mock.patch.object(ProcessTool, "get_process_parent", side_effect=lambda pid: programs[pid][1]),
              mock.patch.object(ProcessTool, "get_process_user", return_value="pi"),
              mock.patch.object(ProcessTool, "process_exists", return_value=True),
              mock.patch.object(ProcessTool, "can_command_be_started", return_value=True),
              mock.patch.object(ProcessTool, "find_program", return_value="/home/pi/main.py"),
              mock.patch.object(FolderTool, "is_same_folder", return_value=True)):
            # script: the child 102 is not given, and a text editor which opens the script is not the script
            with mock.patch.object(ProcessTool, "get_script_interpreter", return_value="python3"):
                assert ProcessTool.find_processes_by_command(["./main.py", "home"]) == [101, 104]

            # not a script: only the exact command is accepted
            with mock.patch.object(ProcessTool, "get_script_interpreter", return_value=""):
                assert ProcessTool.find_processes_by_command(["./main.py", "home"]) == [104]

    def test_get_script_interpreter(self):
        with tempfile.TemporaryDirectory() as directory:
            scriptPath = os.path.join(directory, "script")

            for content, interpreter in [
                (b"#!/usr/bin/python3 -u\nprint(1)", "python3"), (b"#! /bin/sh\n", "sh"), (b"#!/usr/bin/env python3\r\n", "python3"),
                (b"#!/usr/bin/env -S python3 -u\n", "python3"), (b"#!/usr/bin/env\n", "env"), (b"#!\n", ""), (b"#!/usr/bin/env -S\n", ""),
                (b"print(1)", ""), (b"\x7fELF\x00\xff", ""), (b"#!\xff\xfe\n", ""), (b"", "")
            ]:
                with open(scriptPath, "wb") as script:
                    script.write(content)
                assert ProcessTool.get_script_interpreter(scriptPath) == interpreter, content

            assert ProcessTool.get_script_interpreter(directory) == ""

        for badPath in ("", None, "programme-absent"):
            assert ProcessTool.get_script_interpreter(badPath) == ""

    def test_find_senna_and_external_processes(self):
        pid = self.start_program()
        externalPid = start_external_program()
        self.addCleanup(ProcessTool.kill_process, externalPid)
        currentPid = ProcessTool.get_current_process_pid()

        with mock.patch.object(ProcessTool, "get_processes", return_value=[currentPid, pid, externalPid]):
            assert ProcessTool.find_senna_processes() == [currentPid, pid]
            assert ProcessTool.find_external_processes() == [externalPid]

            assert ProcessTool.kill_process(pid) == True
            assert ProcessTool.kill_process(externalPid) == True
            assert ProcessTool.find_senna_processes() == [currentPid]
            assert ProcessTool.find_external_processes() == []

    def test_find_program(self):
        pythonPath = Path(ProcessTool.get_python_path())
        assert ProcessTool.find_program(str(pythonPath)) != ""
        assert ProcessTool.find_program(os.path.join(".", pythonPath.name), str(pythonPath.parent)) == os.path.join(str(pythonPath.parent), pythonPath.name)

        with mock.patch.object(shutil, "which", return_value=str(pythonPath)):
            assert ProcessTool.find_program("python") == str(pythonPath)

        # result of Windows for a program of the current folder
        with mock.patch.object(shutil, "which", return_value=os.path.join(".", "python.exe")):
            assert ProcessTool.find_program("python") == ""

        with mock.patch.object(shutil, "which", side_effect=OSError):
            assert ProcessTool.find_program("python") == ""

        for badName, badDirectory in [("programme-absent", ""), ("", ""), (" ", ""), (12, ""), ("python", 12)]:
            assert ProcessTool.find_program(badName, badDirectory) == ""

    """get methods"""
    def test_get_processes(self):
        processes = ProcessTool.get_processes()
        assert ProcessTool.get_current_process_pid() in processes
        assert processes == sorted(processes)

        with mock.patch.object(psutil, "pids", side_effect=psutil.AccessDenied(1)):
            assert ProcessTool.get_processes() == []

    def test_get_python_path(self):
        assert Path(ProcessTool.get_python_path()).is_file()
        with mock.patch.object(sys, "executable", None):
            assert ProcessTool.get_python_path() == ""

    def test_get_process_identity(self):
        pid = self.start_program()
        otherPid = self.start_program()
        identity = ProcessTool.get_process_identity(pid)

        assert identity != ""
        assert identity == ProcessTool.get_process_identity(pid)
        assert ProcessTool.get_process_identity("bad") == ""

        assert ProcessTool.kill_process(otherPid) == True
        assert ProcessTool.get_process_identity(otherPid) == ""

    def test_get_process_identity_of_each_system(self):
        # Linux: the name of the program can contain brackets and spaces
        informations = " ".join(str(number) for number in range(3, 53))
        systemFiles = {"/proc/42/stat": f"42 (bad) name) {informations}", BOOT_ID_FILE_PATH: "boot-id"}

        with (mock.patch.object(platform, "system", return_value="Linux"),
              mock.patch.object(OperatingSystemTool, "read_system_file", side_effect=lambda filePath: systemFiles.get(filePath, ""))):
            assert ProcessTool.get_process_identity(42) == "boot-id:22"
            assert ProcessTool.get_process_identity(43) == ""

        for systemName in ["Windows", "Darwin"]:
            with (mock.patch.object(platform, "system", return_value=systemName),
                  mock.patch.object(psutil, "Process", return_value=mock.Mock(create_time=mock.Mock(return_value=1766700000.12345)))):
                assert ProcessTool.get_process_identity(42) == "1766700000.123"

    def test_read_process_value(self):
        pid = ProcessTool.get_current_process_pid()

        for result, awaitedValue in [({"return_value": "value"}, "value"), ({"return_value": None}, "default"), ({"side_effect": psutil.AccessDenied(pid)}, "default")]:
            with mock.patch.object(ProcessTool, "find_process", return_value=mock.Mock(cwd=mock.Mock(**result))):
                assert ProcessTool.read_process_value(pid, "", "cwd", "default") == awaitedValue

        assert ProcessTool.read_process_value(-1, "", "cwd", "default") == "default"

    def test_get_methods(self):
        with tempfile.TemporaryDirectory() as directory:
            directory = FolderTool.get_folder_path(directory)
            pid = ProcessTool.start_process(WAITING_COMMAND, directory)
            identity = ProcessTool.get_process_identity(pid)

            try:
                assert ProcessTool.get_process_name(pid, identity).lower().startswith("python")
                assert ProcessTool.get_process_status(pid, identity) != ""
                assert ProcessTool.get_process_user(pid, identity) == ProcessTool.get_process_user(ProcessTool.get_current_process_pid())
                assert Path(ProcessTool.get_process_program_path(pid, identity)).is_file()
                assert FolderTool.is_same_folder(ProcessTool.get_process_directory(pid, identity), directory)
                assert ProcessTool.get_process_command(pid, identity)[1:] == WAITING_COMMAND[1:]
                assert ProcessTool.get_process_memory_usage(pid, identity) > 0
                assert ProcessTool.get_process_processor_usage(pid, identity) >= 0.0
                assert ProcessTool.get_process_parent(pid, identity) == ProcessTool.get_current_process_pid()
                assert pid in ProcessTool.get_process_children(ProcessTool.get_current_process_pid())
                assert ProcessTool.get_process_exit_code(pid, identity) is None

                startDatetime = ProcessTool.get_process_start_datetime(pid, identity)
                assert startDatetime.tzinfo == timezone.utc
                assert abs((datetime.now(timezone.utc) - startDatetime).total_seconds()) < 60
            finally:
                assert ProcessTool.kill_process(pid) == True

    def test_get_methods_without_process(self):
        for pid, identity in [(-1, ""), ("bad", ""), (ProcessTool.get_current_process_pid(), "other identity")]:
            assert ProcessTool.get_process_name(pid, identity) == ""
            assert ProcessTool.get_process_status(pid, identity) == ""
            assert ProcessTool.get_process_user(pid, identity) == ""
            assert ProcessTool.get_process_program_path(pid, identity) == ""
            assert ProcessTool.get_process_directory(pid, identity) == ""
            assert ProcessTool.get_process_command(pid, identity) == []
            assert ProcessTool.get_process_start_datetime(pid, identity) is None
            assert ProcessTool.get_process_memory_usage(pid, identity) == -1
            assert ProcessTool.get_process_processor_usage(pid, identity) == -1.0
            assert ProcessTool.get_process_parent(pid, identity) == -1
            assert ProcessTool.get_process_children(pid, identity) == []
            assert ProcessTool.get_process_exit_code(pid, identity) is None
            assert ProcessTool.get_process_informations(pid, identity) == {}

        with mock.patch.object(ProcessTool, "find_process", return_value=mock.Mock(cpu_percent=mock.Mock(side_effect=psutil.AccessDenied(1)))):
            assert ProcessTool.get_process_processor_usage(42) == -1.0

    def test_get_process_exit_code(self):
        pid = ProcessTool.start_process(FAILING_COMMAND)
        assert ProcessTool.wait_process(pid, timeout=30) == True

        assert ProcessTool.get_process_exit_code(pid) == 3
        assert ProcessTool.get_process_exit_code(pid, ProcessTool.get_started_process_identity(pid)) == 3
        assert ProcessTool.get_process_exit_code(pid, "other identity") is None

    def test_get_process_informations(self):
        pid = self.start_program()
        informations = ProcessTool.get_process_informations(pid)

        assert informations["pid"] == pid
        assert informations["identity"] == ProcessTool.get_process_identity(pid)
        assert informations["name"] == ProcessTool.get_process_name(pid)
        assert informations["processorUsage"] == -1.0
        assert informations["isProtected"] == False
        assert "command" not in informations

        assert ProcessTool.get_process_informations(pid, informations["identity"], includeProcessorUsage=True)["processorUsage"] >= 0.0

    def test_get_senna_program_name(self):
        with mock.patch.object(ProcessTool, "sennaProgramName", ""):
            # (file executed by python, awaited name)
            for programPath, awaitedName in [
                (os.path.join("programs", "server.py"), "server"),
                (os.path.join("homeAutomationServer", "main.py"), "homeAutomationServer"),
                (os.path.join("mediaSystem", "__main__.py"), "mediaSystem"),
                (os.path.join("programs", "bad\nname.py"), "senna"),
                (None, "senna")
            ]:
                with mock.patch.dict(sys.modules, {"__main__": SimpleNamespace(__file__=programPath)}):
                    assert ProcessTool.get_senna_program_name() == awaitedName, programPath

            # python used directly in a terminal
            with mock.patch.dict(sys.modules, {"__main__": SimpleNamespace()}):
                assert ProcessTool.get_senna_program_name() == "senna"

    def test_set_senna_program_name(self):
        with mock.patch.object(ProcessTool, "sennaProgramName", ""):
            assert ProcessTool.set_senna_program_name("homeAutomationServer") == True
            assert ProcessTool.get_senna_program_name() == "homeAutomationServer"

            for badName in ["", "a\nb", 1]:
                assert ProcessTool.set_senna_program_name(badName) == False
            assert ProcessTool.get_senna_program_name() == "homeAutomationServer"

    def test_get_senna_process_mark(self):
        with mock.patch.object(ProcessTool, "sennaProgramName", "serveur été: 1"):
            pid = self.start_program()

        identity = ProcessTool.get_process_identity(pid)
        mark = ProcessTool.get_senna_process_mark(pid)
        assert mark.isascii() == True
        assert ProcessTool.get_senna_process_mark(pid, identity) == mark
        assert ProcessTool.get_senna_process_starter(pid) == "serveur été: 1"
        assert ProcessTool.get_senna_process_mark(pid, "other identity") == ""

        # senna was started again: the mark is read in the environment of the program
        with mock.patch.object(ProcessTool, "startedProcesses", {}):
            assert ProcessTool.get_senna_process_mark(pid) == mark
            assert ProcessTool.get_senna_process_mark(pid, identity) == mark
            assert ProcessTool.get_senna_process_mark(pid, "other identity") == ""

        # the program is ended: the mark is still in memory
        assert ProcessTool.kill_process(pid) == True
        assert ProcessTool.get_senna_process_mark(pid, identity) == mark

        for badPid, badIdentity in [(-1, ""), ("bad", ""), (pid, 123)]:
            assert ProcessTool.get_senna_process_mark(badPid, badIdentity) == ""
            assert ProcessTool.get_senna_process_starter(badPid, badIdentity) == ""

    def test_get_senna_process_mark_unreadable_or_false(self):
        # number given to another program after the end of the program started by senna
        with (mock.patch.object(ProcessTool, "startedProcesses", {4242: {"process": mock.Mock(), "identity": "old", "mark": "text:server"}}),
              mock.patch.object(ProcessTool, "get_process_identity", return_value="new"),
              mock.patch.object(ProcessTool, "read_process_value", return_value={})):
            assert ProcessTool.get_senna_process_mark(4242) == ""

        # environment refused by the computer, then environment with a false mark
        with mock.patch.object(ProcessTool, "get_process_identity", return_value="identity"):
            with mock.patch.object(ProcessTool, "find_process", return_value=mock.Mock(environ=mock.Mock(side_effect=psutil.AccessDenied(1)))):
                assert ProcessTool.get_senna_process_mark(4242) == ""
            for mark in ["", "text", "text:", "text:a%0Ab", "text:" + "a" * 101]:
                with mock.patch.object(ProcessTool, "read_process_value", return_value={"SENNA_PROCESS_MARK": mark}):
                    assert ProcessTool.get_senna_process_mark(4242) == "", mark

    """is methods"""
    def test_is_process_protected(self):
        pid = self.start_program()
        assert ProcessTool.is_process_protected(pid) == False
        assert ProcessTool.is_process_protected(ProcessTool.get_current_process_pid()) == True
        assert ProcessTool.is_process_protected(-1) == False

        # (system, number, name, number of the parent, awaited result)
        for systemName, processPid, name, parentPid, isProtected in [
            ("Windows", 0, "System Idle Process", -1, True),
            ("Windows", 4, "System", 0, True),
            ("Windows", 900, "lsass.exe", 800, True),
            ("Windows", 901, "CSRSS.exe", 800, True),
            ("Windows", 902, "python.exe", 2, False),
            ("Linux", 1, "init", -1, True),
            ("Linux", 903, "systemd-logind", 1, True),
            ("Linux", 904, "kworker/0:1", 2, True),
            ("Linux", 905, "python3", 1, False),
            ("Darwin", 1, "launchd", 0, True),
            ("Darwin", 906, "WindowServer", 1, True),
            ("Darwin", 907, "Python", 1, False),
            ("FreeBSD", 1, "init", 0, True),
            ("FreeBSD", 908, "python3", 1, False),
            ("Linux", 909, "", 1, True)
        ]:
            with (mock.patch.object(platform, "system", return_value=systemName),
                  mock.patch.object(ProcessTool, "find_process", return_value=mock.Mock()),
                  mock.patch.object(ProcessTool, "get_process_name", return_value=name),
                  mock.patch.object(ProcessTool, "get_process_parent", return_value=parentPid)):
                assert ProcessTool.is_process_protected(processPid) == isProtected, (systemName, name)

    def test_is_senna_process(self):
        currentPid = ProcessTool.get_current_process_pid()
        assert ProcessTool.is_senna_process(currentPid) == True
        assert ProcessTool.is_senna_process(currentPid, "other identity") == False

        pid = self.start_program()
        assert ProcessTool.is_senna_process(pid) == True
        assert ProcessTool.is_senna_process(pid, "other identity") == False

        externalPid = start_external_program()
        self.addCleanup(ProcessTool.kill_process, externalPid)
        assert ProcessTool.is_senna_process(externalPid) == False

        for badPid in [-1, "bad", True, None]:
            assert ProcessTool.is_senna_process(badPid) == False

    def test_is_senna_process_child(self):
        # (mark of the program, number of its parent, mark of its parent, awaited result)
        for mark, parentPid, parentMark, isChild in [
            ("text:server", 10, "text:server", True),
            ("text:server", 10, "other text:server", False),
            ("text:server", 10, "", False),
            ("text:server", -1, "", False),
            ("", 10, "", False)
        ]:
            with (mock.patch.object(ProcessTool, "get_senna_process_mark", side_effect=lambda pid, processIdentity="": mark if pid == 4242 else parentMark),
                  mock.patch.object(ProcessTool, "get_process_parent", return_value=parentPid)):
                assert ProcessTool.is_senna_process_child(4242) == isChild

    def test_is_windows_script(self):
        with mock.patch.object(platform, "system", return_value="Windows"):
            for scriptPath in ["C:\\tools\\start.bat", "start.CMD", "start.bat. ", "start.cmd..."]:
                assert ProcessTool.is_windows_script(scriptPath) == True, scriptPath
            for programPath in ["python.exe", "bat", "start.bat.exe", 123]:
                assert ProcessTool.is_windows_script(programPath) == False, programPath

        with mock.patch.object(platform, "system", return_value="Linux"):
            assert ProcessTool.is_windows_script("start.bat") == False

    """process manipulation methods"""
    def test_start_process(self):
        pid = self.start_program()
        assert ProcessTool.process_exists(pid) == True

        with tempfile.TemporaryDirectory() as directory:
            missingDirectory = str(Path(directory) / "missing")
            for command, workingDirectory in [
                ("python", ""), ([], ""), (["programme-absent"], ""), (WAITING_COMMAND, missingDirectory), (WAITING_COMMAND, 123), ([*WAITING_COMMAND, "null \0 character"], "")
            ]:
                assert ProcessTool.start_process(command, workingDirectory) == -1, command

        with mock.patch.object(subprocess, "Popen", side_effect=PermissionError):
            assert ProcessTool.start_process(WAITING_COMMAND) == -1

    def test_get_real_python_path(self):
        venvPath, realPath = "C:/senna/.venv/Scripts/python.exe", "C:/Python/python.exe"
        for systemName, programPath, pythonPath, basePath, awaited in [
            ("Windows", venvPath, venvPath, realPath, realPath),
            ("Linux", venvPath, venvPath, realPath, ""),
            ("Windows", "C:/other/program.exe", venvPath, realPath, ""),
            ("Windows", realPath, realPath, realPath, ""),
            ("Windows", venvPath, venvPath, None, ""),
            ("Windows", "", None, realPath, ""),
            ("Windows", None, venvPath, realPath, "")
        ]:
            with (mock.patch.object(processToolModule.platform, "system", return_value=systemName), mock.patch.object(sys, "executable", pythonPath),
                  mock.patch.object(sys, "_base_executable", basePath, create=True)):
                assert ProcessTool.get_real_python_path(programPath) == awaited, (systemName, programPath, basePath)

    def test_start_process_with_the_real_python(self):
        # simulated virtual environment: the command does not change, the real python is started directly
        realPath = ProcessTool.get_python_path()
        with (mock.patch.object(ProcessTool, "get_real_python_path", return_value=realPath), mock.patch.object(ProcessTool, "remember_started_process"),
              mock.patch.object(subprocess, "Popen") as popen):
            popen.return_value.pid = 1234
            assert ProcessTool.start_process(WAITING_COMMAND) == 1234
        assert popen.call_args.args[0] == [ProcessTool.find_program(WAITING_COMMAND[0]), *WAITING_COMMAND[1:]]
        assert popen.call_args.kwargs["executable"] == realPath
        assert popen.call_args.kwargs["env"][PYTHON_LAUNCHER_VARIABLE] == ProcessTool.find_program(WAITING_COMMAND[0])

        # other program: nothing is added
        with (mock.patch.object(ProcessTool, "get_real_python_path", return_value=""), mock.patch.object(ProcessTool, "remember_started_process"),
              mock.patch.dict(os.environ), mock.patch.object(subprocess, "Popen") as popen):
            os.environ.pop(PYTHON_LAUNCHER_VARIABLE, None)
            popen.return_value.pid = 1234
            assert ProcessTool.start_process(WAITING_COMMAND) == 1234
        assert popen.call_args.kwargs["executable"] is None
        assert PYTHON_LAUNCHER_VARIABLE not in popen.call_args.kwargs["env"]

    def test_one_process_by_program(self):
        # on all the systems, virtual environment included: the program does not start itself a second python
        pid = self.start_program()
        time.sleep(0.5)
        for childPid in ProcessTool.get_process_children(pid):
            assert "python" not in ProcessTool.get_process_name(childPid).lower()

    def test_libraries_of_the_virtual_environment(self):
        # the program started by senna uses the same python folder and the same libraries as senna
        with tempfile.TemporaryDirectory() as directory:
            code = "import sys, psutil; open('result.txt', 'w', encoding='utf-8').write(sys.prefix)"
            pid = ProcessTool.start_process([ProcessTool.get_python_path(), "-c", code], directory)
            assert ProcessTool.wait_process(pid, timeout=30) == True
            assert Path(directory, "result.txt").read_text(encoding="utf-8") == sys.prefix

    def test_stop_process(self):
        pid = self.start_program()
        identity = ProcessTool.get_process_identity(pid)

        for badTimeout in [-1, "bad", None]:
            assert ProcessTool.stop_process(pid, timeout=badTimeout, forceStop=True) == False
        assert ProcessTool.stop_process(pid, "other identity", forceStop=True) == False
        assert ProcessTool.process_exists(pid, identity) == True

        assert ProcessTool.stop_process(pid, forceStop=True) == True
        assert ProcessTool.process_exists(pid, identity) == False
        assert ProcessTool.stop_process(pid, identity) == False
        assert ProcessTool.stop_process("bad") == False

    def test_stop_process_choices(self):
        # (request sent, program ended after the wait, program still there, forceStop, awaited kill, awaited result)
        for isSent, isEnded, stillExists, forceStop, isKilled, success in [
            (True, True, False, False, False, True),
            (True, False, True, False, False, False),
            (True, False, True, True, True, True),
            (False, False, True, False, False, False),
            (False, False, True, True, True, True),
            (False, False, False, False, False, True)
        ]:
            with (mock.patch.object(ProcessTool, "can_process_be_stopped", return_value=True),
                  mock.patch.object(ProcessTool, "ask_process_to_stop", return_value=isSent),
                  mock.patch.object(ProcessTool, "wait_process", return_value=isEnded),
                  mock.patch.object(ProcessTool, "process_exists", return_value=stillExists),
                  mock.patch.object(ProcessTool, "kill_process", return_value=True) as kill):
                assert ProcessTool.stop_process(4242, "identity", 0.1, forceStop) == success
                assert kill.called == isKilled

    def test_kill_process(self):
        pid = self.start_program()
        identity = ProcessTool.get_process_identity(pid)

        assert ProcessTool.kill_process(pid, timeout=-1) == False
        assert ProcessTool.kill_process(pid, "other identity") == False
        assert ProcessTool.process_exists(pid) == True

        assert ProcessTool.kill_process(pid) == True
        assert ProcessTool.process_exists(pid, identity) == False
        assert ProcessTool.kill_process(pid, identity) == False

        # the program ends by itself just before, or the computer refuses
        for stillExists in [False, True]:
            with (mock.patch.object(ProcessTool, "can_process_be_stopped", return_value=True),
                  mock.patch.object(ProcessTool, "find_process", return_value=mock.Mock(kill=mock.Mock(side_effect=psutil.AccessDenied(1)))),
                  mock.patch.object(ProcessTool, "process_exists", return_value=stillExists)):
                assert ProcessTool.kill_process(4242, "identity") == (not stillExists)

        with (mock.patch.object(ProcessTool, "can_process_be_stopped", return_value=True), mock.patch.object(ProcessTool, "find_process", return_value=None)):
            assert ProcessTool.kill_process(4242, "identity") == False

    def test_restart_process(self):
        pid = self.start_program()
        identity = ProcessTool.get_process_identity(pid)
        newPid = ProcessTool.restart_process(pid, forceStop=True)
        self.addCleanup(ProcessTool.kill_process, newPid)

        assert newPid > 0
        assert ProcessTool.process_exists(pid, identity) == False
        assert ProcessTool.get_process_command(newPid)[1:] == WAITING_COMMAND[1:]

    def test_restart_process_refusals(self):
        pid = self.start_program()

        assert ProcessTool.restart_process(-1) == -1
        assert ProcessTool.restart_process(pid, "other identity") == -1

        # command unknown, folder unknown, program not found, refused stop
        with mock.patch.object(ProcessTool, "get_process_command", return_value=[]):
            assert ProcessTool.restart_process(pid) == -1
        with mock.patch.object(ProcessTool, "get_process_directory", return_value=""):
            assert ProcessTool.restart_process(pid) == -1
        with mock.patch.object(ProcessTool, "find_program", return_value=""):
            assert ProcessTool.restart_process(pid) == -1
        with mock.patch.object(ProcessTool, "stop_process", return_value=False):
            assert ProcessTool.restart_process(pid) == -1

        # the program was never stopped
        assert ProcessTool.process_exists(pid) == True

    def test_suspend_and_resume_process(self):
        pid = self.start_program()

        assert ProcessTool.is_process_suspended(pid) == False
        assert ProcessTool.resume_process(pid) == False
        assert ProcessTool.suspend_process(pid) == True
        assert ProcessTool.is_process_suspended(pid) == True
        assert ProcessTool.resume_process(pid) == True
        assert ProcessTool.is_process_suspended(pid) == False
        assert ProcessTool.suspend_process(-1) == False

    def test_wait_process(self):
        pid = self.start_program()

        assert ProcessTool.wait_process(pid, timeout=0) == False
        assert ProcessTool.wait_process(pid, timeout=0.1) == False
        assert ProcessTool.wait_process(pid, timeout=-1) == False
        assert ProcessTool.wait_process("bad") == False
        assert ProcessTool.wait_process(pid, 123) == False

        # without limit
        assert ProcessTool.wait_process(ProcessTool.start_process(FAILING_COMMAND)) == True

    """process manipulation protection methods"""
    def test_can_process_be_stopped(self):
        pid = self.start_program()
        assert ProcessTool.can_process_be_stopped(pid) == True
        assert ProcessTool.can_process_be_stopped(pid, "other identity") == False
        assert ProcessTool.can_process_be_stopped(ProcessTool.get_current_process_pid()) == False
        assert ProcessTool.can_process_be_stopped(-1) == False

    def test_can_command_be_started(self):
        assert ProcessTool.can_command_be_started(WAITING_COMMAND) == True
        assert ProcessTool.can_command_be_started(["programme-absent"]) == False
        assert ProcessTool.can_command_be_started("python") == False
        assert ProcessTool.can_command_be_started(WAITING_COMMAND, 123) == False
        assert ProcessTool.can_command_be_started(WAITING_COMMAND, "dossier-absent") == False

        with mock.patch.object(ProcessTool, "is_windows_script", return_value=True):
            assert ProcessTool.can_command_be_started(WAITING_COMMAND) == False

    def test_ask_process_to_stop_on_linux_and_macos(self):
        for systemName in ["Linux", "Darwin"]:
            for isSuspended in [False, True]:
                process = mock.Mock()
                with (mock.patch.object(platform, "system", return_value=systemName),
                      mock.patch.object(ProcessTool, "find_process", return_value=process),
                      mock.patch.object(ProcessTool, "is_process_suspended", return_value=isSuspended)):
                    assert ProcessTool.ask_process_to_stop(4242) == True
                    assert process.terminate.called == True
                    assert process.resume.called == isSuspended

        process.terminate.side_effect = psutil.AccessDenied(1)
        with mock.patch.object(platform, "system", return_value="Linux"), mock.patch.object(ProcessTool, "find_process", return_value=process):
            assert ProcessTool.ask_process_to_stop(4242) == False

        assert ProcessTool.ask_process_to_stop(-1) == False

    def test_ask_process_to_stop_on_windows(self):
        process = mock.Mock()

        for returnCode, isSent in [(0, True), (1, False)]:
            with (mock.patch.object(platform, "system", return_value="Windows"),
                  mock.patch.object(ProcessTool, "find_process", return_value=process),
                  mock.patch.object(subprocess, "run", return_value=SimpleNamespace(returncode=returnCode)) as run):
                assert ProcessTool.ask_process_to_stop(4242) == isSent
                command = run.call_args[0][0]
                assert command[0].endswith("taskkill.exe")
                assert command[1:] == ["/PID", "4242"]

        # psutil would kill the program
        assert process.terminate.called == False

    def test_change_process_suspension(self):
        assert ProcessTool.change_process_suspension(-1, "", True) == False

        process = mock.Mock()
        with (mock.patch.object(ProcessTool, "find_process", return_value=process), mock.patch.object(processToolModule, "PROCESS_SUSPENSION_TIMEOUT", 0.1)):
            # the computer needs a little time
            with mock.patch.object(ProcessTool, "is_process_suspended", side_effect=[False, True]):
                assert ProcessTool.change_process_suspension(4242, "", True) == True
            with mock.patch.object(ProcessTool, "is_process_suspended", return_value=False):
                assert ProcessTool.change_process_suspension(4242, "", True) == False

            process.suspend.side_effect = psutil.AccessDenied(1)
            assert ProcessTool.change_process_suspension(4242, "", True) == False

    """started processes methods"""
    def test_create_senna_process_mark(self):
        with mock.patch.object(ProcessTool, "sennaProgramName", "homeAutomationServer"):
            marks = [ProcessTool.create_senna_process_mark() for _ in range(2)]

        assert marks[0] != marks[1]
        for mark in marks:
            assert mark.endswith(":homeAutomationServer")

    def test_remember_started_process(self):
        with (mock.patch.object(ProcessTool, "startedProcesses", {}),
              mock.patch.object(ProcessTool, "get_process_identity", return_value="identity"),
              mock.patch.object(processToolModule, "MAX_ENDED_PROCESSES", 2)):
            # 1: in progress, 2 to 5: ended
            for pid, exitCode in [(1, None), (2, 0), (3, 0), (4, 0), (5, 0)]:
                ProcessTool.remember_started_process(mock.Mock(pid=pid, poll=mock.Mock(return_value=exitCode)))

            assert list(ProcessTool.startedProcesses) == [1, 4, 5]
            assert ProcessTool.startedProcesses[1]["identity"] == "identity"
            assert ProcessTool.startedProcesses[1]["mark"] == ""

            ProcessTool.remember_started_process(mock.Mock(pid=6, poll=mock.Mock(return_value=None)), "text:server")
            assert ProcessTool.startedProcesses[6]["mark"] == "text:server"

    def test_started_process_methods(self):
        pid = self.start_program()
        assert ProcessTool.get_started_process_identity(pid) == ProcessTool.get_process_identity(pid)
        assert ProcessTool.update_started_process(pid) == True

        for otherPid in [ProcessTool.get_current_process_pid(), -1]:
            assert ProcessTool.get_started_process_identity(otherPid) == ""
            assert ProcessTool.update_started_process(otherPid) == False
