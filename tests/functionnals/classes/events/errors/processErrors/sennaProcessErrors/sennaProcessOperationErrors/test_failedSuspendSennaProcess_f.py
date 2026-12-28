"""extra import"""
import unittest

"""core imports"""
from globalValues import SUSPENDED_PROCESS_STATUS
from classes.events.errors.processErrors.sennaProcessErrors.sennaProcessOperationErrors.failedSuspendSennaProcess import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedSuspendSennaProcess_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedSuspendSennaProcess

            heritage:
                CommonTargetEventTests_f

            test scenarios (in addition to the inherited tests):
                real process operation
    """

    eventClass = FailedSuspendSennaProcess
    target = SennaProcessTarget()

    def test_scenario_real_process_operation(self):
        targetProcess = SennaProcess(processPid=ProcessTool.get_current_process_pid(), readOnly=False)
        assert targetProcess.suspend() == False

        err = FailedSuspendSennaProcess(readOnly=False)
        assert err.set_target_from_process(targetProcess) == True

        received = FailedSuspendSennaProcess.__init_from_bytes__(err.to_bytes())
        assert received == err
        assert received.processAction == "suspend"
        assert received.targetProcessStatus not in SUSPENDED_PROCESS_STATUS
