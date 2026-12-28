"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.processErrors.externalProcessErrors.externalProcessOperationErrors.externalProcessProtected import *
from tests.commons.commonTargetEventTests_f import *

class Test_externalProcessProtected_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the ExternalProcessProtected

            heritage:
                CommonTargetEventTests_f

            test scenarios (in addition to the inherited tests):
                real process operation
    """

    eventClass = ExternalProcessProtected
    target = ExternalProcessTarget()

    def test_scenario_real_process_operation(self):
        targetProcess = ExternalProcess(processPid=ProcessTool.get_current_process_pid(), readOnly=False)
        assert targetProcess.processIsProtected == True
        assert targetProcess.kill() == False

        err = ExternalProcessProtected(processAction="kill", readOnly=False)
        assert err.set_target_from_process(targetProcess) == True

        received = ExternalProcessProtected.__init_from_bytes__(err.to_bytes())
        assert received == err
        assert received.processAction == "kill"
        assert ProcessTool.is_process_protected(received.targetProcessPid) == True
