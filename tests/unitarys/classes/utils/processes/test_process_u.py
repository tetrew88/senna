"""extra import"""
import os
import tempfile
import unittest
from datetime import datetime, timezone
from unittest import mock

"""core imports"""
from classes.utils.processes.process import *
from tests.commons.testPrograms import *

READONLY_ATTRIBUTES = ["processIdentity", "processName", "processStatus", "processUser", "processProgramPath", "processIsRunning", "processIsProtected", "processMemoryUsage",
                 "processProcessorUsage", "processParentPid", "processChildrenPids", "processExitCode", "processStartDatetime", "processStartDatetimeIsoFormat"]

class Test_process_u(unittest.TestCase):
    """
        testing class of the Process

            attribute:
                process: class to test, a program which is not started

            test list:
                class conformity
                creation
                properties
                readOnly properties

                methods:
                    static methods:
                        __init_from_dict__, __init_from_json__, __init_from_bytes__
                        search_process_informations
                    check methods
                    get methods
                    restore methods
                    refresh methods
                    process manipulation methods
                    update methods
                    trans type methods
                    base methods
    """

    def setUp(self):
        self.process = Process(
            processCommand=WAITING_COMMAND,
            id=1,
            readOnly=False,
            description="testDescription",
            extraData={"key": "value"},
            tags=["processTag"],
            sourceName="testSource",
            timeToLive=60,
            priority=2
        )
        self.addCleanup(self.kill_program)

    def kill_program(self):
        """
            method used for stop the program at the end of the test, even if the test fails
        """
        self.process._readOnly = False
        self.process.kill()

    def test_class_conformity(self):
        assert isinstance(self.process, Process)
        assert isinstance(self.process, MainClass)
        assert self.process.classType == "Process"
        assert self.process.className == "Process"
        assert self.process.isConform == True

    def test_creation_not_started(self):
        assert self.process.processCommand == WAITING_COMMAND
        assert self.process.processPid == -1
        assert self.process.processName == os.path.basename(WAITING_COMMAND[0])
        assert self.process.processIsRunning == False

        process = Process()
        assert process.readOnly == True
        assert process.isConform == True
        assert process.processCommand == []
        for attrName in ["processDirectory", "processIdentity", "processName", "processStatus", "processUser", "processProgramPath", "processStartDatetimeIsoFormat"]:
            assert getattr(process, attrName) == "", attrName
        for attrName in ["processPid", "processMemoryUsage", "processProcessorUsage", "processParentPid"]:
            assert getattr(process, attrName) == -1, attrName
        for attrName in ["includeProcessorUsage", "processIsRunning", "processIsProtected"]:
            assert getattr(process, attrName) == False, attrName
        assert process.processChildrenPids == []
        assert process.processExitCode is None
        assert process.processStartDatetime is None

    def test_creation_with_pid(self):
        pid = ProcessTool.get_current_process_pid()
        process = Process(processPid=pid, includeProcessorUsage=True)

        assert process.processPid == pid
        assert process.processCommand == []
        assert process.processIdentity == ProcessTool.get_process_identity(pid)
        assert process.processName == ProcessTool.get_process_name(pid)
        assert process.processUser == ProcessTool.get_process_user(pid)
        assert process.processDirectory == ProcessTool.get_process_directory(pid)
        assert process.processStatus != ""
        assert process.processIsRunning == True
        assert process.processIsProtected == True
        assert process.processMemoryUsage > 0
        assert process.processProcessorUsage >= 0.0
        assert process.processStartDatetime.tzinfo == timezone.utc
        assert process.processStartDatetimeIsoFormat == process.processStartDatetime.isoformat()

    def test_creation_with_bad_values(self):
        for attrName, badValues in [
            ("processPid", ["bad", -2, True, -1.0]),
            ("processCommand", ["python main.py", [""], ["python", 12]]),
            ("processDirectory", [123, None]),
            ("includeProcessorUsage", ["bad", 1])
        ]:
            for badValue in badValues:
                with self.assertRaises(TypeError):
                    Process(**{attrName: badValue})

    def test_properties(self):
        instanceVersion = self.process.instanceVersion
        self.process.processDirectory = "other directory"
        self.process.includeProcessorUsage = True
        assert self.process.processDirectory == "other directory"
        assert self.process.includeProcessorUsage == True
        assert self.process.instanceVersion == instanceVersion + 2

        self.process.processCommand = [os.path.join("tools", "program"), "argument"]
        assert self.process.processName == "program"
        self.process.processCommand = []
        assert self.process.processName == ""

        self.process.processPid = ProcessTool.get_current_process_pid()
        name = self.process.processName
        assert self.process.processIsRunning == True

        # the name of a program in progress is its real name
        self.process.processCommand = ["other"]
        assert self.process.processName == name

        self.process.processPid = -1
        assert self.process.processIsRunning == False

        for attrName, badValue in [("processPid", "bad"), ("processPid", -2), ("processCommand", "bad"), ("processDirectory", 123), ("includeProcessorUsage", "bad")]:
            with self.assertRaises(TypeError):
                setattr(self.process, attrName, badValue)

        self.process.lock()
        for attrName, value in [("processPid", 1), ("processCommand", ["python"]), ("processDirectory", ""), ("includeProcessorUsage", False)]:
            with self.assertRaises(PermissionError):
                setattr(self.process, attrName, value)

    def test_readOnly_properties(self):
        for attrName in READONLY_ATTRIBUTES:
            with self.assertRaises(PermissionError):
                setattr(self.process, attrName, getattr(self.process, attrName))

    ###static methods###
    def test__init_from_dict__(self):
        self.process.start()
        data = self.process.to_dict()
        self.process.kill()

        # the saved informations are kept, without search on the computer
        created = Process.__init_from_dict__(data)
        assert isinstance(created, Process)
        assert created.uuid == self.process.uuid
        assert created.processIsRunning == True
        assert created.processCommand == []
        assert created.to_dict() == data

        with self.assertRaises(TypeError):
            Process.__init_from_dict__(False)
        with self.assertRaises(KeyError):
            Process.__init_from_dict__({"processPid": 1})

    def test__init_from_json__(self):
        assert Process.__init_from_json__(self.process.to_json()) == self.process
        with self.assertRaises(TypeError):
            Process.__init_from_json__(False)

    def test__init_from_bytes__(self):
        assert Process.__init_from_bytes__(self.process.to_bytes()) == self.process
        with self.assertRaises(TypeError):
            Process.__init_from_bytes__(False)

    def test_search_process_informations(self):
        pid = ProcessTool.get_current_process_pid()
        informations = Process.search_process_informations(pid)
        assert informations["processPid"] == pid
        assert informations["processIsRunning"] == True
        assert informations["processProcessorUsage"] == -1.0
        assert Process.search_process_informations(pid, informations["processIdentity"], True)["processProcessorUsage"] >= 0.0
        assert Process.search_process_informations(pid, "other identity")["processIsRunning"] == False
        assert Process.search_process_informations(-1)["processIsRunning"] == False

    ###methods###
    def test_check_methods(self):
        assert self.process.check_attributes_conformity() == True

        for attrName in ["processPid", "processCommand", "processDirectory", "includeProcessorUsage", *READONLY_ATTRIBUTES[:-1]]:
            checkMethod = getattr(self.process, f"check_{attrName}_conformity")
            validValue = getattr(self.process, f"_{attrName}")
            assert checkMethod() == True, attrName

            setattr(self.process, f"_{attrName}", [object()])
            assert checkMethod() == False, attrName
            assert self.process.check_attributes_conformity() == False
            setattr(self.process, f"_{attrName}", validValue)

        with mock.patch.object(Process, "processStartDatetimeIsoFormat", 123):
            assert self.process.check_processStartDatetimeIsoFormat_conformity() == False
        with mock.patch.object(MainClass, "check_attributes_conformity", return_value=False):
            assert self.process.check_attributes_conformity() == False

        assert self.process.isConform == True

    def test_check_manipulation_conformity(self):
        assert self.process.check_manipulation_conformity() == False
        assert self.process.start() == True
        assert self.process.check_manipulation_conformity() == True

        self.process.lock()
        assert self.process.check_manipulation_conformity() == False
        self.process.unlock()

        identity = self.process.processIdentity
        self.process._processIdentity = ""
        assert self.process.check_manipulation_conformity() == False
        self.process._processIdentity = identity

    def test_get_command_name(self):
        assert self.process.get_command_name() == os.path.basename(WAITING_COMMAND[0])
        assert Process().get_command_name() == ""

    def test_restore_process_informations(self):
        informations = Process.search_process_informations(ProcessTool.get_current_process_pid())
        process = Process(readOnly=False)
        assert process.restore_process_informations(informations) == True
        assert process.processIsRunning == True
        checksum = process.checksum

        for key, badValue in [
            ("processName", 123), ("processIsRunning", "bad"), ("processMemoryUsage", "bad"), ("processProcessorUsage", 1), ("processChildrenPids", "bad"),
            ("processChildrenPids", ["bad"]), ("processExitCode", "bad"), ("processStartDatetimeIsoFormat", 123)
        ]:
            with self.assertRaises(TypeError):
                process.restore_process_informations(informations | {key: badValue})
        with self.assertRaises(ValueError):
            process.restore_process_informations(informations | {"processStartDatetimeIsoFormat": "bad"})
        with self.assertRaises(KeyError):
            process.restore_process_informations({})

        assert process.checksum == checksum

    def test_refresh(self):
        assert self.process.refresh() == False

        assert self.process.start() == True
        pid, identity, name = self.process.processPid, self.process.processIdentity, self.process.processName
        assert ProcessTool.kill_process(pid) == True
        assert self.process.processIsRunning == True

        # the last known informations are kept: they allow to know which program it was
        assert self.process.refresh() == True
        assert self.process.processIsRunning == False
        assert self.process.processStatus == ""
        assert self.process.processMemoryUsage == -1
        assert self.process.processExitCode is not None
        assert (self.process.processPid, self.process.processIdentity, self.process.processName) == (pid, identity, name)

        self.process.lock()
        assert self.process.refresh() == False

    def test_refresh_keeps_the_chosen_directory(self):
        with tempfile.TemporaryDirectory() as directory:
            self.process.processDirectory = directory
            assert self.process.start() == True

            # the program changes its folder: it must be started again in the chosen folder
            with mock.patch.object(ProcessTool, "get_process_directory", return_value="other directory"):
                assert self.process.refresh() == True
                assert self.process.processDirectory == directory
                assert Process(processPid=self.process.processPid).processDirectory == "other directory"

            assert self.process.kill() == True

    """process manipulation methods"""
    def test_start(self):
        assert self.process.start() == True
        assert self.process.processIsRunning == True
        assert self.process.processParentPid == ProcessTool.get_current_process_pid()

        # already in progress
        pid = self.process.processPid
        assert self.process.start() == False
        assert self.process.processPid == pid

        assert Process(readOnly=False).start() == False
        assert Process(processCommand=WAITING_COMMAND).start() == False

        missingProgram = Process(processCommand=["programme-absent"], readOnly=False)
        assert missingProgram.start() == False
        assert missingProgram.processPid == -1

    def test_start_of_a_program_already_ended(self):
        # the program is ended before the search of its informations
        pid = ProcessTool.start_process(FAILING_COMMAND)
        assert ProcessTool.wait_process(pid, timeout=30) == True
        process = Process(processCommand=FAILING_COMMAND, readOnly=False)

        with mock.patch.object(ProcessTool, "start_process", return_value=pid):
            assert process.start() == True

        assert process.processIsRunning == False
        assert process.processExitCode == 3
        assert process.processIdentity == ProcessTool.get_started_process_identity(pid) != ""
        assert process.processName == os.path.basename(FAILING_COMMAND[0])

    def test_stop_and_kill(self):
        assert self.process.stop() == False
        assert self.process.kill() == False

        assert self.process.start() == True
        assert self.process.stop(timeout=-1) == False
        assert self.process.processIsRunning == True
        assert self.process.stop(forceStop=True) == True
        assert self.process.processIsRunning == False
        assert self.process.stop() == False

        assert self.process.start() == True
        assert self.process.kill() == True
        assert self.process.processIsRunning == False

    def test_restart_with_command(self):
        # not started: the program is only started
        assert self.process.restart() == True
        pid = self.process.processPid

        assert self.process.restart(forceStop=True) == True
        assert self.process.processPid != pid
        pid = self.process.processPid

        with mock.patch.object(ProcessTool, "stop_process", return_value=False):
            assert self.process.restart() == False

        # the program is not stopped if it can not be started again
        self.process.processCommand = ["programme-absent"]
        assert self.process.restart(forceStop=True) == False
        assert self.process.processPid == pid
        assert self.process.processIsRunning == True

        self.process.lock()
        assert self.process.restart() == False

    def test_restart_without_command(self):
        assert self.process.start() == True
        pid = self.process.processPid
        self.process.processCommand = []

        with mock.patch.object(ProcessTool, "restart_process", return_value=-1):
            assert self.process.restart() == False
        assert self.process.processPid == pid

        assert self.process.restart(forceStop=True) == True
        assert self.process.processPid != pid
        assert self.process.processIsRunning == True

        assert Process(readOnly=False).restart() == False

    def test_suspend_and_resume(self):
        assert self.process.suspend() == False
        assert self.process.resume() == False

        assert self.process.start() == True
        assert self.process.suspend() == True
        assert self.process.processStatus == "stopped"
        assert self.process.resume() == True
        assert self.process.processStatus != "stopped"
        assert self.process.resume() == False

    def test_wait(self):
        assert self.process.wait() == False
        assert self.process.start() == True
        assert self.process.wait(0.1) == False

        process = Process(processCommand=FAILING_COMMAND, readOnly=False)
        assert process.start() == True
        assert process.wait() == True
        assert process.processExitCode == 3

    """update methods"""
    def test_update(self):
        pid = ProcessTool.get_current_process_pid()

        # includeProcessorUsage is used by the search, whatever the order of the keys
        assert self.process.update({"processPid": pid, "includeProcessorUsage": True, "processCommand": [], "description": "updated"}) == True
        assert self.process.processPid == pid
        assert self.process.processProcessorUsage >= 0.0
        assert self.process.processCommand == []
        assert self.process.description == "updated"

        assert self.process.update({"processName": "forged"}) == False
        assert self.process.update("bad") == False
        self.process.lock()
        assert self.process.update({"processDirectory": "other"}) == False

    """trans type methods"""
    def test_to_dict_and_from_dict(self):
        exported = Process(processPid=ProcessTool.get_current_process_pid(), readOnly=False).to_dict()
        assert exported["processPid"] == ProcessTool.get_current_process_pid()
        assert "processCommand" not in exported
        assert "checksum" in exported
        assert "checksum" not in self.process.to_dict(excludeChecksum=True)

        assert self.process.from_dict(exported) == True
        assert self.process.to_dict() == exported
        assert self.process.processCommand == WAITING_COMMAND

        for badData in [exported | {"processName": "forged", "id": "bad"}, {}, "bad"]:
            assert self.process.from_dict(badData) == False
        assert self.process.to_dict() == exported

        with mock.patch.object(MainClass, "to_dict", return_value=False):
            assert self.process.to_dict() == {}

        self.process.lock()
        assert self.process.from_dict(exported) == False
        self.process.unlock()

        self.process._processName = 123
        assert self.process.to_dict() == {}
        self.process.processPid = -1

    """base methods"""
    def test__str__(self):
        assert f"processName: {self.process.processName}" in str(self.process)
        self.process._processName = 123
        assert str(self.process) == "class not conform"

    def test_clone(self):
        clone = self.process.clone()
        assert clone.uuid != self.process.uuid
        assert clone.processCommand == WAITING_COMMAND
        assert clone.readOnly == False
        assert self.process.clone(readOnly=True).readOnly == True

        clone.processCommand = ["other"]
        assert self.process.processCommand == WAITING_COMMAND

        self.process._processName = 123
        assert self.process.clone() == False