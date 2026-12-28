"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.processErrors.externalProcessErrors.externalProcessOperationErrors.failedWaitExternalProcess import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedWaitExternalProcess_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedWaitExternalProcess

            heritage:
                CommonTargetEventTests_f

            test scenarios (in addition to the inherited tests):
                real process operation
    """

    eventClass = FailedWaitExternalProcess
    target = ExternalProcessTarget()

    def test_scenario_real_process_operation(self):
        targetProcess = ExternalProcess(processPid=ProcessTool.get_current_process_pid(), readOnly=False)
        assert targetProcess.wait(timeout=-5) == False

        err = FailedWaitExternalProcess(readOnly=False)
        assert err.set_target_from_process(targetProcess) == True

        received = FailedWaitExternalProcess.__init_from_bytes__(err.to_bytes())
        assert received == err
        assert received.processAction == "wait"
        assert received.targetProcessPid == targetProcess.processPid
