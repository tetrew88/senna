"""extra import"""
import unittest

"""core imports"""
from classes.events.processEvents.externalProcessEvents.externalProcessOperationEvents.externalProcessStarted import *
from tests.commons.commonTargetEventTests_f import *
from tests.commons.testHelpers.testPrograms import WAITING_COMMAND, start_external_program

class Test_externalProcessStarted_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the ExternalProcessStarted

            heritage:
                CommonTargetEventTests_f

            test scenarios (in addition to the inherited tests):
                real process operation
    """

    eventClass = ExternalProcessStarted
    target = ExternalProcessTarget()

    def test_scenario_real_process_operation(self):
        targetProcess = ExternalProcess(processPid=start_external_program(WAITING_COMMAND), readOnly=False)
        self.addCleanup(targetProcess.kill)
        assert targetProcess.processIsRunning == True

        evt = ExternalProcessStarted(readOnly=False)
        assert evt.set_target_from_process(targetProcess) == True
        assert ProcessTool.process_exists(evt.targetProcessPid) == True

        received = ExternalProcessStarted.__init_from_bytes__(evt.to_bytes())
        assert received == evt
        assert received.processAction == "start"
        assert received.targetProcessName == targetProcess.processName
