"""extra import"""
import unittest

"""core imports"""
from classes.events.processEvents.externalProcessEvents.externalProcessOperationEvents.externalProcessKilled import *
from tests.commons.commonTargetEventTests_f import *
from tests.commons.testHelpers.testPrograms import WAITING_COMMAND, start_external_program

class Test_externalProcessKilled_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the ExternalProcessKilled

            heritage:
                CommonTargetEventTests_f

            test scenarios (in addition to the inherited tests):
                real process operation
    """

    eventClass = ExternalProcessKilled
    target = ExternalProcessTarget()

    def test_scenario_real_process_operation(self):
        targetProcess = ExternalProcess(processPid=start_external_program(WAITING_COMMAND), readOnly=False)
        self.addCleanup(targetProcess.kill)
        assert targetProcess.processIsRunning == True
        assert targetProcess.kill() == True

        evt = ExternalProcessKilled(readOnly=False)
        assert evt.set_target_from_process(targetProcess) == True

        received = ExternalProcessKilled.__init_from_bytes__(evt.to_bytes())
        assert received == evt
        assert received.processAction == "kill"
        assert received.targetProcessPid == targetProcess.processPid
        assert ProcessTool.process_exists(received.targetProcessPid, targetProcess.processIdentity) == False
