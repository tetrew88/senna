"""extra import"""
import unittest

"""core imports"""
from globalValues import SUSPENDED_PROCESS_STATUS
from classes.events.processEvents.externalProcessEvents.externalProcessOperationEvents.externalProcessSuspended import *
from tests.commons.commonTargetEventTests_f import *
from tests.commons.testHelpers.testPrograms import WAITING_COMMAND, start_external_program

class Test_externalProcessSuspended_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the ExternalProcessSuspended

            heritage:
                CommonTargetEventTests_f

            test scenarios (in addition to the inherited tests):
                real process operation
    """

    eventClass = ExternalProcessSuspended
    target = ExternalProcessTarget()

    def test_scenario_real_process_operation(self):
        targetProcess = ExternalProcess(processPid=start_external_program(WAITING_COMMAND), readOnly=False)
        self.addCleanup(targetProcess.kill)
        assert targetProcess.processIsRunning == True
        assert targetProcess.suspend() == True

        evt = ExternalProcessSuspended(readOnly=False)
        assert evt.set_target_from_process(targetProcess) == True

        received = ExternalProcessSuspended.__init_from_bytes__(evt.to_bytes())
        assert received == evt
        assert received.processAction == "suspend"
        assert received.targetProcessStatus in SUSPENDED_PROCESS_STATUS
