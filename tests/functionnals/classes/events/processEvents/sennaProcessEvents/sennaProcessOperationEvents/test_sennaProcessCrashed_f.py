"""extra import"""
import unittest

"""core imports"""
from classes.events.processEvents.sennaProcessEvents.sennaProcessOperationEvents.sennaProcessCrashed import *
from tests.commons.commonTargetEventTests_f import *
from tests.commons.testHelpers.testPrograms import FAILING_COMMAND

class Test_sennaProcessCrashed_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the SennaProcessCrashed

            heritage:
                CommonTargetEventTests_f

            test scenarios (in addition to the inherited tests):
                real process operation
    """

    eventClass = SennaProcessCrashed
    target = SennaProcessTarget()


    def test_scenario_real_process_operation(self):
        targetProcess = SennaProcess(processCommand=FAILING_COMMAND, readOnly=False)
        assert targetProcess.start() == True
        assert targetProcess.wait(30) == True

        evt = SennaProcessCrashed(exitCode=targetProcess.processExitCode, readOnly=False)
        assert evt.set_target_from_process(targetProcess) == True

        received = SennaProcessCrashed.__init_from_bytes__(evt.to_bytes())
        assert received == evt
        assert received.exitCode == 3
        assert received.targetProcessPid == targetProcess.processPid
