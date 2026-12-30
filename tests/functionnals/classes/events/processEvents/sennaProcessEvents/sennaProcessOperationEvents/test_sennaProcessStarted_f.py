"""extra import"""
import unittest

"""core imports"""
from classes.events.processEvents.sennaProcessEvents.sennaProcessOperationEvents.sennaProcessStarted import *
from tests.commons.commonTargetEventTests_f import *
from tests.commons.testHelpers.testPrograms import WAITING_COMMAND

class Test_sennaProcessStarted_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the SennaProcessStarted

            heritage:
                CommonTargetEventTests_f

            test scenarios (in addition to the inherited tests):
                real process operation
    """

    eventClass = SennaProcessStarted
    target = SennaProcessTarget()

    def test_scenario_real_process_operation(self):
        targetProcess = SennaProcess(processCommand=WAITING_COMMAND, readOnly=False)
        self.addCleanup(targetProcess.kill)
        assert targetProcess.start() == True

        evt = SennaProcessStarted(readOnly=False)
        assert evt.set_target_from_process(targetProcess) == True
        assert ProcessTool.process_exists(evt.targetProcessPid) == True

        received = SennaProcessStarted.__init_from_bytes__(evt.to_bytes())
        assert received == evt
        assert received.processAction == "start"
        assert received.targetProcessName == targetProcess.processName
