"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.processErrors.processOperationErrors.failedWaitProcess import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedWaitProcess_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedWaitProcess

            heritage:
                CommonTargetEventTests_f

            test scenarios (in addition to the inherited tests):
                real process operation
    """

    eventClass = FailedWaitProcess
    target = ProcessTarget()

    def test_scenario_real_process_operation(self):
        targetProcess = Process(processPid=ProcessTool.get_current_process_pid(), readOnly=False)
        assert targetProcess.wait(timeout=-5) == False

        err = FailedWaitProcess(readOnly=False)
        assert err.set_target_from_process(targetProcess) == True

        received = FailedWaitProcess.__init_from_bytes__(err.to_bytes())
        assert received == err
        assert received.processAction == "wait"
        assert received.targetProcessPid == targetProcess.processPid