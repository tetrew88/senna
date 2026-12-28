"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.processErrors.sennaProcessErrors.sennaProcessOperationErrors.failedStopSennaProcess import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedStopSennaProcess_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedStopSennaProcess

            heritage:
                CommonTargetEventTests_f

            test scenarios (in addition to the inherited tests):
                real process operation
    """

    eventClass = FailedStopSennaProcess
    target = SennaProcessTarget()

    def test_scenario_real_process_operation(self):
        targetProcess = SennaProcess(processPid=ProcessTool.get_current_process_pid(), readOnly=False)
        assert targetProcess.stop() == False

        err = FailedStopSennaProcess(readOnly=False)
        assert err.set_target_from_process(targetProcess) == True

        received = FailedStopSennaProcess.__init_from_bytes__(err.to_bytes())
        assert received == err
        assert received.processAction == "stop"
        assert ProcessTool.process_exists(received.targetProcessPid) == True
