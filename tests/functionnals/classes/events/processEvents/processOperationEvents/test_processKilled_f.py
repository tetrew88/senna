"""extra import"""
import unittest

"""core imports"""
from classes.events.processEvents.processOperationEvents.processKilled import *
from tests.commons.commonTargetEventTests_f import *
from tests.commons.testHelpers.testPrograms import WAITING_COMMAND

class Test_processKilled_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the ProcessKilled

            heritage:
                CommonTargetEventTests_f

            test scenarios (in addition to the inherited tests):
                real process operation
    """

    eventClass = ProcessKilled
    target = ProcessTarget()

    def test_scenario_real_process_operation(self):
        targetProcess = Process(processCommand=WAITING_COMMAND, readOnly=False)
        self.addCleanup(targetProcess.kill)
        assert targetProcess.start() == True
        assert targetProcess.kill() == True

        evt = ProcessKilled(readOnly=False)
        assert evt.set_target_from_process(targetProcess) == True

        received = ProcessKilled.__init_from_bytes__(evt.to_bytes())
        assert received == evt
        assert received.processAction == "kill"
        assert received.targetProcessPid == targetProcess.processPid
        assert ProcessTool.process_exists(received.targetProcessPid, targetProcess.processIdentity) == False