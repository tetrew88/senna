"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.processErrors.processOperationErrors.failedRestartProcess import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedRestartProcess_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedRestartProcess

            heritage:
                CommonTargetEventTests_f

            test scenarios (in addition to the inherited tests):
                real process operation
    """

    eventClass = FailedRestartProcess
    target = ProcessTarget()

    def test_scenario_real_process_operation(self):
        targetProcess = Process(processPid=ProcessTool.get_current_process_pid(), readOnly=False)
        assert targetProcess.restart() == False

        err = FailedRestartProcess(readOnly=False)
        assert err.set_target_from_process(targetProcess) == True

        received = FailedRestartProcess.__init_from_bytes__(err.to_bytes())
        assert received == err
        assert received.processAction == "restart"
        assert ProcessTool.process_exists(received.targetProcessPid) == True