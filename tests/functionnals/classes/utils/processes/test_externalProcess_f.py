"""extra import"""
import unittest

"""core imports"""
from classes.utils.processes.externalProcess import *
from tests.commons.testHelpers.testPrograms import *

class Test_externalProcess_f(unittest.TestCase):
    """
        functional testing class of the ExternalProcess

            test scenarios:
                program started without senna
                program sent to another instance of senna
    """

    def setUp(self):
        self.process = ExternalProcess(processPid=start_external_program(WAITING_COMMAND), readOnly=False)
        self.addCleanup(self.process.kill)

    def test_scenario_program_started_without_senna(self):
        assert self.process.processPid in ProcessTool.find_external_processes()
        assert self.process.processPid not in ProcessTool.find_senna_processes()

        assert self.process.suspend() == True
        assert self.process.resume() == True
        assert self.process.restart(forceStop=True) == False
        assert self.process.processIsRunning == True

        assert self.process.kill() == True
        assert self.process.processIsRunning == False
        assert self.process.start() == False
        assert self.process.processPid not in ProcessTool.find_external_processes()

    def test_scenario_transmission(self):
        received = ExternalProcess.__init_from_bytes__(self.process.to_bytes())
        assert received == self.process
        assert received.refresh() == True
        assert received.kill() == True
