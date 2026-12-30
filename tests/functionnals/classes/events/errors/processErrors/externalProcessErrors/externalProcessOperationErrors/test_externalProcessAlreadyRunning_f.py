"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.processErrors.externalProcessErrors.externalProcessOperationErrors.externalProcessAlreadyRunning import *
from tests.commons.commonTargetEventTests_f import *
from tests.commons.testHelpers.testPrograms import WAITING_COMMAND, start_external_program

class Test_externalProcessAlreadyRunning_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the ExternalProcessAlreadyRunning

            heritage:
                CommonTargetEventTests_f

            test scenarios (in addition to the inherited tests):
                real process operation
    """

    eventClass = ExternalProcessAlreadyRunning
    target = ExternalProcessTarget()

    def test_scenario_real_process_operation(self):
        targetProcess = ExternalProcess(processPid=start_external_program(WAITING_COMMAND), readOnly=False)
        self.addCleanup(targetProcess.kill)
        assert targetProcess.processIsRunning == True
        firstPid = targetProcess.processPid
        assert targetProcess.start() == False

        err = ExternalProcessAlreadyRunning(readOnly=False)
        assert err.set_target_from_process(targetProcess) == True

        received = ExternalProcessAlreadyRunning.__init_from_bytes__(err.to_bytes())
        assert received == err
        assert received.processAction == "start"
        assert received.targetProcessPid == firstPid
