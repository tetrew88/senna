"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.processErrors.externalProcessErrors.externalProcessOperationErrors.externalProcessRestartLimitReached import *
from tests.commons.commonTargetEventTests_f import *
from tests.commons.testHelpers.testPrograms import WAITING_COMMAND, start_external_program

class Test_externalProcessRestartLimitReached_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the ExternalProcessRestartLimitReached

            heritage:
                CommonTargetEventTests_f

            test scenarios (in addition to the inherited tests):
                real process operation
    """

    eventClass = ExternalProcessRestartLimitReached
    target = ExternalProcessTarget()

    def test_scenario_real_process_operation(self):
        targetProcess = ExternalProcess(processPid=start_external_program(WAITING_COMMAND), readOnly=False)
        assert targetProcess.processIsRunning == True
        assert targetProcess.kill() == True
        assert targetProcess.processExitCode is None

        err = ExternalProcessRestartLimitReached(restartCount=5, restartPeriod=600.0, readOnly=False)
        assert err.set_target_from_process(targetProcess) == True

        received = ExternalProcessRestartLimitReached.__init_from_bytes__(err.to_bytes())
        assert received == err
        assert received.processAction == "restart"
        assert received.restartCount == 5
        assert received.restartPeriod == 600.0
        assert ProcessTool.process_exists(received.targetProcessPid) == False
