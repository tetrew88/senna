"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.processErrors.processOperationErrors.failedKillProcess import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedKillProcess_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedKillProcess

            heritage:
                CommonTargetEventTests_f

            test scenarios (in addition to the inherited tests):
                real process operation
    """

    eventClass = FailedKillProcess
    target = ProcessTarget()

    def test_scenario_real_process_operation(self):
        targetProcess = Process(processPid=ProcessTool.get_current_process_pid(), readOnly=False)
        assert targetProcess.kill() == False

        err = FailedKillProcess(readOnly=False)
        assert err.set_target_from_process(targetProcess) == True

        received = FailedKillProcess.__init_from_bytes__(err.to_bytes())
        assert received == err
        assert received.processAction == "kill"
        assert ProcessTool.process_exists(received.targetProcessPid) == True