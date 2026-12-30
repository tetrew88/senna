"""extra import"""
import unittest

"""core imports"""
from globalValues import SUSPENDED_PROCESS_STATUS
from classes.events.processEvents.processOperationEvents.processResumed import *
from tests.commons.commonTargetEventTests_f import *
from tests.commons.testHelpers.testPrograms import WAITING_COMMAND

class Test_processResumed_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the ProcessResumed

            heritage:
                CommonTargetEventTests_f

            test scenarios (in addition to the inherited tests):
                real process operation
    """

    eventClass = ProcessResumed
    target = ProcessTarget()

    def test_scenario_real_process_operation(self):
        targetProcess = Process(processCommand=WAITING_COMMAND, readOnly=False)
        self.addCleanup(targetProcess.kill)
        assert targetProcess.start() == True
        assert targetProcess.suspend() == True
        assert targetProcess.resume() == True

        evt = ProcessResumed(readOnly=False)
        assert evt.set_target_from_process(targetProcess) == True

        received = ProcessResumed.__init_from_bytes__(evt.to_bytes())
        assert received == evt
        assert received.processAction == "resume"
        assert received.targetProcessStatus not in SUSPENDED_PROCESS_STATUS