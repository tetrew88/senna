"""extra import"""
import unittest

"""core imports"""
from classes.events.processEvents.sennaProcessEvents.sennaProcessOperationEvents.sennaProcessStopped import *
from tests.commons.commonTargetEventTests_f import *
from tests.commons.testHelpers.testPrograms import WAITING_COMMAND

class Test_sennaProcessStopped_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the SennaProcessStopped

            heritage:
                CommonTargetEventTests_f

            test scenarios (in addition to the inherited tests):
                real process operation
    """

    eventClass = SennaProcessStopped
    target = SennaProcessTarget()

    def test_scenario_real_process_operation(self):
        targetProcess = SennaProcess(processCommand=WAITING_COMMAND, readOnly=False)
        self.addCleanup(targetProcess.kill)
        assert targetProcess.start() == True
        assert targetProcess.stop(forceStop=True) == True

        evt = SennaProcessStopped(readOnly=False)
        assert evt.set_target_from_process(targetProcess) == True

        # the program is ended, but the event still tells which program it was
        received = SennaProcessStopped.__init_from_bytes__(evt.to_bytes())
        assert received == evt
        assert received.processAction == "stop"
        assert received.targetProcessPid == targetProcess.processPid
        assert received.targetProcessName == targetProcess.processName
        assert received.targetProcessStatus == ""
