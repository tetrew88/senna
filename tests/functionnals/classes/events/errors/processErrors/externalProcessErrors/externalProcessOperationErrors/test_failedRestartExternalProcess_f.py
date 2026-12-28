"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.processErrors.externalProcessErrors.externalProcessOperationErrors.failedRestartExternalProcess import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedRestartExternalProcess_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedRestartExternalProcess

            heritage:
                CommonTargetEventTests_f

            test scenarios (in addition to the inherited tests):
                real process operation
    """

    eventClass = FailedRestartExternalProcess
    target = ExternalProcessTarget()

    def test_scenario_real_process_operation(self):
        targetProcess = ExternalProcess(processPid=ProcessTool.get_current_process_pid(), readOnly=False)
        assert targetProcess.restart() == False

        err = FailedRestartExternalProcess(readOnly=False)
        assert err.set_target_from_process(targetProcess) == True

        received = FailedRestartExternalProcess.__init_from_bytes__(err.to_bytes())
        assert received == err
        assert received.processAction == "restart"
        assert ProcessTool.process_exists(received.targetProcessPid) == True
