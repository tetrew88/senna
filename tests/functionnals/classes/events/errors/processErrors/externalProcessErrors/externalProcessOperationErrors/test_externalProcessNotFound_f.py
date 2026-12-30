"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.processErrors.externalProcessErrors.externalProcessOperationErrors.externalProcessNotFound import *
from tests.commons.commonTargetEventTests_f import *
from tests.commons.testHelpers.testPrograms import WAITING_COMMAND, start_external_program

class Test_externalProcessNotFound_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the ExternalProcessNotFound

            heritage:
                CommonTargetEventTests_f

            test scenarios (in addition to the inherited tests):
                real process operation
    """

    eventClass = ExternalProcessNotFound
    target = ExternalProcessTarget()

    def test_scenario_real_process_operation(self):
        targetProcess = ExternalProcess(processPid=start_external_program(WAITING_COMMAND), readOnly=False)
        assert targetProcess.processIsRunning == True
        assert targetProcess.kill() == True
        assert targetProcess.processExitCode is None
        assert targetProcess.stop() == False

        err = ExternalProcessNotFound(processAction="stop", readOnly=False)
        assert err.set_target_from_process(targetProcess) == True

        received = ExternalProcessNotFound.__init_from_bytes__(err.to_bytes())
        assert received == err
        assert received.processAction == "stop"
        assert received.targetProcessPid == targetProcess.processPid
        assert received.targetProcessStatus == ""
