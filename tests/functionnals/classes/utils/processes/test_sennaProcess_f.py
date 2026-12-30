"""extra import"""
import unittest
from unittest import mock

"""core imports"""
from classes.utils.processes.sennaProcess import *
from tests.commons.testHelpers.testPrograms import *

class Test_sennaProcess_f(unittest.TestCase):
    """
        functional testing class of the SennaProcess

            test scenarios:
                program found again after a restart of senna
                complete life of a program
                program sent to another instance of senna
    """

    def setUp(self):
        self.process = SennaProcess(processCommand=WAITING_COMMAND, readOnly=False)

        with mock.patch.object(ProcessTool, "sennaProgramName", "homeAutomationServer"):
            assert self.process.start() == True

        self.addCleanup(self.process.kill)

    def test_scenario_restart_of_senna(self):
        # after a restart, senna does not have the list of the started programs anymore
        with mock.patch.object(ProcessTool, "startedProcesses", {}):
            assert self.process.processPid in ProcessTool.find_senna_processes()

            found = SennaProcess(processPid=self.process.processPid, readOnly=False)
            assert found.sennaProcessStarterName == "homeAutomationServer"
            assert found.sennaProcessIsChild == False
            assert found.processIdentity == self.process.processIdentity

    def test_scenario_complete_life(self):
        firstPid = self.process.processPid
        assert self.process.suspend() == True
        assert self.process.resume() == True

        # started again by another program of senna
        with mock.patch.object(ProcessTool, "sennaProgramName", "homeAutomationSystem"):
            assert self.process.restart(forceStop=True) == True

        assert self.process.sennaProcessStarterName == "homeAutomationSystem"
        assert self.process.processPid in ProcessTool.find_senna_processes()

        assert self.process.kill() == True
        assert self.process.sennaProcessStarterName == "homeAutomationSystem"
        assert self.process.processPid not in ProcessTool.find_senna_processes()

    def test_scenario_transmission(self):
        received = SennaProcess.__init_from_bytes__(self.process.to_bytes())
        assert received == self.process
        assert received.checksum == self.process.checksum
        assert received.sennaProcessStarterName == "homeAutomationServer"

        assert received.refresh() == True
        assert received.sennaProcessStarterName == "homeAutomationServer"
        assert received.kill() == True
