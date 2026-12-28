"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.processErrors.sennaProcessErrors.sennaProcessOperationErrors.sennaProcessProtected import *
from tests.commons.commonTargetEventTests_f import *

class Test_sennaProcessProtected_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the SennaProcessProtected

            heritage:
                CommonTargetEventTests_f

            test scenarios (in addition to the inherited tests):
                real process operation
    """

    eventClass = SennaProcessProtected
    target = SennaProcessTarget()

    def test_scenario_real_process_operation(self):
        targetProcess = SennaProcess(processPid=ProcessTool.get_current_process_pid(), readOnly=False)
        assert targetProcess.processIsProtected == True
        assert targetProcess.kill() == False

        err = SennaProcessProtected(processAction="kill", readOnly=False)
        assert err.set_target_from_process(targetProcess) == True

        received = SennaProcessProtected.__init_from_bytes__(err.to_bytes())
        assert received == err
        assert received.processAction == "kill"
        assert ProcessTool.is_process_protected(received.targetProcessPid) == True
