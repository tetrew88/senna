"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.processErrors.sennaProcessErrors.sennaProcessOperationErrors.failedResumeSennaProcess import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedResumeSennaProcess_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedResumeSennaProcess

            heritage:
                CommonTargetEventTests_f

            test scenarios (in addition to the inherited tests):
                real process operation
    """

    eventClass = FailedResumeSennaProcess
    target = SennaProcessTarget()

    def test_scenario_real_process_operation(self):
        # a program which is not suspended can not be resumed
        targetProcess = SennaProcess(processPid=ProcessTool.get_current_process_pid(), readOnly=False)
        assert targetProcess.resume() == False

        err = FailedResumeSennaProcess(readOnly=False)
        assert err.set_target_from_process(targetProcess) == True

        received = FailedResumeSennaProcess.__init_from_bytes__(err.to_bytes())
        assert received == err
        assert received.processAction == "resume"
        assert received.targetProcessPid == targetProcess.processPid
