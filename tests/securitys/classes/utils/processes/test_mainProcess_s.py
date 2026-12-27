"""extra import"""
import unittest
from unittest import mock

"""core imports"""
from classes.utils.processes.mainProcess import *

class Test_mainProcess_s(unittest.TestCase):
    """
        security testing class of the MainProcess

            test scenarios:
                senna never stops itself
                locked class
                corrupted payloads
    """

    def setUp(self):
        self.mainProcess = MainProcess(readOnly=False)

    def test_security_senna_never_stops_itself(self):
        # if the protection fails, the tests are not stopped
        with (mock.patch.object(ProcessTool, "ask_process_to_stop") as askToStop,
              mock.patch.object(ProcessTool, "change_process_suspension") as changeSuspension,
              mock.patch.object(ProcessTool, "start_process") as startProcess,
              mock.patch("psutil.Process.kill") as kill):
            assert self.mainProcess.stop(forceStop=True) == False
            assert self.mainProcess.kill() == False
            assert self.mainProcess.suspend() == False
            assert self.mainProcess.restart(forceStop=True) == False
            assert self.mainProcess.start() == False

            for method in [askToStop, changeSuspension, startProcess, kill]:
                assert method.called == False

        assert self.mainProcess.processIsRunning == True

    def test_security_locked_class(self):
        self.mainProcess.lock()
        checksum = self.mainProcess.checksum
        assert self.mainProcess.refresh() == False
        assert self.mainProcess.update({"includeProcessorUsage": True, "readOnly": False}) == False
        assert self.mainProcess.from_dict(MainProcess(readOnly=False).to_dict()) == False
        assert self.mainProcess.checksum == checksum

    def test_security_corrupted_payloads(self):
        checksum = self.mainProcess.checksum
        for payload in ["", "{invalid_json", "[]", "null"]:
            assert self.mainProcess.from_json(payload) == False
        for payload in [b"\xff\xfe\xfd", b""]:
            assert self.mainProcess.from_bytes(payload) == False
        assert self.mainProcess.checksum == checksum