"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.processErrors.processOperationErrors.failedResumeProcess import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedResumeProcess_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedResumeProcess

            heritage:
                CommonTargetEventTests_f

            test scenarios (in addition to the inherited tests):
                real process operation
    """

    eventClass = FailedResumeProcess
    target = ProcessTarget()

    def test_scenario_real_process_operation(self):
        # a program which is not suspended can not be resumed
        targetProcess = Process(processPid=ProcessTool.get_current_process_pid(), readOnly=False)
        assert targetProcess.resume() == False

        err = FailedResumeProcess(readOnly=False)
        assert err.set_target_from_process(targetProcess) == True

        received = FailedResumeProcess.__init_from_bytes__(err.to_bytes())
        assert received == err
        assert received.processAction == "resume"
        assert received.targetProcessPid == targetProcess.processPid