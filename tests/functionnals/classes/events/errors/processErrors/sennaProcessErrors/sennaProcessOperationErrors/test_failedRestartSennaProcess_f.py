"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.processErrors.sennaProcessErrors.sennaProcessOperationErrors.failedRestartSennaProcess import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedRestartSennaProcess_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedRestartSennaProcess

            heritage:
                CommonTargetEventTests_f

            test scenarios (in addition to the inherited tests):
                real process operation
    """

    eventClass = FailedRestartSennaProcess
    target = SennaProcessTarget()

    def test_scenario_real_process_operation(self):
        targetProcess = SennaProcess(processPid=ProcessTool.get_current_process_pid(), readOnly=False)
        assert targetProcess.restart() == False

        err = FailedRestartSennaProcess(readOnly=False)
        assert err.set_target_from_process(targetProcess) == True

        received = FailedRestartSennaProcess.__init_from_bytes__(err.to_bytes())
        assert received == err
        assert received.processAction == "restart"
        assert ProcessTool.process_exists(received.targetProcessPid) == True
