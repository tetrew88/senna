"""extra import"""
import unittest
from unittest import mock

"""core imports"""
from classes.utils.processes.externalProcess import *
from tests.commons.commonClassTests_u import *

class Test_externalProcess_u(CommonClassTests_u, unittest.TestCase):
    """
        testing class of the ExternalProcess

            heritage:
                CommonClassTests_u

            test list (in addition to the inherited tests):
                class conformity
                creation
                start and restart
    """

    coreClass = ExternalProcess

    def setUp(self):
        self.instance = ExternalProcess(processPid=ProcessTool.get_current_process_pid(), id=1, readOnly=False, description="testDescription", tags=["testTag"], priority=2)

    def test_class_conformity(self):
        assert isinstance(self.instance, Process)
        assert self.instance.classType == "ExternalProcess"
        assert self.instance.className == "ExternalProcess"
        assert self.instance.description == "testDescription"
        assert self.instance.isConform == True

    def test_creation(self):
        assert self.instance.processPid == ProcessTool.get_current_process_pid()
        assert self.instance.processIsRunning == True

        process = ExternalProcess()
        assert process.readOnly == True
        assert process.description == "instance of external process"
        assert process.processPid == UNKNOWN_PROCESS_PID

        for badValues in [{"processPid": "bad"}, {"processCommand": "python main.py"}, {"includeProcessorUsage": "bad"}]:
            with self.assertRaises(TypeError):
                ExternalProcess(**badValues)

    def test_start_and_restart(self):
        process = ExternalProcess(processCommand=[ProcessTool.get_python_path(), "main.py"], readOnly=False)

        with (mock.patch.object(ProcessTool, "start_process") as startProcess,
              mock.patch.object(ProcessTool, "stop_process") as stopProcess):
            for refusedProcess in [process, self.instance]:
                assert refusedProcess.start() == False
                assert refusedProcess.restart() == False
                assert refusedProcess.restart(1, forceStop=True) == False

            assert startProcess.called == False
            assert stopProcess.called == False
