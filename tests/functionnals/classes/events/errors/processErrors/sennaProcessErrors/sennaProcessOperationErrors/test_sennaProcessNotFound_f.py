"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.processErrors.sennaProcessErrors.sennaProcessOperationErrors.sennaProcessNotFound import *
from tests.commons.commonTargetEventTests_f import *
from tests.commons.testHelpers.testPrograms import FAILING_COMMAND

class Test_sennaProcessNotFound_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the SennaProcessNotFound

            heritage:
                CommonTargetEventTests_f

            test scenarios (in addition to the inherited tests):
                real process operation
    """

    eventClass = SennaProcessNotFound
    target = SennaProcessTarget()

    def test_scenario_real_process_operation(self):
        targetProcess = SennaProcess(processCommand=FAILING_COMMAND, readOnly=False)
        assert targetProcess.start() == True
        assert targetProcess.wait(30) == True
        assert targetProcess.stop() == False

        err = SennaProcessNotFound(processAction="stop", readOnly=False)
        assert err.set_target_from_process(targetProcess) == True

        received = SennaProcessNotFound.__init_from_bytes__(err.to_bytes())
        assert received == err
        assert received.processAction == "stop"
        assert received.targetProcessPid == targetProcess.processPid
        assert received.targetProcessStatus == ""
