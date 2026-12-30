"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.processErrors.sennaProcessErrors.sennaProcessOperationErrors.sennaProcessAlreadyRunning import *
from tests.commons.commonTargetEventTests_f import *
from tests.commons.testHelpers.testPrograms import WAITING_COMMAND

class Test_sennaProcessAlreadyRunning_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the SennaProcessAlreadyRunning

            heritage:
                CommonTargetEventTests_f

            test scenarios (in addition to the inherited tests):
                real process operation
    """

    eventClass = SennaProcessAlreadyRunning
    target = SennaProcessTarget()

    def test_scenario_real_process_operation(self):
        targetProcess = SennaProcess(processCommand=WAITING_COMMAND, readOnly=False)
        self.addCleanup(targetProcess.kill)
        assert targetProcess.start() == True
        firstPid = targetProcess.processPid
        assert targetProcess.start() == False

        err = SennaProcessAlreadyRunning(readOnly=False)
        assert err.set_target_from_process(targetProcess) == True

        received = SennaProcessAlreadyRunning.__init_from_bytes__(err.to_bytes())
        assert received == err
        assert received.processAction == "start"
        assert received.targetProcessPid == firstPid
