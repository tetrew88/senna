"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.processErrors.sennaProcessErrors.sennaProcessOperationErrors.sennaProcessTimeout import *
from tests.commons.commonTargetEventTests_f import *
from tests.commons.testHelpers.testPrograms import WAITING_COMMAND

class Test_sennaProcessTimeout_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the SennaProcessTimeout

            heritage:
                CommonTargetEventTests_f

            test scenarios (in addition to the inherited tests):
                real process operation
    """

    eventClass = SennaProcessTimeout
    target = SennaProcessTarget()


    def test_scenario_real_process_operation(self):
        targetProcess = SennaProcess(processCommand=WAITING_COMMAND, readOnly=False)
        self.addCleanup(targetProcess.kill)
        assert targetProcess.start() == True
        assert targetProcess.wait(timeout=0.2) == False

        err = SennaProcessTimeout(processAction="wait", waitedSeconds=0.2, readOnly=False)
        assert err.set_target_from_process(targetProcess) == True

        received = SennaProcessTimeout.__init_from_bytes__(err.to_bytes())
        assert received == err
        assert received.processAction == "wait"
        assert received.waitedSeconds == 0.2
        assert ProcessTool.process_exists(received.targetProcessPid) == True
