"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.processErrors.sennaProcessErrors.sennaProcessOperationErrors.sennaProcessRestartLimitReached import *
from tests.commons.commonTargetEventTests_f import *
from tests.commons.testHelpers.testPrograms import FAILING_COMMAND

class Test_sennaProcessRestartLimitReached_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the SennaProcessRestartLimitReached

            heritage:
                CommonTargetEventTests_f

            test scenarios (in addition to the inherited tests):
                real process operation
    """

    eventClass = SennaProcessRestartLimitReached
    target = SennaProcessTarget()

    def test_scenario_real_process_operation(self):
        targetProcess = SennaProcess(processCommand=FAILING_COMMAND, readOnly=False)
        assert targetProcess.start() == True
        assert targetProcess.wait(timeout=30) == True

        err = SennaProcessRestartLimitReached(restartCount=5, restartPeriod=600.0, readOnly=False)
        assert err.set_target_from_process(targetProcess) == True

        received = SennaProcessRestartLimitReached.__init_from_bytes__(err.to_bytes())
        assert received == err
        assert received.processAction == "restart"
        assert received.restartCount == 5
        assert received.restartPeriod == 600.0
        assert ProcessTool.process_exists(received.targetProcessPid) == False
