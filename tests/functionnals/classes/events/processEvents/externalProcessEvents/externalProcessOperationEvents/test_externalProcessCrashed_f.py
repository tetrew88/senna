"""extra import"""
import unittest

"""core imports"""
from classes.events.processEvents.externalProcessEvents.externalProcessOperationEvents.externalProcessCrashed import *
from tests.commons.commonTargetEventTests_f import *
from tests.commons.testHelpers.testPrograms import WAITING_COMMAND, start_external_program

class Test_externalProcessCrashed_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the ExternalProcessCrashed

            heritage:
                CommonTargetEventTests_f

            test scenarios (in addition to the inherited tests):
                real process operation
    """

    eventClass = ExternalProcessCrashed
    target = ExternalProcessTarget()


    def test_scenario_real_process_operation(self):
        targetProcess = ExternalProcess(processPid=start_external_program(WAITING_COMMAND), readOnly=False)
        assert targetProcess.processIsRunning == True
        assert targetProcess.kill() == True
        assert targetProcess.processExitCode is None

        evt = ExternalProcessCrashed(exitCode=3, readOnly=False)
        assert evt.set_target_from_process(targetProcess) == True

        received = ExternalProcessCrashed.__init_from_bytes__(evt.to_bytes())
        assert received == evt
        assert received.exitCode == 3
        assert received.targetProcessPid == targetProcess.processPid
