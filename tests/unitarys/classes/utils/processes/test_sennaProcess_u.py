"""extra import"""
import unittest
from unittest import mock

"""core imports"""
from classes.utils.processes.sennaProcess import *
from tests.commons.commonClassTests_u import *
from tests.commons.testHelpers.testPrograms import *

class Test_sennaProcess_u(CommonClassTests_u, unittest.TestCase):
    """
        testing class of the SennaProcess

            heritage:
                CommonClassTests_u

            test list (in addition to the inherited tests):
                class conformity
                creation
                static methods
                readOnly properties
                check methods
                refresh
                restore_process_informations
                to_dict and from_dict
                refusal of the mother
                clone
                __str__
    """

    coreClass = SennaProcess

    def setUp(self):
        self.instance = SennaProcess(processPid=ProcessTool.get_current_process_pid(), id=1, readOnly=False, description="testDescription", tags=["testTag"], priority=2)
        self.instance._sennaProcessStarterName = "homeServer"
        self.instance._sennaProcessIsChild = True

    def test_class_conformity(self):
        assert isinstance(self.instance, Process)
        assert self.instance.classType == "SennaProcess"
        assert self.instance.className == "SennaProcess"
        assert self.instance.description == "testDescription"
        assert self.instance.isConform == True

    def test_creation(self):
        process = SennaProcess()
        assert process.readOnly == True
        assert process.description == "instance of senna process"
        assert process.processPid == UNKNOWN_PROCESS_PID
        assert process.sennaProcessStarterName == ""
        assert process.sennaProcessIsChild == False

        with (mock.patch.object(ProcessTool, "get_senna_process_starter", return_value="homeServer"),
              mock.patch.object(ProcessTool, "is_senna_process_child", return_value=True)):
            process = SennaProcess(processPid=ProcessTool.get_current_process_pid())
            assert process.sennaProcessStarterName == "homeServer"
            assert process.sennaProcessIsChild == True

        for badValues in [{"processPid": "bad"}, {"processCommand": "python main.py"}, {"includeProcessorUsage": "bad"}]:
            with self.assertRaises(TypeError):
                SennaProcess(**badValues)

    def test_static_methods(self):
        assert SennaProcess.get_kept_informations_names() == Process.get_kept_informations_names() + ["sennaProcessStarterName", "sennaProcessIsChild"]

        informations = SennaProcess.search_process_informations(UNKNOWN_PROCESS_PID)
        assert informations["sennaProcessStarterName"] == ""
        assert informations["sennaProcessIsChild"] == False
        assert informations["processIsRunning"] == False

    def test_readOnly_properties(self):
        for name, value in [("sennaProcessStarterName", "other"), ("sennaProcessIsChild", False)]:
            with self.assertRaises(PermissionError):
                setattr(self.instance, name, value)

        assert self.instance.sennaProcessStarterName == "homeServer"
        assert self.instance.sennaProcessIsChild == True

    def test_check_methods(self):
        for name, badValues in [("sennaProcessStarterName", [1, None, "a\nb", " a", "a" * 101]), ("sennaProcessIsChild", [1, None, "True"])]:
            process = SennaProcess()
            assert getattr(process, f"check_{name}_conformity")() == True
            assert process.check_attributes_conformity() == True

            for badValue in badValues:
                setattr(process, f"_{name}", badValue)
                assert getattr(process, f"check_{name}_conformity")() == False, badValue
                assert process.check_attributes_conformity() == False

        process = SennaProcess()
        process._processName = 1
        assert process.check_attributes_conformity() == False

    def test_refresh(self):
        process = SennaProcess(processCommand=WAITING_COMMAND, readOnly=False)
        assert process.start() == True
        self.addCleanup(process.kill)
        assert process.sennaProcessStarterName == ProcessTool.get_senna_program_name()
        assert process.sennaProcessIsChild == False

        # the program ends: its starter is still known, even if the tool forgot the program
        assert process.kill() == True
        with mock.patch.object(ProcessTool, "startedProcesses", {}):
            assert process.refresh() == True
        assert process.processIsRunning == False
        assert process.sennaProcessStarterName == ProcessTool.get_senna_program_name()

    def test_restore_process_informations(self):
        data = self.instance.to_dict()
        assert self.instance.restore_process_informations(data | {"sennaProcessStarterName": "", "sennaProcessIsChild": False}) == True
        assert self.instance.sennaProcessStarterName == ""
        assert self.instance.sennaProcessIsChild == False

        for name, badValue in [("sennaProcessStarterName", 1), ("sennaProcessStarterName", "a\nb"), ("sennaProcessIsChild", 1), ("processName", 1)]:
            with self.assertRaisesRegex(TypeError, name):
                self.instance.restore_process_informations(data | {name: badValue})
            assert self.instance.sennaProcessStarterName == ""

    def test_to_dict_and_from_dict(self):
        data = self.instance.to_dict()
        assert data["sennaProcessStarterName"] == "homeServer"
        assert data["sennaProcessIsChild"] == True
        assert data["processPid"] == ProcessTool.get_current_process_pid()

        process = SennaProcess(readOnly=False)
        assert process.from_dict(data) == True
        assert process == self.instance

        for badData in (data | {"sennaProcessStarterName": 1}, data | {"sennaProcessIsChild": "bad"}, data | {"processName": 1}, {"processPid": 42}, "bad"):
            assert process.from_dict(badData) == False
            assert process == self.instance

        process._sennaProcessIsChild = "bad"
        assert process.to_dict() == {}

    def test_refusal_of_the_mother(self):
        with mock.patch.object(Process, "to_dict", return_value=False):
            assert self.instance.to_dict() == {}

    def test_clone(self):
        self.instance.processCommand = ["python", "main.py"]
        clone = self.instance.clone()
        assert isinstance(clone, SennaProcess)
        assert clone.uuid != self.instance.uuid
        assert clone.processCommand == ["python", "main.py"]
        assert clone.sennaProcessStarterName == "homeServer"
        assert clone.sennaProcessIsChild == True

    def test__str__(self):
        text = str(self.instance)
        for line in ("processName: ", "sennaProcessStarterName: homeServer", "sennaProcessIsChild: True"):
            assert line in text

        self.instance._sennaProcessStarterName = 1
        assert str(self.instance) == NOT_CONFORM_TEXT
